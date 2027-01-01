import json
import subprocess
from pathlib import Path

FF = "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"
FP = "/opt/homebrew/opt/ffmpeg-full/bin/ffprobe"
VIDEO_DIR = Path(__file__).parent
ROOT_DIR = VIDEO_DIR.parent.parent
IMG_DIR = VIDEO_DIR / "img"
AUDIO_DIR = VIDEO_DIR / "audio"
SUBS_DIR = VIDEO_DIR / "subs"
CLIPS_DIR = VIDEO_DIR / "clips"
FPS = 30


CARD_DUR = 2.0  # dedicated silent title card (logo + exact title only)
TAIL_HOLD = 0.0  # the >=8s minimum per shot (in the mix) already holds the closing frame


def main() -> None:
    CLIPS_DIR.mkdir(exist_ok=True)
    tl = json.loads((AUDIO_DIR / "timeline.json").read_text())
    audio_dur = tl["total_duration"]
    total_dur = CARD_DUR + audio_dur + TAIL_HOLD
    scenes = tl["scenes"]

    # 0. Title card clip: crisp at frame 0 (no fade-in), short fade-out into the hook
    card_clip = CLIPS_DIR / "card.mp4"
    subprocess.check_call([
        FF, "-y", "-v", "error",
        "-loop", "1", "-framerate", str(FPS), "-t", f"{CARD_DUR:.3f}",
        "-i", str(IMG_DIR / "card.png"),
        "-vf", f"fps={FPS},format=yuv420p,fade=t=out:st={CARD_DUR - 0.14:.3f}:d=0.14",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        str(card_clip),
    ])
    print(f"clip card.mp4: {CARD_DUR:.2f}s (title card, silent)")

    # 1. Build per-scene video clips with crisp timing aligned to timeline.json
    clip_paths = [card_clip]
    prev_end = 0.0
    for i, sc in enumerate(scenes):
        start_t = 0.0 if i == 0 else prev_end
        end_t = audio_dur + TAIL_HOLD if i == len(scenes) - 1 else sc["scene_end"]
        dur = round(end_t - start_t, 3)
        prev_end = end_t

        img_path = IMG_DIR / f"{sc['slug']}.png"
        clip_path = CLIPS_DIR / f"{sc['slug']}.mp4"

        # Per-tramo movement from the user's guide (approved), from a 2x still:
        # e01 slow zoom 1.00->1.06 centered on the warning; e02 hard cut then pan
        # fine-tuning column -> RAG column at fixed zoom 1.06; e03 zoom 1.00->1.06
        # drifting down toward the retraining/drift block; e04 static full frame.
        frames = max(1, round(dur * FPS))
        n1 = max(1, frames - 1)
        if sc["slug"] == "e01":
            zoom = f"scale=2160:3840:flags=lanczos,zoompan=z='1+0.06*on/{n1}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={FPS}"
        elif sc["slug"] == "e02":
            zoom = f"scale=2160:3840:flags=lanczos,zoompan=z='1.06':x='(iw-iw/zoom)*on/{n1}':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={FPS}"
        elif sc["slug"] == "e03":
            zoom = f"scale=2160:3840:flags=lanczos,zoompan=z='1+0.06*on/{n1}':x='iw/2-(iw/zoom/2)':y='min(max(0,ih*0.42+ih*0.30*on/{n1}-(ih/zoom/2)),ih-ih/zoom)':d={frames}:s=1080x1920:fps={FPS}"
        else:
            zoom = f"scale=2160:3840:flags=lanczos,zoompan=z='1':x='0':y='0':d={frames}:s=1080x1920:fps={FPS}"
        vf_parts = [zoom, "format=yuv420p"]
        # Hard cut into e02 per the guide: no fade-out on e01, no fade-in on e02
        if i > 0 and sc["slug"] != "e02":
            vf_parts.append("fade=t=in:st=0:d=0.16")
        if i < len(scenes) - 1 and sc["slug"] != "e01":
            vf_parts.append(f"fade=t=out:st={max(0.0, dur - 0.14):.3f}:d=0.14")
        vf = ",".join(vf_parts)

        subprocess.check_call([
            FF, "-y", "-v", "error",
            "-i", str(img_path),
            "-vf", vf,
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            str(clip_path),
        ])
        clip_paths.append(clip_path)
        print(f"clip {clip_path.name}: {dur:.2f}s ({start_t:.2f}->{end_t:.2f})")

    # 2. Concatenate scene clips into base_video.mp4
    concat_txt = CLIPS_DIR / "_clips.txt"
    concat_txt.write_text("\n".join(f"file '{p.name}'" for p in clip_paths) + "\n")
    base_video = VIDEO_DIR / "base_video.mp4"
    subprocess.check_call([
        FF, "-y", "-v", "error", "-f", "concat", "-safe", "0",
        "-i", str(concat_txt), "-c", "copy", str(base_video),
    ])
    concat_txt.unlink(missing_ok=True)
    print(f"base_video.mp4 ready ({total_dur:.2f}s)")

    # 3. Compose platform masters (base + vo-master + progress bar + platform ASS subtitles)
    vo_master = AUDIO_DIR / "vo-master.wav"
    for platform in ("reels", "tiktok"):
        ass_path = SUBS_DIR / f"subtitles-{platform}.ass"
        master_path = VIDEO_DIR / f"master-{platform}.mp4"
        out_dir = ROOT_DIR / "outputs" / platform
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / f"{VIDEO_DIR.name}-{platform}.mp4"

        # No pipeline progress bar on this video: the supplied frames already
        # occupy the top zone (logo/titles from y~120) and the bar at y=236
        # struck through the closing frame's subtitle line. ASS subtitles only.
        filter_complex = (
            f"[0:v]ass={ass_path}[vout];"
            # Voice starts after the silent title card; apad holds the closing tail
            f"[1:a]adelay=delays={int(CARD_DUR * 1000)}:all=1,apad[aout]"
        )

        subprocess.check_call([
            FF, "-y", "-v", "error",
            "-i", str(base_video),
            "-i", str(vo_master),
            "-filter_complex", filter_complex,
            "-map", "[vout]", "-map", "[aout]",
            "-r", str(FPS),
            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "pcm_s16le" if False else "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
            "-shortest",
            str(master_path),
        ])
        print(f"master ready: {master_path.relative_to(ROOT_DIR)}")

        # 4. Final export matching export-reels / export-tiktok skill command exactly
        if out_path.exists():
            out_path.unlink()  # explicit clean rebuild during first production run
        subprocess.check_call([
            FF, "-n", "-v", "error", "-i", str(master_path),
            "-map", "0:v:0", "-map", "0:a:0",
            "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2:reset_sar=1:out_color_matrix=bt709:out_range=tv,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
            "-r", str(FPS),
            "-c:v", "libx264", "-profile:v", "high", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-movflags", "+faststart",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            str(out_path),
        ])
        print(f"EXPORT ready: {out_path.relative_to(ROOT_DIR)}")


if __name__ == "__main__":
    main()
