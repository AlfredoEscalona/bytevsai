"""Copy user-supplied frames (1512x2688) into img/ at 1080x1920 working size.

Sources verified by title in tmp/prompting_vs_rag/ (the user discarded the
same-named .zip, whose contents were rotated). Originals stay untouched.
"""
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parent
VIDEO_DIR = BASE.parent
SRC_DIR = VIDEO_DIR.parent.parent / "tmp" / "prompting_vs_rag"
FF = "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"

SHOTS = [
    ("01-portada-prompting-alucina.jpeg", "e01.png"),
    ("02-comparativa-estrategia.jpeg", "e02.png"),
    ("03-matriz-decision.jpeg", "e03.png"),
    ("04-orden-correcto-cierre.jpeg", "e04.png"),
]


def main() -> None:
    for src_name, out_name in SHOTS:
        src = SRC_DIR / src_name
        if not src.exists():
            raise SystemExit(f"missing source frame: {src}")
        out = BASE / out_name
        subprocess.check_call([
            FF, "-y", "-v", "error", "-i", str(src),
            "-vf", "scale=1080:1920:flags=lanczos,format=yuv420p",
            "-frames:v", "1", str(out),
        ])
        print(f"prepared {out_name} from {src_name}")


if __name__ == "__main__":
    main()
