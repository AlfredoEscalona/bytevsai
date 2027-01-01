import json
import subprocess
from pathlib import Path

FF = "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"
FP = "/opt/homebrew/opt/ffmpeg-full/bin/ffprobe"
AUDIO_DIR = Path(__file__).parent
GAP_S = 0.22
MIN_SCENE_DUR = 8.0  # user-approved: each supplied frame stays >=8s so viewers can reflect
TAIL_S = 0.45
LEAD_S = 0.10


def probe_duration(path: Path) -> float:
    out = subprocess.check_output([
        FP, "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(path),
    ], text=True).strip()
    return float(out)


def main() -> None:
    segs = json.loads((AUDIO_DIR / "vo_segments.json").read_text())
    wav_parts = []
    timeline = []
    cursor = LEAD_S

    # Create lead silence
    lead_wav = AUDIO_DIR / "_lead.wav"
    subprocess.check_call([
        FF, "-y", "-v", "error", "-f", "lavfi",
        "-i", f"anullsrc=r=48000:cl=stereo:d={LEAD_S}",
        "-c:a", "pcm_s16le", str(lead_wav),
    ])
    wav_parts.append(lead_wav)

    for i, seg in enumerate(segs):
        slug = seg["id"].lower().replace("-", "")
        mp3_path = AUDIO_DIR / f"{slug}.mp3"
        wav_path = AUDIO_DIR / f"_{slug}.wav"
        # Convert to 48kHz stereo PCM and trim leading/trailing dead silence lightly
        subprocess.check_call([
            FF, "-y", "-v", "error", "-i", str(mp3_path),
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
            str(wav_path),
        ])
        dur = probe_duration(wav_path)
        pad_s = max(0.0, MIN_SCENE_DUR - dur)
        if pad_s > 0:
            pad_wav = AUDIO_DIR / f"_pad_{slug}.wav"
            subprocess.check_call([
                FF, "-y", "-v", "error", "-f", "lavfi",
                "-i", f"anullsrc=r=48000:cl=stereo:d={pad_s:.3f}",
                "-c:a", "pcm_s16le", str(pad_wav),
            ])
            wav_parts.append(pad_wav)
        words = json.loads((AUDIO_DIR / f"{slug}_words.json").read_text())
        shifted_words = [
            {
                "text": w["text"],
                "start": round(cursor + w["start"], 3),
                "end": round(cursor + w["end"], 3),
            }
            for w in words
        ]
        gap_after = TAIL_S if i == len(segs) - 1 else GAP_S
        timeline.append({
            "id": seg["id"],
            "slug": slug,
            "start": round(cursor, 3),
            "end": round(cursor + dur, 3),
            "scene_end": round(cursor + dur + pad_s + gap_after, 3),
            "duration": round(dur + pad_s, 3),
            "sub": seg["sub"],
            "words": shifted_words,
        })
        wav_parts.append(wav_path)

        gap_wav = AUDIO_DIR / f"_gap_{i}.wav"
        subprocess.check_call([
            FF, "-y", "-v", "error", "-f", "lavfi",
            "-i", f"anullsrc=r=48000:cl=stereo:d={gap_after}",
            "-c:a", "pcm_s16le", str(gap_wav),
        ])
        wav_parts.append(gap_wav)
        cursor += dur + pad_s + gap_after

    # Concat
    concat_list = AUDIO_DIR / "_concat.txt"
    concat_list.write_text("\n".join(f"file '{p.name}'" for p in wav_parts) + "\n")
    raw_wav = AUDIO_DIR / "vo_raw.wav"
    subprocess.check_call([
        FF, "-y", "-v", "error", "-f", "concat", "-safe", "0",
        "-i", str(concat_list), "-c:a", "pcm_s16le", str(raw_wav),
    ])

    # Two-pass loudnorm to -14 LUFS; TP target -1.6 dBTP leaves margin
    # so the AAC encode stays <= -1 dBTP (was -0.97 measured with the old -1.0 target).
    pass1 = subprocess.run([
        FF, "-hide_banner", "-nostats", "-i", str(raw_wav),
        "-af", "loudnorm=I=-14:TP=-1.6:LRA=11:print_format=json",
        "-f", "null", "-",
    ], capture_output=True, text=True, check=True)
    jstart = pass1.stderr.rfind("{")
    jend = pass1.stderr.rfind("}") + 1
    stats = json.loads(pass1.stderr[jstart:jend])

    master_wav = AUDIO_DIR / "vo-master.wav"
    ln_filter = (
        f"loudnorm=I=-14:TP=-1.6:LRA=11:"
        f"measured_I={stats['input_i']}:"
        f"measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:"
        f"measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    subprocess.check_call([
        FF, "-y", "-v", "error", "-i", str(raw_wav),
        "-af", ln_filter, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
        str(master_wav),
    ])

    # Measure final master
    pass2 = subprocess.run([
        FF, "-hide_banner", "-nostats", "-i", str(master_wav),
        "-af", "loudnorm=I=-14:TP=-1.6:LRA=11:print_format=json",
        "-f", "null", "-",
    ], capture_output=True, text=True, check=True)
    jstart2 = pass2.stderr.rfind("{")
    jend2 = pass2.stderr.rfind("}") + 1
    final_stats = json.loads(pass2.stderr[jstart2:jend2])

    total_dur = probe_duration(master_wav)
    summary = {
        "total_duration": round(total_dur, 3),
        "loudness_input_i": final_stats["input_i"],
        "loudness_input_tp": final_stats["input_tp"],
        "scenes": timeline,
    }
    (AUDIO_DIR / "timeline.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))

    # Clean temp wavs
    for p in wav_parts:
        p.unlink(missing_ok=True)
    concat_list.unlink(missing_ok=True)

    print(f"TOTAL: {total_dur:.2f}s | I={final_stats['input_i']} LUFS | TP={final_stats['input_tp']} dBTP")
    for s in timeline:
        print(f"  {s['id']}: {s['start']:6.2f}s -> {s['scene_end']:6.2f}s ({s['scene_end']-s['start']:.2f}s)")


if __name__ == "__main__":
    main()
