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
    # E-01 (0..27)
    ("E-01", 0, 7, f"El {C_ERR}fine-tuning{C_BASE} no es\\nuna base de datos."),
    ("E-01", 8, 15, "Si intentas meter ahí precios,\\npolíticas o PDFs"),
    ("E-01", 16, 23, f"que cambian cada semana,\\nvas a {C_ERR}quemar dinero{C_BASE}"),
    ("E-01", 24, 27, f"y seguirás teniendo\\n{C_ERR}alucinaciones{C_BASE}."),

    # E-02 (0..32)
    ("E-02", 0, 4, f"El {C_IA}prompting{C_BASE} define\\nel encargo."),
    ("E-02", 5, 10, f"El {C_IA}RAG{C_BASE} aporta los\\nhechos vivos."),
    ("E-02", 11, 17, f"El {C_ERR}fine-tuning{C_BASE} ajusta cómo\\nresponde el modelo:"),
    ("E-02", 18, 27, f"su {C_OK}tono{C_BASE}, un formato estricto\\no un estilo muy específico"),
    ("E-02", 28, 32, "que cuesta explicar\\ncon ejemplos."),

    # E-03 (0..35)
    ("E-03", 0, 3, "¿Cuándo compensa de verdad?"),
    ("E-03", 4, 9, "Cuando tienes miles de\\ncasos reales,"),
    ("E-03", 10, 14, "un volumen alto de llamadas"),
    ("E-03", 15, 19, "y necesitas un modelo\\nespecializado"),
    ("E-03", 20, 25, f"más {C_OK}rápido o barato{C_BASE}\\nen inferencia."),
    ("E-03", 26, 32, "Si el problema es falta\\nde información,"),
    ("E-03", 33, 35, f"{C_ERR}no reentrenes{C_BASE}: {C_IA}recupera{C_BASE}."),

    # E-04 (0..15)
    ("E-04", 0, 5, f"Entrena la {C_IA}forma{C_BASE},\\nno el {C_ERR}archivo{C_BASE}."),
    ("E-04", 6, 10, f"En {C_TECH}Byte{C_BASE}Vs{C_IA}AI{C_BASE}"),
    ("E-04", 11, 15, "la desmontamos\\Npaso a paso."),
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

    # Build platform ASS files directly from project templates.
    # SubtitleBox (opaque box) approved by the user for this video.
    for platform in ("reels", "tiktok"):
        tpl = (ROOT_DIR / "templates" / f"subtitles-{platform}.ass").read_text()
        lines = []
        for c in cues:
            lines.append(
                f"Dialogue: 0,{ass_time(c['start'])},{ass_time(c['end'])},SubtitleBox,,0,0,0,,{c['text']}"
            )
        out_path = SUBS_DIR / f"subtitles-{platform}.ass"
        out_path.write_text(tpl.rstrip() + "\n" + "\n".join(lines) + "\n")
        print(f"wrote {out_path.name} ({len(lines)} cues)")


if __name__ == "__main__":
    main()
