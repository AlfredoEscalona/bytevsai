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
# Segmentation follows the user's montage guide contents (v3):
# E-01 loop shortcut, E-02 photocopy effect, E-03 good uses + echo + closing.
CUE_SPECS = [
    # E-01 (0..28)
    ("E-01", 0, 7, "Entrenar una IA con textos e\\nimágenes generados"),
    ("E-01", 8, 14, f"por otra IA suena\\na {C_ERR}atajo infinito{C_BASE}."),
    ("E-01", 15, 21, "En la práctica, si cierras\\nel bucle"),
    ("E-01", 22, 28, f"sin datos frescos, el modelo\\n{C_ERR}se empobrece{C_BASE}."),

    # E-02 (0..37)
    ("E-02", 0, 6, f"Es el {C_ERR}efecto fotocopia{C_BASE}\\nde una fotocopia:"),
    ("E-02", 7, 12, "primero se pierden los\\nmatices raros,"),
    ("E-02", 13, 17, "luego se homogeneiza\\nel estilo"),
    ("E-02", 18, 23, "y al final el modelo\\nolvida"),
    ("E-02", 24, 29, f"la {C_IA}cola larga{C_BASE} de\\nla realidad."),
    ("E-02", 30, 37, f"A eso se le llama\\n{C_ERR}colapso de modelos{C_BASE}."),

    # E-03 (0..60)
    ("E-03", 0, 6, "¿Significa que los datos sintéticos\\nno sirven?"),
    ("E-03", 7, 13, f"No. Sirven para {C_OK}formatear{C_BASE},\\nsimular casos difíciles"),
    ("E-03", 14, 21, "o ampliar ejemplos, siempre\\nque haya datos reales"),
    ("E-03", 22, 26, f"como {C_OK}ancla{C_BASE} y un {C_OK}filtro{C_BASE}"),
    ("E-03", 27, 30, "humano o de verificación."),
    ("E-03", 31, 36, f"Si el dataset es todo {C_ERR}eco{C_BASE},"),
    ("E-03", 37, 42, f"la respuesta acaba\\nsiendo un {C_ERR}eco{C_BASE}."),
    ("E-03", 43, 50, f"{C_OK}Ancla real{C_BASE}, filtro estricto\\ny cero bucles ciegos."),
    ("E-03", 51, 55, f"En {C_TECH}Byte{C_BASE}Vs{C_IA}AI{C_BASE}"),
    ("E-03", 56, 60, "la desmontamos\\Npaso a paso."),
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
        # Cap the extension at +0.35s past the spoken word so cues never
        # linger over silences (the desync reported on the previous version).
        if idx + 1 < len(CUE_SPECS):
            nsid, nwi, _, _ = CUE_SPECS[idx + 1]
            next_start = scene_map[nsid]["words"][nwi]["start"]
            end_a = min(end_a + 0.35, next_start - 0.02)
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
