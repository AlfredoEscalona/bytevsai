import asyncio
import json
from pathlib import Path
import edge_tts

VOICE = "es-ES-AlvaroNeural"
RATE = "+16%"  # con tarjeta de 2s incluida, este guion (~128 palabras) necesita ritmo mas lento para llegar a 45s
OUT_DIR = Path(__file__).parent


async def synth_segment(seg: dict) -> dict:
    seg_id = seg["id"].lower().replace("-", "")
    mp3_path = OUT_DIR / f"{seg_id}.mp3"
    words = []
    comm = edge_tts.Communicate(
        seg["tts"],
        voice=VOICE,
        rate=RATE,
        boundary="WordBoundary",
    )
    with open(mp3_path, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start_s = chunk["offset"] / 10_000_000.0
                dur_s = chunk["duration"] / 10_000_000.0
                words.append({
                    "text": chunk["text"],
                    "start": round(start_s, 3),
                    "end": round(start_s + dur_s, 3),
                })
    words_path = OUT_DIR / f"{seg_id}_words.json"
    words_path.write_text(json.dumps(words, ensure_ascii=False, indent=2))
    print(f"{seg['id']}: {len(words)} words -> {mp3_path.name}")
    return {"id": seg["id"], "mp3": mp3_path.name, "words_count": len(words)}


async def main() -> None:
    segs = json.loads((OUT_DIR / "vo_segments.json").read_text())
    results = []
    for seg in segs:
        results.append(await synth_segment(seg))
    (OUT_DIR / "synth_manifest.json").write_text(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
