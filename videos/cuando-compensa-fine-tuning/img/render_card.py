"""Render the dedicated opening title card (logo + exact title only)."""
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LOGO = "../../../assets/byte-vs-ai-logo/byte-vs-ai-logo.png"

HTML = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
* {{ box-sizing:border-box; margin:0; padding:0; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#05080D; color:#F5F7FA;
  font-family:"SF Compact Display","SF Pro Display",-apple-system,sans-serif; }}
.bg {{ position:absolute; inset:0; background:
  radial-gradient(circle at 18% 16%, rgba(34,211,238,0.12), transparent 45%),
  radial-gradient(circle at 85% 78%, rgba(245,158,11,0.10), transparent 46%),
  linear-gradient(rgba(245,247,250,0.035) 1px, transparent 1px),
  linear-gradient(90deg, rgba(245,247,250,0.035) 1px, transparent 1px);
  background-size:100% 100%,100% 100%,60px 60px,60px 60px; }}
.amber{{color:#F59E0B}}
</style></head><body><div class="bg"></div>
<img src="{LOGO}" style="position:absolute;left:370px;top:600px;width:340px;height:340px;object-fit:cover;border-radius:28px">
<div style="position:absolute;left:60px;top:1010px;width:860px;text-align:center;font-size:52px;font-weight:800;line-height:1.18">Cuándo compensa fine-tuning<br><span class="amber">frente a RAG / prompting</span></div>
</body></html>"""


def main() -> None:
    html_path = BASE / "card.html"
    png_path = BASE / "card.png"
    html_path.write_text(HTML)
    subprocess.check_call([
        CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
        "--hide-scrollbars", "--window-size=1080,1920",
        "--force-device-scale-factor=1", "--default-background-color=05080D",
        f"--screenshot={png_path}", f"file://{html_path}",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"rendered {png_path.name}")


if __name__ == "__main__":
    main()
