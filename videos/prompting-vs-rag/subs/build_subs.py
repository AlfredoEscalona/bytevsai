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
    # E-01 (0..29)
    ("E-01", 0, 7, "Si tu IA inventa datos\\Nde tu empresa,"),
    ("E-01", 8, 14, f"el primer impulso es reescribir\\nel {C_IA}prompt{C_BASE}."),
    ("E-01", 15, 20, "Pero a veces el problema no"),
    ("E-01", 21, 25, "es cómo pides las cosas,"),
    ("E-01", 26, 29, "sino qué tiene delante."),

    # E-02 (0..34)
    ("E-02", 0, 7, f"El {C_IA}prompting{C_BASE} es la instrucción\\Ny el estilo:"),
    ("E-02", 8, 15, f"funciona genial para {C_TECH}formato, tono{C_BASE}\\ny reglas fijas."),
    ("E-02", 16, 22, f"El {C_IA}RAG{C_BASE}, recuperación aumentada,\\nes buscar primero"),
    ("E-02", 23, 30, "en tus documentos y pegar\\nsolo los fragmentos"),
    ("E-02", 31, 34, f"relevantes en el {C_TECH}contexto{C_BASE}."),

    # E-03 (0..24)
    ("E-03", 0, 3, "¿Cuándo conviene cada uno?"),
    ("E-03", 4, 10, "Si el conocimiento cabe en unas\\nlíneas"),
    ("E-03", 11, 14, f"y cambia poco, {C_IA}prompt{C_BASE}."),
    ("E-03", 15, 19, "Si tienes manuales, precios vivos"),
    ("E-03", 20, 24, f"o cientos de PDFs, {C_IA}RAG{C_BASE}."),

    # E-04 (0..40)
    ("E-04", 0, 5, f"El error caro es forzar\\n{C_ERR}fine-tuning{C_BASE}"),
    ("E-04", 6, 12, "para meter datos que cambian\\ncada semana,"),
    ("E-04", 13, 21, f"o montar un {C_IA}RAG{C_BASE} gigante\\npara responder tres preguntas."),
    ("E-04", 22, 26, f"{C_OK}Primero pide bien{C_BASE}; luego {C_IA}recupera{C_BASE};"),
    ("E-04", 27, 30, f"solo al final {C_ERR}entrena{C_BASE}."),
    ("E-04", 31, 35, f"En {C_TECH}Byte{C_BASE}Vs{C_IA}AI{C_BASE}"),
    ("E-04", 36, 40, "la desmontamos\\Npaso a paso."),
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
    # SubtitleBox (opaque box) approved by the user: frames 01/04 reach the subtitle band.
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
