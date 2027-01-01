"""Copy the user-supplied clean frames into img/ as e01..e08 working files.

v2 (2026-12-31): the supplied frames already meet the clean-frame
conditions (no burned-in counter/timer strip, free subtitle band), so no
gradient cover is applied anymore. Originals in tmp/ stay untouched.
"""
import shutil
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parent
VIDEO_DIR = BASE.parent
SRC_DIR = VIDEO_DIR.parent.parent / "tmp" / "byte-vs-ai-harness-imagenes"
FP = "/opt/homebrew/opt/ffmpeg-full/bin/ffprobe"

SHOTS = [
    ("01-el-problema-no-es-el-modelo.png", "e01.png"),
    ("02-es-el-harness.png", "e02.png"),
    ("03-modelo-propone-harness-decide.png", "e03.png"),
    ("04-que-controla-el-harness.png", "e04.png"),
    ("05-cuando-el-harness-falla.png", "e05.png"),
    ("06-efecto-trampa.png", "e06.png"),
    ("07-checklist-harness.png", "e07.png"),
    ("08-cierre-arnes-manda.png", "e08.png"),
]


def main() -> None:
    for src_name, out_name in SHOTS:
        src = SRC_DIR / src_name
        if not src.exists():
            raise SystemExit(f"missing source frame: {src}")
        dims = subprocess.check_output([
            FP, "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=width,height", "-of", "csv=p=0", str(src),
        ], text=True).strip()
        if dims != "1080,1920":
            raise SystemExit(f"{src_name}: expected 1080x1920, got {dims}")
        shutil.copyfile(src, BASE / out_name)
        print(f"copied {out_name} ({src_name})")


if __name__ == "__main__":
    main()
