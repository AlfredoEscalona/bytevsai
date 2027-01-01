"""Copy user-supplied frames (1512x2688, tmp/1.jpeg..3.jpeg) into img/ at 1080x1920.

Verified order by content (2027-01-01): 1 collapse loop, 2 real vs synthetic,
3 key rule/checklist. No burned-in counters in these frames; originals untouched.
"""
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parent
VIDEO_DIR = BASE.parent
SRC_DIR = VIDEO_DIR.parent.parent / "tmp"
FF = "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"

SHOTS = [
    ("1.jpeg", "e01.png"),
    ("2.jpeg", "e02.png"),
    ("3.jpeg", "e03.png"),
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
