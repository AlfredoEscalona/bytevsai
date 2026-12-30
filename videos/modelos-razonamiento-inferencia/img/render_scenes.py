import subprocess
from pathlib import Path

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
IMG_DIR = Path(__file__).parent

COMMON_CSS = r"""
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px; height: 1920px; overflow: hidden;
  background: #0B0F14; color: #F5F7FA;
  font-family: "SF Compact Display", "SF Pro Display", -apple-system, sans-serif;
  -webkit-font-smoothing: antialiased;
}
.bg-grid {
  position: absolute; inset: 0;
  background-image:
    radial-gradient(circle at 22% 18%, rgba(34,211,238,0.10), transparent 42%),
    radial-gradient(circle at 82% 72%, rgba(245,158,11,0.09), transparent 44%),
    linear-gradient(rgba(245,247,250,0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(245,247,250,0.03) 1px, transparent 1px);
  background-size: 100% 100%, 100% 100%, 60px 60px, 60px 60px;
}
/* Contenido dentro de zona segura común (brand.md): x 60..920 (860px), y 250..1440 */
/* Reservamos desde ~y1200 libre para subtítulos .ass */
.safe {
  position: absolute;
  left: 60px; top: 260px; width: 860px; height: 920px;
  display: flex; flex-direction: column;
}
.topbar {
  display: flex; align-items: center; justify-content: space-between;
  margin-bottom: 26px;
}
.pill {
  font-family: "Menlo", monospace; font-size: 24px; font-weight: 700;
  letter-spacing: 0.08em; padding: 10px 18px; border-radius: 8px;
  text-transform: uppercase; display: inline-flex; align-items: center; gap: 10px;
}
.pill-cyan { color: #22D3EE; background: rgba(34,211,238,0.12); border: 2px solid rgba(34,211,238,0.55); }
.pill-amber { color: #F59E0B; background: rgba(245,158,11,0.12); border: 2px solid rgba(245,158,11,0.55); }
.pill-red { color: #EF4444; background: rgba(239,68,68,0.12); border: 2px solid rgba(239,68,68,0.55); }
.pill-green { color: #22C55E; background: rgba(34,197,94,0.12); border: 2px solid rgba(34,197,94,0.55); }
.step {
  font-family: "Menlo", monospace; font-size: 22px; color: rgba(245,247,250,0.55);
  letter-spacing: 0.06em;
}
.h1 {
  font-size: 68px; font-weight: 800; line-height: 1.06; letter-spacing: -0.02em;
  margin-bottom: 24px;
}
.muted { color: rgba(245,247,250,0.68); }
.cyan { color: #22D3EE; }
.amber { color: #F59E0B; }
.red { color: #EF4444; }
.green { color: #22C55E; }
.mono { font-family: "Menlo", monospace; }
.card {
  background: rgba(15, 22, 31, 0.92);
  border: 2px solid rgba(245,247,250,0.14);
  border-radius: 20px; padding: 30px;
}
.card-cyan { border-color: rgba(34,211,238,0.45); }
.card-amber { border-color: rgba(245,158,11,0.45); }
.card-red { border-color: rgba(239,68,68,0.50); }
.card-green { border-color: rgba(34,197,94,0.45); }
.bar-track { height: 26px; border-radius: 13px; background: rgba(245,247,250,0.10); overflow: hidden; }
.bar-fill { height: 100%; border-radius: 13px; }
"""

