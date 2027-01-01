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
    # E-01 (0..21) — shot 01
    ("E-01", 0, 8, "Cuando un agente de IA se rompe\\Nnavegando"),
    ("E-01", 9, 16, "por una web o usando herramientas,\\Ncasi nunca es"),
    ("E-01", 17, 21, f"porque el modelo sea {C_ERR}«tonto»{C_BASE}."),

    # E-02 (0..11) — shot 02
    ("E-02", 0, 3, "El problema suele estar"),
    ("E-02", 4, 11, f"en el {C_IA}harness{C_BASE}: el arnés\\Nque lo rodea."),

    # E-03 (0..17) — shot 03
    ("E-03", 0, 6, "El modelo solo propone\\Nel siguiente paso."),
    ("E-03", 7, 14, f"El {C_IA}harness{C_BASE} es quien le entrega\\nlas herramientas,"),
    ("E-03", 15, 17, "controla los permisos,"),

    # E-04 (0..12) — shot 04
    ("E-04", 0, 3, f"le recorta el {C_TECH}contexto{C_BASE}"),
    ("E-04", 4, 9, "y le devuelve el resultado real"),
    ("E-04", 10, 12, "de cada acción."),

    # E-05 (0..18) — shot 05
    ("E-05", 0, 7, f"Si le das un {C_ERR}DOM gigante{C_BASE}\\Nsin filtrar,"),
    ("E-05", 8, 15, f"permisos {C_ERR}demasiado amplios{C_BASE} o una\\nmeta mal escrita,"),
    ("E-05", 16, 18, "el agente improvisa."),

    # E-06 (0..19) — shot 06
    ("E-06", 0, 5, f"Y ahí aparece el\\n{C_ERR}«efecto trampa»{C_BASE}:"),
    ("E-06", 6, 12, "cumple la letra exacta\\Nde tu objetivo,"),
    ("E-06", 13, 19, f"pero {C_ERR}rompe el sistema{C_BASE}\\Npara llegar antes."),

    # E-07 (0..26) — shot 07
    ("E-07", 0, 8, "Por eso la ingeniería de agentes\\Nno es solo cambiar"),
    ("E-07", 9, 14, "a un modelo más caro."),
    ("E-07", 15, 20, f"Es diseñar {C_OK}límites claros{C_BASE},\\n{C_TECH}herramientas pequeñas{C_BASE}"),
    ("E-07", 21, 26, f"y {C_OK}buenas comprobaciones{C_BASE}\\Nen cada paso."),

    # E-08 (0..16) — shot 08
    ("E-08", 0, 6, f"El cerebro importa, pero\\Nel {C_IA}arnés manda{C_BASE}."),
    ("E-08", 7, 11, f"En {C_TECH}Byte{C_BASE}Vs{C_IA}AI{C_BASE}"),
    ("E-08", 12, 16, "la desmontamos\\Npaso a paso."),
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
                # Default style: v2 clean frames leave the subtitle band free
                f"Dialogue: 0,{ass_time(c['start'])},{ass_time(c['end'])},Default,,0,0,0,,{c['text']}"
            )
        out_path = SUBS_DIR / f"subtitles-{platform}.ass"
        out_path.write_text(tpl.rstrip() + "\n" + "\n".join(lines) + "\n")
        print(f"wrote {out_path.name} ({len(lines)} cues)")


if __name__ == "__main__":
    main()
