"""Render title card + scene frames (1080x1920) as exact vector compositions.

Direction: approved in mixture-of-experts (SVG diagrams, controlled text).
The video opens with a dedicated silent title card (logo + exact editorial
title only, no hook/subtitles); voice starts after it (see compose script).
"""
import math
import random
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LOGO = "../../../assets/byte-vs-ai-logo/byte-vs-ai-logo.png"

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width:1080px; height:1920px; overflow:hidden; background:#05080D; color:#F5F7FA;
  font-family:"SF Compact Display","SF Pro Display",-apple-system,sans-serif; }
.bg { position:absolute; inset:0; background:
  radial-gradient(circle at 18% 16%, rgba(34,211,238,0.12), transparent 45%),
  radial-gradient(circle at 85% 78%, rgba(245,158,11,0.10), transparent 46%),
  linear-gradient(rgba(245,247,250,0.035) 1px, transparent 1px),
  linear-gradient(90deg, rgba(245,247,250,0.035) 1px, transparent 1px);
  background-size:100% 100%,100% 100%,60px 60px,60px 60px; }
.pill { font-family:Menlo,monospace; font-weight:700; letter-spacing:0.08em; border-radius:8px; }
.amber{color:#F59E0B}.cyan{color:#22D3EE}.red{color:#EF4444}.green{color:#22C55E}.muted{color:rgba(245,247,250,0.62)}
.labels { position:absolute; left:60px; width:860px; top:1226px; display:flex; justify-content:space-between;
  font-family:Menlo,monospace; font-weight:700; font-size:30px; }
"""

GLOW = """
<defs><filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
<feGaussianBlur stdDeviation="9" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="ambercore"><stop offset="0%" stop-color="#FFD9A0"/><stop offset="55%" stop-color="#F59E0B"/><stop offset="100%" stop-color="#B45309"/></radialGradient>
</defs>"""

TITLE = "¿El fin del Transformer puro?"


def network_svg(lit: set, seed: int = 42) -> str:
    rng = random.Random(seed)
    nodes = []
    for _ in range(46):
        a = rng.uniform(0, 2 * math.pi)
        r = math.sqrt(rng.uniform(0, 1))
        nodes.append((430 + r * 355 * math.cos(a), 255 + r * 195 * math.sin(a), rng.uniform(6, 13)))
    edges, circles = [], []
    for i, (x, y, _) in enumerate(nodes):
        for j in sorted(range(len(nodes)), key=lambda j: (nodes[j][0]-x)**2 + (nodes[j][1]-y)**2)[1:3]:
            if i < j:
                hot = i in lit or j in lit
                edges.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{nodes[j][0]:.0f}" y2="{nodes[j][1]:.0f}" stroke="{"rgba(245,158,11,0.55)" if hot else "rgba(125,190,235,0.20)"}" stroke-width="{2.2 if hot else 1.2}"/>')
    for i, (x, y, r) in enumerate(nodes):
        if i in lit:
            circles.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+5:.0f}" fill="url(#ambercore)" filter="url(#glow)"/>')
        else:
            circles.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#16202E" stroke="rgba(34,211,238,0.55)" stroke-width="2"/>')
    return f'<svg width="860" height="520" viewBox="0 0 860 520">{GLOW}{"".join(edges)}{"".join(circles)}</svg>'


def matrix_svg() -> str:
    def grid(x0: int, sparse: bool) -> str:
        cells = []
        for r in range(10):
            for c in range(10):
                if sparse:
                    on = abs(r - c) <= 1 or c in (0, 5)
                    fill = "#F59E0B" if on else "#101826"
                    op = "1" if on else "0.55"
                else:
                    fill, op = "#F59E0B", "0.34"
                cells.append(f'<rect x="{x0 + c*38}" y="{r*38}" width="32" height="32" rx="6" fill="{fill}" opacity="{op}"/>')
        return "".join(cells)
    return f'<svg width="860" height="390" viewBox="0 0 860 390">{grid(10, False)}{grid(470, True)}</svg>'


def curves_svg() -> str:
    return f'''<svg width="860" height="520" viewBox="0 0 860 520">{GLOW}
<line x1="90" y1="60" x2="90" y2="450" stroke="rgba(245,247,250,0.35)" stroke-width="2"/>
<line x1="90" y1="450" x2="700" y2="450" stroke="rgba(245,247,250,0.35)" stroke-width="2"/>
<path d="M90,450 C320,445 560,360 660,90" fill="none" stroke="#EF4444" stroke-width="5"/>
<path d="M90,450 C300,440 520,380 660,235" fill="none" stroke="#F59E0B" stroke-width="5"/>
<path d="M90,450 L660,300" fill="none" stroke="#22D3EE" stroke-width="5"/>
<circle cx="660" cy="90" r="10" fill="#EF4444" filter="url(#glow)"/>
<circle cx="660" cy="235" r="10" fill="#F59E0B" filter="url(#glow)"/>
<circle cx="660" cy="300" r="10" fill="#22D3EE" filter="url(#glow)"/>
<text x="685" y="98" fill="#EF4444" font-family="Menlo" font-size="27" font-weight="700">CUADRÁTICA</text>
<text x="685" y="243" fill="#F59E0B" font-family="Menlo" font-size="27" font-weight="700">HÍBRIDA</text>
<text x="685" y="308" fill="#22D3EE" font-family="Menlo" font-size="27" font-weight="700">LINEAL</text>
<text x="90" y="495" fill="rgba(245,247,250,0.6)" font-family="Menlo" font-size="23">LONGITUD DEL CONTEXTO →</text>
<text x="30" y="80" fill="rgba(245,247,250,0.6)" font-family="Menlo" font-size="23" transform="rotate(-90 30 80)">COSTE</text>
</svg>'''


def hybrid_svg() -> str:
    blocks = ""
    for i, (label, col, sub) in enumerate([
        ("ATENCIÓN", "#F59E0B", "detalle exacto"),
        ("ESTADO", "#22D3EE", "resumen lineal"),
        ("ATENCIÓN", "#F59E0B", "detalle exacto"),
    ]):
        x = 15 + i * 300
        blocks += f'<rect x="{x}" y="150" width="230" height="180" rx="22" fill="#0E1726" stroke="{col}" stroke-width="4"/>'
        blocks += f'<text x="{x+115}" y="232" fill="#F5F7FA" font-family="Menlo" font-size="32" font-weight="700" text-anchor="middle">{label}</text>'
        blocks += f'<text x="{x+115}" y="278" fill="rgba(245,247,250,0.62)" font-size="24" text-anchor="middle">{sub}</text>'
        if i < 2:
            blocks += f'<line x1="{x+232}" y1="240" x2="{x+298}" y2="240" stroke="rgba(245,247,250,0.5)" stroke-width="4"/>'
    return f'''<svg width="860" height="520" viewBox="0 0 860 520">{GLOW}{blocks}
<rect x="265" y="392" width="330" height="74" rx="37" fill="url(#ambercore)" filter="url(#glow)"/>
<text x="430" y="442" fill="#0B0F14" font-family="Menlo" font-size="36" font-weight="700" text-anchor="middle">HÍBRIDO</text>
</svg>'''


def page(body: str) -> str:
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bg"></div>{body}</body></html>'


SCENES = {
    "card": page(f"""
<img src="{LOGO}" style="position:absolute;left:370px;top:600px;width:340px;height:340px;object-fit:cover;border-radius:28px">
<div style="position:absolute;left:60px;top:1010px;width:860px;text-align:center;font-size:58px;font-weight:800;line-height:1.15">¿El fin del Transformer<br><span class="amber">puro?</span></div>"""),
    "e01": page(f"""
<div class="pill amber" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(245,158,11,0.55);background:rgba(245,158,11,0.12)">LA DUDA</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">¿Ya tiene<br><span class="amber">sustituto</span>?</div>
<div style="position:absolute;left:60px;top:610px;width:860px;height:520px">
<div style="position:relative;width:560px;margin:90px auto 0;font-family:Menlo,monospace;font-size:185px;font-weight:700;color:#EF4444;text-align:center">O(n²)<span style="position:absolute;left:52px;top:118px;width:400px;height:16px;background:linear-gradient(90deg,#F59E0B,#EF4444);transform:rotate(-9deg);border-radius:8px"></span></div>
</div>
<div class="labels"><span class="red">COSTE AL CUADRADO</span><span class="cyan">¿Y AHORA QUÉ?</span></div>"""),
    "e02": page(f"""
<div class="pill amber" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(245,158,11,0.55);background:rgba(245,158,11,0.12)">ATENCIÓN DISPERSA</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">Vecinos y anclajes,<br><span class="amber">no todo a la vez</span></div>
<div style="position:absolute;left:60px;top:560px;font-family:Menlo,monospace;font-size:26px;font-weight:700"><span style="position:absolute;left:10px" class="muted">COMPLETA</span><span style="position:absolute;left:470px" class="amber">DISPERSA</span></div>
<div style="position:absolute;left:60px;top:620px">{matrix_svg()}</div>
<div class="labels"><span class="muted">MIRAR TODO EL TEXTO</span><span class="amber">VECINOS + ANCLAJES CLAVE</span></div>
<div class="muted" style="position:absolute;left:60px;top:1272px;font-size:25px">Esquema ilustrativo</div>"""),
    "e03": page(f"""
<div class="pill cyan" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(34,211,238,0.55);background:rgba(34,211,238,0.12)">SUBCUADRÁTICAS</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">Resumir la secuencia:<br><span class="cyan">coste casi lineal</span></div>
<div style="position:absolute;left:60px;top:600px">{curves_svg()}</div>
<div class="muted" style="position:absolute;left:60px;top:1272px;font-size:25px">Curvas ilustrativas</div>"""),
    "e04": page(f"""
<div class="pill amber" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(245,158,11,0.55);background:rgba(245,158,11,0.12)">LO QUE FUNCIONA</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">El clásico sigue fuerte.<br><span class="amber">Gana lo híbrido</span>.</div>
<div style="position:absolute;left:60px;top:600px">{hybrid_svg()}</div>
<div class="labels"><span class="green">HARDWARE OPTIMIZADO</span><span class="amber">DETALLE EXACTO</span></div>
<div class="muted" style="position:absolute;left:60px;top:1272px;font-size:25px">Esquema ilustrativo</div>"""),
    "e05": page(f"""
<div class="pill amber" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(245,158,11,0.55);background:rgba(245,158,11,0.12)">REMATE</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">No es un entierro,<br><span class="amber">es una evolución</span>.</div>
<div style="position:absolute;left:60px;top:600px">{network_svg({11, 22, 35}, seed=99)}</div>
<div style="position:absolute;left:60px;top:1240px;width:860px;text-align:center">
<div style="font-size:64px;font-weight:900;letter-spacing:-0.02em"><span class="cyan">Byte</span><span style="color:rgba(245,247,250,0.55)">Vs</span><span class="amber">AI</span></div>
<div class="muted" style="font-family:Menlo,monospace;font-size:22px;letter-spacing:0.14em;margin-top:10px">DESMONTANDO LA IA PASO A PASO</div>
</div>"""),
}


def main() -> None:
    for name, html in SCENES.items():
        html_path = BASE / f"{name}.html"
        png_path = BASE / f"{name}.png"
        html_path.write_text(html)
        subprocess.check_call([
            CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
            "--hide-scrollbars", "--window-size=1080,1920",
            "--force-device-scale-factor=1", "--default-background-color=05080D",
            f"--screenshot={png_path}", f"file://{html_path}",
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"rendered {png_path.name}")


if __name__ == "__main__":
    main()
