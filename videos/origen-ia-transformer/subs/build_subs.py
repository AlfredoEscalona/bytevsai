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
    # E-01 (0..12)
    ("E-01", 0, 5, f"La {C_IA}IA actual{C_BASE} nació en {C_IA}2017{C_BASE}…"),
    ("E-01", 6, 12, "gracias a un paper para traducir frases."),

    # E-02 (0..33)
    ("E-02", 0, 8, "Era un artículo científico\\Nde 8 investigadores de Google"),
    ("E-02", 9, 14, f"llamado {C_IA}'Attention Is All You Need'{C_BASE}."),
    ("E-02", 15, 21, "Querían traducir idiomas mejor y más rápido,"),
    ("E-02", 22, 28, f"y publicaron el estudio y su {C_OK}código{C_BASE}"),
    ("E-02", 29, 33, "para que cualquiera pudiera usarlo."),

    # E-03 (0..41)
    ("E-03", 0, 5, f"Antes se usaban {C_TECH}RNN{C_BASE}:"),
    ("E-03", 6, 8, f"{C_TECH}redes neuronales recurrentes{C_BASE}."),
    ("E-03", 9, 14, "Leían una frase palabra por palabra,"),
    ("E-03", 15, 21, "pasando un pequeño resumen\\Na la siguiente."),
    ("E-03", 22, 25, "Como un teléfono escacharrado:"),
    ("E-03", 26, 32, f"en frases largas se {C_ERR}perdía el principio{C_BASE},"),
    ("E-03", 33, 41, f"y no dejaban trabajar a la {C_TECH}GPU en paralelo{C_BASE}."),

    # E-04 (0..41)
    ("E-04", 0, 7, f"El {C_IA}Transformer{C_BASE} es un tipo de red neuronal"),
    ("E-04", 8, 15, "diseñado para leer la frase\\Nentera de golpe,"),
    ("E-04", 16, 20, "en vez de hacer fila."),
    ("E-04", 21, 22, f"Usa {C_IA}self-attention{C_BASE}:"),
    ("E-04", 23, 31, "calcula qué palabras importan\\Npara entender a cada otra."),
    ("E-04", 32, 38, f"Así distingue si {C_IA}'banco'{C_BASE} es de dinero…"),
    ("E-04", 39, 41, f"o del {C_TECH}parque{C_BASE}."),

    # E-05 (0..18)
    ("E-05", 0, 2, f"Al poder {C_OK}paralelizar{C_BASE},"),
    ("E-05", 3, 8, f"entrenaron con {C_IA}8 GPUs P100{C_BASE}"),
    ("E-05", 9, 13, "en tres días y medio"),
    ("E-05", 14, 18, f"y batieron el {C_OK}récord inglés-francés{C_BASE}."),

    # E-06 (0..23)
    ("E-06", 0, 3, "Pero no es magia:"),
    ("E-06", 4, 11, f"comparar cada palabra con todas\\Nescala al {C_ERR}cuadrado{C_BASE},"),
    ("E-06", 12, 15, f"{C_ERR}O(n²){C_BASE}."),
    ("E-06", 16, 23, f"Duplicar el texto multiplica\\Nel coste {C_ERR}por cuatro{C_BASE}."),

    # E-07 (0..32)
    ("E-07", 0, 4, f"Al ser de {C_OK}código abierto{C_BASE},"),
    ("E-07", 5, 8, "la industria lo adaptó:"),
    ("E-07", 9, 12, f"{C_TECH}BERT{C_BASE} para entender texto"),
    ("E-07", 13, 18, f"y {C_IA}GPT{C_BASE} para generarlo."),
    ("E-07", 19, 21, "En dos años,"),
    ("E-07", 22, 29, f"{C_IA}GPT{C_BASE} pasó de {C_TECH}117M de parámetros{C_BASE}"),
    ("E-07", 30, 32, f"a {C_OK}175.000 millones{C_BASE}."),

    # E-08 (0..18)
    ("E-08", 0, 4, "Faltaba hacerlo útil para conversar:"),
    ("E-08", 5, 11, f"{C_IA}InstructGPT{C_BASE} añadió feedback humano\\Npara seguir órdenes,"),
    ("E-08", 12, 18, f"y el 30 de noviembre de 2022\\Nsalió {C_OK}ChatGPT{C_BASE}."),

    # E-09 (0..32)
    ("E-09", 0, 3, "Misma arquitectura de 2017,"),
    ("E-09", 4, 8, f"mucha más {C_IA}escala y alineación{C_BASE}."),
    ("E-09", 9, 17, "La próxima vez que uses\\Nun chat de IA,"),
    ("E-09", 18, 22, "ya sabes qué hay debajo."),
    ("E-09", 23, 32, f"En {C_TECH}Byte{C_BASE}Vs{C_IA}AI{C_BASE} la desmontamos\\Npaso a paso."),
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
        # Use Default style (BorderStyle=1, crisp dark outline) to stay clean and legible;
        # slightly reduce MarginV upward by ~60 px? Keep strictly inside brand.md safe zone.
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