def page(body: str) -> str:
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><style>{COMMON_CSS}</style></head>
<body><div class="bg-grid"></div>
<div class="safe">{body}</div>
</body></html>"""


SCENES = {
    "e01": page("""
      <div class="topbar">
        <span class="pill pill-amber">INFERENCE · EL CAMBIO</span>
        <span class="step">01 / 05</span>
      </div>
      <div class="h1">El cómputo ya no se gasta<br>solo <span class="amber">entrenando</span></div>
      <div class="card card-cyan" style="margin-bottom:24px; opacity:0.75;">
        <div class="mono cyan" style="font-size:23px; font-weight:700; margin-bottom:10px;">ANTES · TRAINING</div>
        <div style="font-size:40px; font-weight:800;">Modelos <span class="muted">más grandes</span></div>
        <div class="muted" style="font-size:26px; margin-top:8px;">la carrera era escalar el entrenamiento</div>
      </div>
      <div class="card card-amber">
        <div class="mono amber" style="font-size:23px; font-weight:700; margin-bottom:10px;">AHORA · INFERENCE</div>
        <div style="font-size:40px; font-weight:800;">Gastar cómputo<br><span class="amber">al responder</span></div>
        <div class="muted" style="font-size:26px; margin-top:8px;">tokens de trabajo <em>después</em> de tu pregunta</div>
      </div>
    """),

    "e02": page("""
      <div class="topbar">
        <span class="pill pill-cyan">1 PASE vs PENSAR</span>
        <span class="step">02 / 05</span>
      </div>
      <div class="h1">De golpe <span class="muted">vs.</span><br><span class="amber">paso a paso</span></div>
      <div class="card card-cyan" style="margin-bottom:24px;">
        <div class="mono cyan" style="font-size:23px; font-weight:700; margin-bottom:16px;">CLÁSICO · 1 PASE DIRECTO</div>
        <div style="display:flex; align-items:center; gap:18px;">
          <span class="pill pill-cyan" style="font-size:24px;">pregunta</span>
          <span class="mono" style="font-size:34px; color:#22D3EE;">→</span>
          <span style="font-size:34px; font-weight:800;">⚡ respuesta</span>
        </div>
        <div class="muted" style="font-size:26px; margin-top:14px;">como un reflejo: sin revisar nada</div>
      </div>
      <div class="card card-amber">
        <div class="mono amber" style="font-size:23px; font-weight:700; margin-bottom:16px;">RAZONAMIENTO · TOKENS INTERNOS</div>
        <div style="display:flex; gap:12px; flex-wrap:wrap; align-items:center;">
          <span class="pill pill-amber" style="font-size:23px;">comprueba</span>
          <span class="mono" style="font-size:28px; color:#F59E0B;">→</span>
          <span class="pill pill-amber" style="font-size:23px;">descarta</span>
          <span class="mono" style="font-size:28px; color:#F59E0B;">→</span>
          <span class="pill pill-green" style="font-size:23px;">corrige</span>
        </div>
        <div style="margin-top:18px; font-size:34px; font-weight:800;">…y <span class="amber">después</span> responde</div>
      </div>
    """),

    "e03": page("""
      <div class="topbar">
        <span class="pill pill-red">LA FACTURA</span>
        <span class="step">03 / 05</span>
      </div>
      <div class="h1">Piensa más:<br><span class="green">precisión ↑</span> · <span class="red">coste ↑</span></div>
      <div class="card card-red">
        <div class="mono green" style="font-size:23px; font-weight:700; margin-bottom:10px;">PRECISIÓN · LÓGICA / CÓDIGO / MATES</div>
        <div class="muted mono" style="font-size:20px; margin-bottom:6px;">razonamiento</div>
        <div class="bar-track" style="margin-bottom:20px;"><div class="bar-fill" style="width:88%; background:#22C55E;"></div></div>
        <div class="muted mono" style="font-size:20px; margin-bottom:6px;">directa</div>
        <div class="bar-track" style="margin-bottom:26px;"><div class="bar-fill" style="width:34%; background:rgba(34,197,94,0.45);"></div></div>
        <div class="mono red" style="font-size:23px; font-weight:700; margin-bottom:10px;">A CAMBIO · MÁS TOKENS</div>
        <div style="display:flex; gap:14px;">
          <div style="flex:1;"><div class="muted mono" style="font-size:20px; margin-bottom:6px;">latencia ↑</div><div class="bar-track"><div class="bar-fill" style="width:82%; background:#EF4444;"></div></div></div>
          <div style="flex:1;"><div class="muted mono" style="font-size:20px; margin-bottom:6px;">coste/consulta ↑</div><div class="bar-track"><div class="bar-fill" style="width:82%; background:#EF4444;"></div></div></div>
        </div>
        <div class="muted" style="font-size:22px; margin-top:22px;">comparación cualitativa e ilustrativa — sin cifras de un proveedor concreto</div>
      </div>
      <div class="mono muted" style="font-size:19px; margin-top:18px;">test-time compute: arXiv:2408.03314 · DeepSeek-R1: arXiv:2501.12948</div>
    """),

    "e04": page("""
      <div class="topbar">
        <span class="pill pill-green">ENRUTAR · INGENIERÍA REAL</span>
        <span class="step">04 / 05</span>
      </div>
      <div class="h1">Cada consulta<br>a <span class="amber">su carril</span></div>
      <div style="text-align:center; margin-bottom:22px;">
        <span class="pill" style="font-size:28px; border:2px solid rgba(245,247,250,0.4); color:#F5F7FA; background:rgba(245,247,250,0.06);">CONSULTA</span>
        <div class="mono amber" style="font-size:40px; margin-top:10px;">↓</div>
      </div>
      <div style="display:flex; gap:20px;">
        <div class="card card-green" style="flex:1; text-align:center;">
          <div class="mono" style="font-size:22px; color:rgba(245,247,250,0.6); margin-bottom:8px;">SIMPLE</div>
          <div style="font-size:36px; font-weight:800; margin-bottom:10px;">modelo<br><span class="green">barato</span></div>
          <span class="pill pill-green" style="font-size:20px;">rápido · 1 pase</span>
        </div>
        <div class="card card-amber" style="flex:1; text-align:center;">
          <div class="mono" style="font-size:22px; color:rgba(245,247,250,0.6); margin-bottom:8px;">DIFÍCIL</div>
          <div style="font-size:36px; font-weight:800; margin-bottom:10px;">razonamiento<br><span class="amber">profundo</span></div>
          <span class="pill pill-amber" style="font-size:20px;">tokens internos</span>
        </div>
      </div>
      <div class="muted" style="font-size:26px; margin-top:26px; text-align:center;">no pedir siempre el modelo más pesado</div>
    """),

    "e05": page("""
      <div class="topbar">
        <span class="pill pill-amber">REMATE</span>
        <span class="step">05 / 05</span>
      </div>
      <div class="h1">Pensar más<br><span class="red">no es gratis</span></div>
      <div class="card" style="margin-bottom:26px;">
        <div class="mono" style="font-size:30px; line-height:1.6;">
          pensar <span class="amber">=</span> más <span class="amber">tokens</span><br>
          más tokens <span class="red">=</span> más <span class="red">coste</span>
        </div>
      </div>
      <div style="text-align:center; margin-top:30px;">
        <div style="font-size:64px; font-weight:900; letter-spacing:-0.02em;"><span class="cyan">Byte</span><span style="color:rgba(245,247,250,0.55);">Vs</span><span class="amber">AI</span></div>
        <div class="mono muted" style="font-size:22px; letter-spacing:0.14em; margin-top:12px;">DESMONTANDO LA IA PASO A PASO</div>
      </div>
    """),
}


def main() -> None:
    for name, html in SCENES.items():
        html_path = IMG_DIR / f"{name}.html"
        png_path = IMG_DIR / f"{name}.png"
        html_path.write_text(html)
        subprocess.check_call([
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--window-size=1080,1920",
            "--force-device-scale-factor=1",
            "--default-background-color=0B0F14",
            f"--screenshot={png_path}",
            f"file://{html_path}",
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"rendered {png_path.name}")


if __name__ == "__main__":
    main()
