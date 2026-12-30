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
    # E-01 (0..20)
    ("E-01", 0, 9, "Durante años, la carrera de la\\NIA fue entrenar modelos"),
    ("E-01", 10, 11, f"{C_TECH}más grandes{C_BASE}."),
    ("E-01", 12, 16, "Ahora el cambio está en"),
    ("E-01", 17, 20, f"{C_IA}gastar cómputo{C_BASE} cuando responden."),

    # E-02 (0..28)
    ("E-02", 0, 7, "Un modelo clásico escupe la\\Nrespuesta de golpe,"),
    ("E-02", 8, 10, "como un reflejo."),
    ("E-02", 11, 17, f"Un modelo de {C_IA}razonamiento{C_BASE}\\Ndedica {C_IA}tokens internos{C_BASE}"),
    ("E-02", 18, 22, "a comprobar pasos,\\Ndescartar rutas"),
    ("E-02", 23, 28, f"y {C_OK}corregir errores{C_BASE}\\Nantes de hablarte."),

    # E-03 (0..29)
    ("E-03", 0, 6, "En problemas de lógica,\\Ncódigo o matemáticas,"),
    ("E-03", 7, 13, f"ese pensar más sube mucho\\Nla {C_OK}precisión{C_BASE}."),
    ("E-03", 14, 18, f"El problema es\\Nla {C_ERR}factura{C_BASE}:"),
    ("E-03", 19, 24, f"más tokens generados significan\\nmás {C_ERR}latencia{C_BASE}"),
    ("E-03", 25, 29, f"y más {C_ERR}coste{C_BASE} por consulta."),

    # E-04 (0..34)
    ("E-04", 0, 8, "Por eso la ingeniería real\\Nya no es solo"),
    ("E-04", 9, 13, "pedir el modelo más pesado."),
    ("E-04", 14, 18, f"Es {C_IA}enrutar{C_BASE}: mandar\\Nlo simple"),
    ("E-04", 19, 22, f"a un modelo {C_OK}barato{C_BASE}"),
    ("E-04", 23, 27, f"y reservar el {C_IA}razonamiento profundo{C_BASE}"),
    ("E-04", 28, 34, "para lo que de verdad\\Nlo exige."),

    # E-05 (0..18)
    ("E-05", 0, 4, f"Pensar más no es {C_ERR}gratis{C_BASE}:"),
    ("E-05", 5, 8, f"es {C_IA}cómputo en inferencia{C_BASE}."),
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
