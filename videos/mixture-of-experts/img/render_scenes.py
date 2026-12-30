"""Render final scene frames (1080x1920) as exact vector SVG compositions.

Direction approved by the user on 2026-12-30 (see ../direccion-visual.md):
generated illustration was unavailable (empty Console balance), so the
approved technique is controlled SVG diagrams over the dark studio world,
with the real logo and all text as exact layers. Subtitles are burned later
from subs/*.ass — frames here carry no fake subtitle.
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
.amber{color:#F59E0B}.cyan{color:#22D3EE}.red{color:#EF4444}.muted{color:rgba(245,247,250,0.62)}
.labels { position:absolute; left:60px; width:860px; top:1226px; display:flex; justify-content:space-between;
  font-family:Menlo,monospace; font-weight:700; font-size:30px; }
"""

GLOW = """
<defs><filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
<feGaussianBlur stdDeviation="9" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="ambercore"><stop offset="0%" stop-color="#FFD9A0"/><stop offset="55%" stop-color="#F59E0B"/><stop offset="100%" stop-color="#B45309"/></radialGradient>
</defs>"""


def network_svg(lit: set, seed: int = 42) -> str:
    rng = random.Random(seed)
    nodes = []
    for _ in range(46):
        a = rng.uniform(0, 2 * math.pi)
        r = math.sqrt(rng.uniform(0, 1))
        x = 430 + r * 355 * math.cos(a)
        y = 255 + r * 195 * math.sin(a)
        nodes.append((x, y, rng.uniform(6, 13)))
    edges = []
    for i, (x, y, _) in enumerate(nodes):
        near = sorted(range(len(nodes)), key=lambda j: (nodes[j][0]-x)**2 + (nodes[j][1]-y)**2)[1:3]
        for j in near:
            if i < j:
                hot = i in lit or j in lit
                edges.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{nodes[j][0]:.0f}" y2="{nodes[j][1]:.0f}" stroke="{"rgba(245,158,11,0.55)" if hot else "rgba(125,190,235,0.20)"}" stroke-width="{2.2 if hot else 1.2}"/>')
    circles = []
    for i, (x, y, r) in enumerate(nodes):
        if i in lit:
            circles.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+5:.0f}" fill="url(#ambercore)" filter="url(#glow)"/>')
        else:
            circles.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#16202E" stroke="rgba(34,211,238,0.55)" stroke-width="2"/>')
    return f'<svg width="860" height="520" viewBox="0 0 860 520">{GLOW}{"".join(edges)}{"".join(circles)}</svg>'


def router_svg() -> str:
    experts = []
    for i in range(8):
        cx = 655 if i % 2 == 0 else 795
        cy = 52 + (i // 2) * 98
        experts.append((cx, cy, i in (2, 5)))
    lines = []
    for cx, cy, lit in experts:
        col = "#F59E0B" if lit else "rgba(125,190,235,0.30)"
        lines.append(f'<line x1="430" y1="250" x2="{cx-32}" y2="{cy}" stroke="{col}" stroke-width="{3.5 if lit else 1.5}"/>')
    nodes = []
    for cx, cy, lit in experts:
        if lit:
            nodes.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="url(#ambercore)" filter="url(#glow)"/>')
        else:
            nodes.append(f'<circle cx="{cx}" cy="{cy}" r="32" fill="#101826" stroke="rgba(125,190,235,0.45)" stroke-width="2"/>')
    return f'''<svg width="860" height="500" viewBox="0 0 860 500">{GLOW}
<line x1="150" y1="250" x2="300" y2="250" stroke="#F59E0B" stroke-width="4"/>
<circle cx="105" cy="250" r="30" fill="url(#ambercore)" filter="url(#glow)"/>
<rect x="305" y="185" width="170" height="130" rx="22" fill="#0E1726" stroke="#F59E0B" stroke-width="3"/>
<rect x="335" y="212" width="110" height="76" rx="14" fill="none" stroke="rgba(34,211,238,0.65)" stroke-width="2"/>
<circle cx="390" cy="250" r="14" fill="#22D3EE"/>
{''.join(lines)}{''.join(nodes)}</svg>'''


def vram_svg() -> str:
    mods = []
    for row in range(4):
        for col in range(5):
            x = 84 + col * 104
            y = 58 + row * 92
            if (row, col) == (1, 2):
                mods.append(f'<rect x="{x}" y="{y}" width="92" height="76" rx="10" fill="url(#ambercore)" filter="url(#glow)"/>')
            else:
                mods.append(f'<rect x="{x}" y="{y}" width="92" height="76" rx="10" fill="#111A29" stroke="rgba(125,190,235,0.40)" stroke-width="2"/><rect x="{x+10}" y="{y+10}" width="72" height="8" rx="4" fill="rgba(245,158,11,0.35)"/>')
    return f'''<svg width="860" height="500" viewBox="0 0 860 500">{GLOW}
<rect x="60" y="34" width="560" height="410" rx="18" fill="#0A111E" stroke="rgba(125,190,235,0.35)" stroke-width="2"/>
{''.join(mods)}
<line x1="620" y1="250" x2="700" y2="250" stroke="#F59E0B" stroke-width="4"/>
<rect x="705" y="175" width="130" height="150" rx="16" fill="#141E2E" stroke="#F59E0B" stroke-width="3"/>
<rect x="738" y="208" width="64" height="84" rx="10" fill="url(#ambercore)" filter="url(#glow)"/>
</svg>'''


def page(body: str) -> str:
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bg"></div>{body}</body></html>'


SCENES = {
    "e01": page(f"""
<img src="{LOGO}" style="position:absolute;left:60px;top:260px;width:150px;height:150px;object-fit:cover;border-radius:12px">
<div style="position:absolute;left:232px;top:282px;font-size:45px;font-weight:800;line-height:1.15">MoE: gigante, pero<br><span class="amber">solo enciende una parte</span></div>
<div style="position:absolute;left:60px;top:462px;font-size:64px;font-weight:800;line-height:1.08">Enorme por fuera,<br><span class="amber">mínimo por token.</span></div>
<div style="position:absolute;left:60px;top:640px">{network_svg({7, 23, 38})}</div>
<div class="labels"><span class="amber">2-3 ENCENDIDOS POR TOKEN</span><span class="cyan">EL RESTO, APAGADO</span></div>"""),
    "e02": page(f"""
<div class="pill cyan" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(34,211,238,0.55);background:rgba(34,211,238,0.12)">MODELO DENSO</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">Cada palabra pasa por<br><span class="amber">todos los parámetros</span>.</div>
<div style="position:absolute;left:60px;top:600px">{network_svg(set(range(46)), seed=7)}</div>
<div class="labels"><span class="amber" style="white-space:nowrap">TODO ENCENDIDO</span><span class="cyan" style="white-space:nowrap">HOSPITAL ENTERO · IBUPROFENO</span></div>"""),
    "e03": page(f"""
<div class="pill amber" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(245,158,11,0.55);background:rgba(245,158,11,0.12)">ROUTER · RECEPCIONISTA</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">Un token entra.<br>El router <span class="amber">elige</span>.</div>
<div style="position:absolute;left:60px;top:600px">{router_svg()}</div>
<div class="labels"><span class="cyan">TOKEN</span><span class="amber">ROUTER</span><span class="amber">2-3 EXPERTOS</span></div>
<div class="muted" style="position:absolute;left:60px;top:1272px;font-size:25px">Esquema ilustrativo</div>"""),
    "e04": page(f"""
<div class="pill red" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(239,68,68,0.55);background:rgba(239,68,68,0.12)">LA FACTURA REAL</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">La memoria se paga<br><span class="red">entera</span>.</div>
<div style="position:absolute;left:60px;top:600px">{vram_svg()}</div>
<div class="labels"><span class="red">VRAM · TODOS LOS EXPERTOS</span><span class="amber">ACTIVO · SOLO 2-3</span></div>
<div class="muted" style="position:absolute;left:60px;top:1272px;font-size:25px">Esquema ilustrativo</div>"""),
    "e05": page(f"""
<div class="pill amber" style="position:absolute;left:60px;top:260px;font-size:27px;padding:12px 18px;border:2px solid rgba(245,158,11,0.55);background:rgba(245,158,11,0.12)">REMATE</div>
<div style="position:absolute;left:60px;top:330px;font-size:72px;font-weight:800;line-height:1.08">Menos fuerza bruta,<br><span class="amber">más especialización</span>.</div>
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
