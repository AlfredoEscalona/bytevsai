import json
from pathlib import Path

SUBS_DIR = Path(__file__).parent
VIDEO_DIR = SUBS_DIR.parent
ROOT_DIR = VIDEO_DIR.parent.parent
TL = json.loads((VIDEO_DIR / "audio" / "timeline.json").read_text())

C_BASE = r"{\c&H00FAF7F5&}"
C_TECH = r"{\c&H00EED322&}"
C_IA = r"{\c&H000B9EF5&}"
C_ERR = r"{\c&H004444EF&}"
C_OK = r"{\c&H005EC522&}"

# Manual curated subtitle cues mapped to exact WordBoundary indices per scene
# (scene_id, word_start_idx, word_end_idx_inclusive, ass_text)
CUE_SPECS = [
    # E-01 (0..28)
    ("E-01", 0, 6, "Un modelo de IA puede\\Nser gigante"),
    ("E-01", 7, 14, f"y aun así no encender todo\\Nel {C_IA}cerebro{C_BASE}"),
    ("E-01", 15, 19, "cada vez que\\nte responde."),
    ("E-01", 20, 23, "Ese truco se llama"),
    ("E-01", 24, 28, f"{C_IA}Mixture of Experts{C_BASE}, o MoE."),

    # E-02 (0..31)
    ("E-02", 0, 6, f"En un modelo {C_TECH}denso{C_BASE}\\ntradicional, cada palabra"),
    ("E-02", 7, 13, "que procesa pasa por\\ntodos sus parámetros."),
    ("E-02", 14, 20, "Es como pedirle a\\nun hospital entero"),
    ("E-02", 21, 26, "que se reúna en\\nuna sala"),
    ("E-02", 27, 31, "solo para recetarte\\nun ibuprofeno."),

    # E-03 (0..34)
    ("E-03", 0, 7, f"Con {C_IA}MoE{C_BASE}, la red se divide\\nen especialistas."),
    ("E-03", 8, 15, f"Delante hay un {C_IA}router{C_BASE},\\nuna especie de recepcionista,"),
    ("E-03", 16, 22, f"que decide qué {C_IA}dos o tres expertos{C_BASE}"),
    ("E-03", 23, 29, "son los más adecuados\\npara cada token"),
    ("E-03", 30, 34, f"y deja el {C_TECH}resto apagado{C_BASE}."),

    # E-04 (0..48)
    ("E-04", 0, 7, "Así tienes el conocimiento\\nacumulado de un gigante,"),
    ("E-04", 8, 15, f"pero en cada paso solo\\npagas el {C_OK}cómputo{C_BASE}"),
    ("E-04", 16, 21, "de un modelo mucho\\nmás pequeño."),
    ("E-04", 22, 26, f"El truco no es {C_ERR}gratis{C_BASE}:"),
    ("E-04", 27, 33, f"todos esos expertos siguen\\nocupando memoria {C_ERR}VRAM{C_BASE},"),
    ("E-04", 34, 36, "aunque no trabajen,"),
    ("E-04", 37, 44, f"y si el {C_IA}router{C_BASE} reparte mal\\nel tráfico,"),
    ("E-04", 45, 48, f"el rendimiento {C_ERR}se resiente{C_BASE}."),

    # E-05 (0..15)
    ("E-05", 0, 5, f"Menos fuerza bruta y\\nmás {C_IA}especialización{C_BASE}."),
    ("E-05", 6, 10, f"En {C_TECH}Byte{C_BASE}Vs{C_IA}AI{C_BASE}"),
    ("E-05", 11, 15, "la desmontamos\\Npaso a paso."),
]


def ass_time(sec: float) -> str:
    cs_total = max(0, int(round(sec * 100)))
    h = cs_total // 360000
    m = (cs_total % 360000) // 6000
    s = (cs_total % 6000) // 100
    cs = cs_total % 100
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def main() -> None:
    scene_map = {s["id"]: s for s in TL["scenes"]}
    cues = []
    for idx, (sid, wi, wj, text) in enumerate(CUE_SPECS):
        sc = scene_map[sid]
        start = sc["words"][wi]["start"]
        end = sc["words"][wj]["end"]
        # Extend end slightly to next cue or scene end for comfortable reading
        if idx + 1 < len(CUE_SPECS):
            nsid, nwi, _, _ = CUE_SPECS[idx + 1]
            next_start = scene_map[nsid]["words"][nwi]["start"]
            end = min(max(end + 0.12, end), next_start - 0.02)
        else:
            end = min(sc["scene_end"] - 0.05, end + 0.35)
        cues.append({
            "scene": sid,
            "start": round(start, 3),
            "end": round(max(end, start + 0.35), 3),
            "text": text,
        })

    # Write shared source cues
    (SUBS_DIR / "source-cues.json").write_text(json.dumps(cues, ensure_ascii=False, indent=2))

    # Build platform ASS files directly from project templates
    for platform in ("reels", "tiktok"):
        tpl = (ROOT_DIR / "templates" / f"subtitles-{platform}.ass").read_text()
        lines = []
        for c in cues:
            lines.append(
                f"Dialogue: 0,{ass_time(c['start'])},{ass_time(c['end'])},Default,,0,0,0,,{c['text']}"
            )
        out_path = SUBS_DIR / f"subtitles-{platform}.ass"
        out_path.write_text(tpl.rstrip() + "\n" + "\n".join(lines) + "\n")
        print(f"wrote {out_path.name} ({len(lines)} cues)")


if __name__ == "__main__":
    main()
