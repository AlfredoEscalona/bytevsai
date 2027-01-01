import json
from pathlib import Path

SUBS_DIR = Path(__file__).parent
VIDEO_DIR = SUBS_DIR.parent
ROOT_DIR = VIDEO_DIR.parent.parent
TL = json.loads((VIDEO_DIR / "audio" / "timeline.json").read_text())

# The video opens with a silent 2s title card (logo + title only);
# voice and subtitles start after it.
CARD_OFFSET = 2.0

C_BASE = r"{\c&H00FAF7F5&}"
C_TECH = r"{\c&H00EED322&}"
C_IA = r"{\c&H000B9EF5&}"
C_ERR = r"{\c&H004444EF&}"
C_OK = r"{\c&H005EC522&}"

# Manual curated subtitle cues mapped to exact WordBoundary indices per scene
# (scene_id, word_start_idx, word_end_idx_inclusive, ass_text)
CUE_SPECS = [
    # E-01 (0..31)
    ("E-01", 0, 7, "Si el cuello de botella del\\NTransformer era"),
    ("E-01", 8, 12, f"comparar cada palabra\\Ncon todas"),
    ("E-01", 13, 19, f"ese coste {C_ERR}al cuadrado{C_BASE},\\n¿ya tiene sustituto?"),
    ("E-01", 20, 26, "La respuesta corta es:\\Nno del todo,"),
    ("E-01", 27, 31, f"pero sí {C_OK}alternativas muy serias{C_BASE}."),

    # E-02 (0..32)
    ("E-02", 0, 6, f"Por un lado está la {C_IA}atención dispersa{C_BASE}"),
    ("E-02", 7, 9, "o por ventanas:"),
    ("E-02", 10, 19, "en vez de mirar todo el texto\\Na la vez,"),
    ("E-02", 20, 26, f"el modelo se fija en {C_TECH}vecinos cercanos{C_BASE}"),
    ("E-02", 27, 32, f"y en unos pocos\\N{C_IA}anclajes clave{C_BASE}."),

    # E-03 (0..38)
    ("E-03", 0, 4, "Por otro, las arquitecturas\\Nsubcuadráticas,"),
    ("E-03", 5, 11, "como los modelos de espacio\\Nde estados"),
    ("E-03", 12, 18, "o variantes híbridas, intentan\\nresumir la secuencia"),
    ("E-03", 19, 27, f"con un coste mucho más\\n{C_OK}cercano a lo lineal{C_BASE}."),
    ("E-03", 28, 33, "En contextos larguísimos o\\nen streaming,"),
    ("E-03", 34, 38, f"eso ahorra {C_OK}memoria y latencia{C_BASE}."),

    # E-04 (0..38)
    ("E-04", 0, 8, "Pero el Transformer clásico sigue\\nteniendo una ventaja brutal:"),
    ("E-04", 9, 12, f"su {C_OK}hardware está hiperoptimizado{C_BASE}"),
    ("E-04", 13, 19, f"y su capacidad de recuperar\\N{C_OK}detalles exactos{C_BASE}"),
    ("E-04", 20, 27, "en medio del texto es\\ndifícil de igualar."),
    ("E-04", 28, 34, f"Por eso hoy gana más\\nlo {C_IA}híbrido{C_BASE}"),
    ("E-04", 35, 38, "que el reemplazo total."),

    # E-05 (0..18)
    ("E-05", 0, 4, f"No es un {C_ERR}entierro{C_BASE},"),
    ("E-05", 5, 8, f"es una {C_IA}evolución por tramos{C_BASE}."),
    ("E-05", 9, 13, f"En {C_TECH}Byte{C_BASE}Vs{C_IA}AI{C_BASE}"),
    ("E-05", 14, 18, "la desmontamos\\Npaso a paso."),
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
        start_a = sc["words"][wi]["start"]
        end_a = sc["words"][wj]["end"]
        # Extend end slightly to next cue or scene end for comfortable reading
        if idx + 1 < len(CUE_SPECS):
            nsid, nwi, _, _ = CUE_SPECS[idx + 1]
            next_start = scene_map[nsid]["words"][nwi]["start"]
            end_a = min(max(end_a + 0.12, end_a), next_start - 0.02)
        else:
            end_a = min(sc["scene_end"] - 0.05, end_a + 0.35)
        cues.append({
            "scene": sid,
            "start": round(start_a + CARD_OFFSET, 3),
            "end": round(max(end_a, start_a + 0.35) + CARD_OFFSET, 3),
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
