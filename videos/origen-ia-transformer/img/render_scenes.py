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
/* Reservamos y 1200..1440 libre para subtítulos .ass */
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
.h2 {
  font-size: 46px; font-weight: 700; line-height: 1.12; letter-spacing: -0.015em;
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
.term-dots { display: flex; gap: 10px; margin-bottom: 18px; }
.dot { width: 14px; height: 14px; border-radius: 50%; background: rgba(245,247,250,0.22); }
.dot.r { background: #EF4444; } .dot.y { background: #F59E0B; } .dot.g { background: #22C55E; }
.footer-brand {
  position: absolute; left: 60px; top: 186px; width: 860px;
  display: flex; align-items: center; justify-content: space-between;
  font-family: "Menlo", monospace; font-size: 20px; color: rgba(245,247,250,0.42);
  letter-spacing: 0.08em;
}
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
        <span class="pill pill-amber">2017 → IA ACTUAL</span>
        <span class="step">01 / 09</span>
      </div>
      <div class="h1"><span class="amber">2017:</span> todo empezó<br>con un paper</div>
      <div class="card card-amber" style="background:#F8FAFC; color:#0F172A; border:3px solid #F59E0B; padding:38px 34px; margin-top:12px;">
        <div class="mono" style="font-size:21px; color:#991B1B; font-weight:700; margin-bottom:14px;">arXiv:1706.03762 [cs.CL] · 12 Jun 2017</div>
        <div style="font-size:52px; font-weight:900; line-height:1.08; color:#0B0F14; margin-bottom:20px;">
          <span style="background:#FDE68A; padding:2px 8px; border-radius:6px;">Attention Is All You Need</span>
        </div>
        <div style="font-size:25px; line-height:1.4; color:#334155; font-weight:500;">
          Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit,<br>
          Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin
        </div>
        <div style="margin-top:26px; padding-top:20px; border-top:2px solid #CBD5E1; font-size:24px; color:#1E293B; line-height:1.38;">
          <em>“We propose a new simple network architecture,<br>the <strong>Transformer</strong>, based solely on attention mechanisms…”</em>
        </div>
      </div>
      <div style="margin-top:28px; display:flex; gap:16px;">
        <div class="card" style="flex:1; padding:20px 24px; text-align:center;">
          <div class="mono amber" style="font-size:36px; font-weight:700;">8</div>
          <div class="muted" style="font-size:22px; margin-top:4px;">autores</div>
        </div>
        <div class="card" style="flex:1; padding:20px 24px; text-align:center;">
          <div class="mono cyan" style="font-size:36px; font-weight:700;">2017</div>
          <div class="muted" style="font-size:22px; margin-top:4px;">junio</div>
        </div>
        <div class="card" style="flex:1.4; padding:20px 24px; text-align:center;">
          <div class="mono green" style="font-size:30px; font-weight:700;">EN → DE / FR</div>
          <div class="muted" style="font-size:22px; margin-top:6px;">traducción</div>
        </div>
      </div>
    """),

    "e02": page("""
      <div class="topbar">
        <span class="pill pill-amber">PAPER + CÓDIGO</span>
        <span class="step">02 / 09</span>
      </div>
      <div class="h1">Estudio abierto<br><span class="green">+ código en GitHub</span></div>
      <div class="card card-amber" style="margin-bottom:26px;">
        <div class="mono amber" style="font-size:23px; font-weight:700; margin-bottom:10px;">ESTUDIO CIENTÍFICO</div>
        <div style="font-size:38px; font-weight:800; line-height:1.15; margin-bottom:12px;">“Attention Is All You Need”</div>
        <div class="muted" style="font-size:28px; margin-bottom:18px;">“La atención es todo lo que necesitas”</div>
        <div style="display:flex; gap:14px; flex-wrap:wrap;">
          <span class="pill pill-cyan" style="font-size:20px; padding:8px 14px;">8 autores · Google</span>
          <span class="pill pill-amber" style="font-size:20px; padding:8px 14px;">arXiv:1706.03762</span>
        </div>
      </div>
      <div class="card card-green">
        <div class="term-dots"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span></div>
        <div class="mono green" style="font-size:23px; font-weight:700; margin-bottom:12px;">IMPLEMENTACIÓN OFICIAL (OPEN SOURCE)</div>
        <div class="mono" style="font-size:30px; color:#F5F7FA; line-height:1.45; margin-bottom:18px;">
          github.com/<span class="cyan">tensorflow/tensor2tensor</span><br>
          <span class="muted">└─ models/</span><span class="amber">transformer.py</span>
        </div>
        <div style="display:flex; align-items:center; justify-content:space-between; padding-top:18px; border-top:2px solid rgba(245,247,250,0.12);">
          <span class="pill pill-green" style="font-size:22px; padding:8px 16px;">Licencia Apache 2.0</span>
          <span class="muted mono" style="font-size:22px;">reutilizable</span>
        </div>
      </div>
    """),

    "e03": page("""
      <div class="topbar">
        <span class="pill pill-cyan">TECH PREVIO · RNN</span>
        <span class="step">03 / 09</span>
      </div>
      <div class="h1"><span class="cyan">RNN:</span> leer palabra<br>por palabra</div>
      <div class="card card-cyan" style="margin-bottom:26px;">
        <div class="mono muted" style="font-size:22px; margin-bottom:20px;">CADENA SECUENCIAL (RED NEURONAL RECURRENTE)</div>
        <svg width="800" height="230" viewBox="0 0 800 230">
          <defs>
            <marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
              <path d="M0,0 L0,6 L9,3 z" fill="#22D3EE"/>
            </marker>
          </defs>
          <!-- boxes -->
          <rect x="6" y="34" width="130" height="78" rx="14" fill="rgba(34,211,238,0.22)" stroke="#22D3EE" stroke-width="3"/>
          <text x="71" y="82" fill="#F5F7FA" font-size="30" font-weight="700" text-anchor="middle">El</text>
          <text x="71" y="150" fill="#22D3EE" font-family="Menlo" font-size="20" text-anchor="middle">t₁ · 100%</text>

          <line x1="138" y1="73" x2="174" y2="73" stroke="#22D3EE" stroke-width="4" marker-end="url(#arr)"/>

          <rect x="180" y="34" width="142" height="78" rx="14" fill="rgba(34,211,238,0.16)" stroke="#22D3EE" stroke-width="3"/>
          <text x="251" y="82" fill="#F5F7FA" font-size="30" font-weight="700" text-anchor="middle">perro</text>
          <text x="251" y="150" fill="rgba(34,211,238,0.8)" font-family="Menlo" font-size="20" text-anchor="middle">t₂ · 62%</text>

          <line x1="324" y1="73" x2="360" y2="73" stroke="#22D3EE" stroke-width="4" marker-end="url(#arr)"/>

          <rect x="366" y="34" width="142" height="78" rx="14" fill="rgba(34,211,238,0.10)" stroke="rgba(34,211,238,0.65)" stroke-width="3"/>
          <text x="437" y="82" fill="#F5F7FA" font-size="30" font-weight="700" text-anchor="middle">cruzó</text>
          <text x="437" y="150" fill="rgba(34,211,238,0.55)" font-family="Menlo" font-size="20" text-anchor="middle">t₃ · 31%</text>

          <line x1="510" y1="73" x2="546" y2="73" stroke="rgba(34,211,238,0.5)" stroke-width="4" marker-end="url(#arr)"/>

          <rect x="552" y="34" width="90" height="78" rx="14" fill="rgba(34,211,238,0.06)" stroke="rgba(34,211,238,0.4)" stroke-width="2" stroke-dasharray="6,5"/>
          <text x="597" y="82" fill="rgba(245,247,250,0.55)" font-size="30" font-weight="700" text-anchor="middle">…</text>

          <line x1="644" y1="73" x2="680" y2="73" stroke="rgba(239,68,68,0.75)" stroke-width="4"/>

          <rect x="684" y="34" width="110" height="78" rx="14" fill="rgba(239,68,68,0.14)" stroke="#EF4444" stroke-width="3"/>
          <text x="739" y="82" fill="#F5F7FA" font-size="30" font-weight="700" text-anchor="middle">él</text>
          <text x="739" y="150" fill="#EF4444" font-family="Menlo" font-size="20" text-anchor="middle">tₙ · ~0%</text>

          <!-- fading memory bar -->
          <text x="6" y="198" fill="rgba(245,247,250,0.6)" font-family="Menlo" font-size="18">Memoria ilustrativa del primer token (“teléfono escacharrado”)</text>
          <rect x="6" y="210" width="788" height="12" rx="6" fill="rgba(245,247,250,0.10)"/>
          <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stop-color="#22D3EE"/>
            <stop offset="65%" stop-color="#22D3EE" stop-opacity="0.25"/>
            <stop offset="100%" stop-color="#EF4444" stop-opacity="0.8"/>
          </linearGradient>
          <rect x="6" y="210" width="788" height="12" rx="6" fill="url(#fade)"/>
        </svg>
      </div>
      <div class="card" style="display:flex; justify-content:space-between; align-items:center;">
        <div>
          <div class="mono red" style="font-size:22px; font-weight:700; margin-bottom:8px;">CUELLO DE BOTELLA EN GPU</div>
          <div class="mono" style="font-size:38px; font-weight:700;">Secuencial: <span class="red">O(n)</span></div>
          <div class="muted" style="font-size:24px; margin-top:6px;">cada paso espera al anterior</div>
        </div>
        <div style="display:grid; grid-template-columns:repeat(4, 44px); gap:10px;">
          <div style="height:44px; border-radius:8px; background:#22D3EE;"></div>
          <div style="height:44px; border-radius:8px; background:rgba(245,247,250,0.08); border:2px solid rgba(245,247,250,0.14);"></div>
          <div style="height:44px; border-radius:8px; background:rgba(245,247,250,0.08); border:2px solid rgba(245,247,250,0.14);"></div>
          <div style="height:44px; border-radius:8px; background:rgba(245,247,250,0.08); border:2px solid rgba(245,247,250,0.14);"></div>
          <div style="height:44px; border-radius:8px; background:rgba(245,247,250,0.08); border:2px solid rgba(245,247,250,0.14);"></div>
          <div style="height:44px; border-radius:8px; background:rgba(245,247,250,0.08); border:2px solid rgba(245,247,250,0.14);"></div>
          <div style="height:44px; border-radius:8px; background:rgba(245,247,250,0.08); border:2px solid rgba(245,247,250,0.14);"></div>
          <div style="height:44px; border-radius:8px; background:rgba(245,247,250,0.08); border:2px solid rgba(245,247,250,0.14);"></div>
        </div>
      </div>
    """),

    "e04": page("""
      <div class="topbar">
        <span class="pill pill-amber">TRANSFORMER · SELF-ATTENTION</span>
        <span class="step">04 / 09</span>
      </div>
      <div class="h1"><span class="amber">Toda la frase</span><br>de golpe</div>

      <div class="card card-amber" style="margin-bottom:22px; padding:26px 28px;">
        <div class="mono amber" style="font-size:21px; font-weight:700; margin-bottom:10px;">CONTEXTO 1 · ATENCIÓN A “DINERO”</div>
        <svg width="800" height="175" viewBox="0 0 800 175">
          <!-- arc banco <-> dinero -->
          <path d="M 220 96 C 220 12, 650 12, 650 96" fill="none" stroke="#F59E0B" stroke-width="6"/>
          <path d="M 220 96 C 220 40, 415 40, 415 96" fill="none" stroke="rgba(245,158,11,0.35)" stroke-width="3"/>
          <rect x="18" y="96" width="96" height="62" rx="12" fill="rgba(245,247,250,0.07)" stroke="rgba(245,247,250,0.2)" stroke-width="2"/>
          <text x="66" y="137" fill="#F5F7FA" font-size="30" font-weight="600" text-anchor="middle">El</text>

          <rect x="134" y="96" width="172" height="62" rx="12" fill="rgba(245,158,11,0.24)" stroke="#F59E0B" stroke-width="4"/>
          <text x="220" y="137" fill="#F5F7FA" font-size="31" font-weight="800" text-anchor="middle">banco</text>

          <rect x="326" y="96" width="172" height="62" rx="12" fill="rgba(245,247,250,0.07)" stroke="rgba(245,247,250,0.2)" stroke-width="2"/>
          <text x="412" y="137" fill="#F5F7FA" font-size="30" font-weight="600" text-anchor="middle">cerró</text>

          <rect x="518" y="96" width="90" height="62" rx="12" fill="rgba(245,247,250,0.07)" stroke="rgba(245,247,250,0.2)" stroke-width="2"/>
          <text x="563" y="137" fill="#F5F7FA" font-size="30" font-weight="600" text-anchor="middle">sin</text>

          <rect x="626" y="96" width="160" height="62" rx="12" fill="rgba(245,158,11,0.24)" stroke="#F59E0B" stroke-width="4"/>
          <text x="706" y="137" fill="#FDE68A" font-size="30" font-weight="800" text-anchor="middle">dinero</text>
        </svg>
      </div>

      <div class="card card-cyan" style="margin-bottom:24px; padding:26px 28px;">
        <div class="mono cyan" style="font-size:21px; font-weight:700; margin-bottom:10px;">CONTEXTO 2 · ATENCIÓN A “PARQUE”</div>
        <svg width="800" height="175" viewBox="0 0 800 175">
          <path d="M 416 96 C 416 14, 690 14, 690 96" fill="none" stroke="#22D3EE" stroke-width="6"/>
          <rect x="18" y="96" width="166" height="62" rx="12" fill="rgba(245,247,250,0.07)" stroke="rgba(245,247,250,0.2)" stroke-width="2"/>
          <text x="101" y="137" fill="#F5F7FA" font-size="28" font-weight="600" text-anchor="middle">Sentado</text>

          <rect x="200" y="96" width="120" height="62" rx="12" fill="rgba(245,247,250,0.07)" stroke="rgba(245,247,250,0.2)" stroke-width="2"/>
          <text x="260" y="137" fill="#F5F7FA" font-size="28" font-weight="600" text-anchor="middle">en el</text>

          <rect x="336" y="96" width="160" height="62" rx="12" fill="rgba(34,211,238,0.24)" stroke="#22D3EE" stroke-width="4"/>
          <text x="416" y="137" fill="#F5F7FA" font-size="31" font-weight="800" text-anchor="middle">banco</text>

          <rect x="512" y="96" width="82" height="62" rx="12" fill="rgba(245,247,250,0.07)" stroke="rgba(245,247,250,0.2)" stroke-width="2"/>
          <text x="553" y="137" fill="#F5F7FA" font-size="28" font-weight="600" text-anchor="middle">del</text>

          <rect x="610" y="96" width="176" height="62" rx="12" fill="rgba(34,211,238,0.24)" stroke="#22D3EE" stroke-width="4"/>
          <text x="698" y="137" fill="#A5F3FC" font-size="30" font-weight="800" text-anchor="middle">parque</text>
        </svg>
      </div>

      <div class="card" style="display:flex; justify-content:space-between; align-items:center; padding:24px 30px;">
        <div>
          <div class="mono green" style="font-size:21px; font-weight:700;">PARALELIZACIÓN TOTAL EN GPU</div>
          <div class="mono" style="font-size:36px; font-weight:700; margin-top:4px;">Secuencial: <span class="green">O(1)</span></div>
        </div>
        <div style="display:grid; grid-template-columns:repeat(4, 42px); gap:9px;">
          <div style="height:42px; border-radius:8px; background:#F59E0B;"></div>
          <div style="height:42px; border-radius:8px; background:#F59E0B;"></div>
          <div style="height:42px; border-radius:8px; background:#F59E0B;"></div>
          <div style="height:42px; border-radius:8px; background:#F59E0B;"></div>
          <div style="height:42px; border-radius:8px; background:#22D3EE;"></div>
          <div style="height:42px; border-radius:8px; background:#22D3EE;"></div>
          <div style="height:42px; border-radius:8px; background:#22D3EE;"></div>
          <div style="height:42px; border-radius:8px; background:#22D3EE;"></div>
        </div>
      </div>
    """),

    "e05": page("""
      <div class="topbar">
        <span class="pill pill-green">RESULTADOS DEL PAPER</span>
        <span class="step">05 / 09</span>
      </div>
      <div class="h1">Entrenamiento real<br><span class="green">y récord WMT 2014</span></div>
      <div style="display:flex; gap:20px; margin-bottom:26px;">
        <div class="card card-amber" style="flex:1; padding:32px 26px;">
          <div class="mono muted" style="font-size:22px; margin-bottom:10px;">HARDWARE</div>
          <div class="mono amber" style="font-size:48px; font-weight:700;">8× P100</div>
          <div class="muted" style="font-size:24px; margin-top:8px;">GPUs NVIDIA</div>
        </div>
        <div class="card card-cyan" style="flex:1; padding:32px 26px;">
          <div class="mono muted" style="font-size:22px; margin-bottom:10px;">TIEMPO</div>
          <div class="mono cyan" style="font-size:48px; font-weight:700;">3,5 días</div>
          <div class="muted" style="font-size:24px; margin-top:8px;">modelo “big”</div>
        </div>
      </div>
      <div class="card card-green" style="margin-bottom:22px;">
        <div class="mono green" style="font-size:22px; font-weight:700; margin-bottom:8px;">WMT 2014 · INGLÉS → FRANCÉS</div>
        <div style="display:flex; align-items:baseline; justify-content:space-between;">
          <div class="mono" style="font-size:84px; font-weight:700; color:#22C55E; line-height:1;">41.8</div>
          <div style="text-align:right;">
            <div class="mono" style="font-size:32px; font-weight:700;">BLEU</div>
            <span class="pill pill-green" style="font-size:19px; padding:6px 12px; margin-top:8px;">single-model SOTA</span>
          </div>
        </div>
      </div>
      <div class="card">
        <div class="mono muted" style="font-size:22px; margin-bottom:8px;">WMT 2014 · INGLÉS → ALEMÁN</div>
        <div style="display:flex; align-items:baseline; justify-content:space-between;">
          <div class="mono" style="font-size:66px; font-weight:700; color:#F5F7FA; line-height:1;">28.4</div>
          <div class="mono muted" style="font-size:28px;">BLEU</div>
        </div>
      </div>
      <div class="mono muted" style="font-size:19px; margin-top:20px;">Fuente: arXiv:1706.03762 (abstract, jun 2017)</div>
    """),

    "e06": page(f"""
      <div class="topbar">
        <span class="pill pill-red">LÍMITE REAL</span>
        <span class="step">06 / 09</span>
      </div>
      <div class="h1">El precio:<br><span class="red">coste cuadrático</span></div>
      <div class="card card-red" style="display:flex; flex-direction:column; align-items:center; padding:30px;">
        <div class="mono red" style="font-size:28px; font-weight:700; margin-bottom:18px;">Self-Attention: O(n² · d)</div>
        <svg width="420" height="420" viewBox="0 0 420 420">
          {"".join(
            f'<rect x="{c*35+2}" y="{r*35+2}" width="31" height="31" rx="5" fill="rgba(239,68,68,{0.22 + ((r+c)%5)*0.15:.2f})" stroke="rgba(239,68,68,0.45)" stroke-width="1"/>'
            for r in range(12) for c in range(12)
          )}
        </svg>
        <div class="mono muted" style="font-size:21px; margin-top:16px;">cada token se compara con todos (n × n)</div>
      </div>
      <div style="display:flex; gap:18px; margin-top:24px;">
        <div class="card" style="flex:1; padding:22px 24px; text-align:center;">
          <div class="mono muted" style="font-size:20px;">4 palabras</div>
          <div class="mono cyan" style="font-size:40px; font-weight:700; margin-top:6px;">16 pares</div>
        </div>
        <div class="card card-red" style="flex:1.2; padding:22px 24px; text-align:center;">
          <div class="mono muted" style="font-size:20px;">8 palabras (2×)</div>
          <div class="mono red" style="font-size:40px; font-weight:700; margin-top:6px;">64 pares (4×)</div>
        </div>
      </div>
    """),

    "e07": page("""
      <div class="topbar">
        <span class="pill pill-amber">ESCALA · 2018–2020</span>
        <span class="step">07 / 09</span>
      </div>
      <div class="h1">De traducir a<br><span class="amber">generar texto</span></div>

      <div class="card card-cyan" style="margin-bottom:24px; padding:24px 28px; display:flex; align-items:center; justify-content:space-between;">
        <div>
          <div class="mono cyan" style="font-size:22px; font-weight:700;">OCT 2018 · BERT (Google)</div>
          <div style="font-size:30px; font-weight:700; margin-top:4px;">Entender contexto bidireccional</div>
        </div>
        <span class="pill pill-cyan" style="font-size:20px; padding:8px 14px;">Encoder</span>
      </div>

      <div class="card card-amber" style="padding:30px 28px;">
        <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:26px;">
          <div class="mono amber" style="font-size:23px; font-weight:700;">RAMA GPT (OpenAI · Decoder)</div>
          <span class="mono muted" style="font-size:18px;">escala logarítmica</span>
        </div>

        <div style="margin-bottom:26px;">
          <div style="display:flex; justify-content:space-between; font-size:26px; font-weight:700; margin-bottom:10px;">
            <span>Jun 2018 · GPT-1</span><span class="mono cyan">117M</span>
          </div>
          <div style="width:100%; height:44px; background:rgba(245,247,250,0.08); border-radius:10px;">
            <div style="width:26%; height:100%; background:#22D3EE; border-radius:10px;"></div>
          </div>
        </div>

        <div style="margin-bottom:26px;">
          <div style="display:flex; justify-content:space-between; font-size:26px; font-weight:700; margin-bottom:10px;">
            <span>Feb 2019 · GPT-2</span><span class="mono amber">1,5B</span>
          </div>
          <div style="width:100%; height:44px; background:rgba(245,247,250,0.08); border-radius:10px;">
            <div style="width:58%; height:100%; background:#F59E0B; border-radius:10px;"></div>
          </div>
        </div>

        <div>
          <div style="display:flex; justify-content:space-between; font-size:26px; font-weight:700; margin-bottom:10px;">
            <span>May 2020 · GPT-3</span><span class="mono green">175B</span>
          </div>
          <div style="width:100%; height:44px; background:rgba(245,247,250,0.08); border-radius:10px;">
            <div style="width:100%; height:100%; background:linear-gradient(90deg, #F59E0B, #22C55E); border-radius:10px;"></div>
          </div>
        </div>

        <div class="mono muted" style="font-size:21px; margin-top:24px; text-align:right;">
          GPT-1 → GPT-3: <span class="green" style="font-weight:700;">~1.495× más parámetros</span>
        </div>
      </div>
    """),

    "e08": page("""
      <div class="topbar">
        <span class="pill pill-green">ALINEACIÓN · 2022</span>
        <span class="step">08 / 09</span>
      </div>
      <div class="h1">El giro final:<br><span class="green">hacerlo conversacional</span></div>

      <div class="card card-amber" style="padding:36px 32px;">
        <div class="mono amber" style="font-size:24px; font-weight:700; margin-bottom:10px;">MARZO 2022 · InstructGPT</div>
        <div style="font-size:40px; font-weight:800; line-height:1.15; margin-bottom:14px;">Aprender a seguir órdenes</div>
        <div class="muted" style="font-size:27px; line-height:1.35;">Entrenado con <strong style="color:#F5F7FA;">RLHF</strong> (aprendizaje por refuerzo con feedback humano) para ser útil y reducir salidas fuera de tema.</div>
        <div class="mono muted" style="font-size:20px; margin-top:16px;">arXiv:2203.02155</div>
      </div>

      <div style="display:flex; justify-content:center; margin:20px 0;">
        <svg width="80" height="72" viewBox="0 0 80 72">
          <line x1="40" y1="0" x2="40" y2="52" stroke="#22C55E" stroke-width="6"/>
          <polygon points="22,46 58,46 40,70" fill="#22C55E"/>
        </svg>
      </div>

      <div class="card card-green" style="padding:38px 32px;">
        <div class="mono green" style="font-size:24px; font-weight:700; margin-bottom:10px;">30 NOVIEMBRE 2022</div>
        <div style="font-size:66px; font-weight:900; line-height:1.05; margin-bottom:14px;">ChatGPT</div>
        <div class="muted" style="font-size:27px; line-height:1.35;">Modelo hermano de InstructGPT, ajustado para diálogo y lanzado como vista previa pública de investigación.</div>
        <div class="mono muted" style="font-size:20px; margin-top:16px;">openai.com/index/chatgpt</div>
      </div>
    """),

    "e09": page("""
      <div class="topbar">
        <span class="pill pill-cyan">RESUMEN</span>
        <span class="step">09 / 09</span>
      </div>
      <div class="h1">Mismo motor.<br><span class="amber">Otra escala.</span></div>

      <div class="card card-cyan" style="display:flex; align-items:center; gap:26px; margin-bottom:22px; padding:30px;">
        <div class="mono cyan" style="font-size:48px; font-weight:800;">01</div>
        <div>
          <div style="font-size:38px; font-weight:800;">Paralelizar</div>
          <div class="muted mono" style="font-size:24px; margin-top:4px;">Transformer · Self-Attention (2017)</div>
        </div>
      </div>

      <div class="card card-amber" style="display:flex; align-items:center; gap:26px; margin-bottom:22px; padding:30px;">
        <div class="mono amber" style="font-size:48px; font-weight:800;">02</div>
        <div>
          <div style="font-size:38px; font-weight:800;">Escalar</div>
          <div class="muted mono" style="font-size:24px; margin-top:4px;">117M → 175B parámetros (2018–2020)</div>
        </div>
      </div>

      <div class="card card-green" style="display:flex; align-items:center; gap:26px; margin-bottom:46px; padding:30px;">
        <div class="mono green" style="font-size:48px; font-weight:800;">03</div>
        <div>
          <div style="font-size:38px; font-weight:800;">Alinear</div>
          <div class="muted mono" style="font-size:24px; margin-top:4px;">RLHF → ChatGPT (2022)</div>
        </div>
      </div>

      <div style="text-align:center; padding-top:26px; border-top:2px solid rgba(245,247,250,0.14);">
        <div style="font-size:62px; font-weight:900; letter-spacing:-0.02em;">
          <span class="cyan">Byte</span><span class="muted" style="font-weight:500; font-size:46px;">Vs</span><span class="amber">AI</span>
        </div>
        <div class="mono muted" style="font-size:24px; margin-top:10px; letter-spacing:0.06em;">DESMONTANDO LA IA PASO A PASO</div>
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
