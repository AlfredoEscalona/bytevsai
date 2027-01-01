# Tareas y validación — datos-sinteticos-colapso

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`. Una tarea hecha debe tener un resultado real; preparar un comando no equivale a ejecutarlo.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Revisar imágenes aportadas, verificar orden por contenido y hechos `F-01`–`F-04` | — | CA-01, CA-07 | hecha | Las 3 imágenes revisadas a tamaño completo el 2027-01-01 (orden 1 bucle → 2 comparativa → 3 regla/checklist); hechos en [spec.md](spec.md) con URL comprobada viva (200 OK, abstract leído). |
| T-02 | Dirección visual y mejora de la guía autorizada (ritmo mínimo por plano, transiciones selectivas, subtítulos abajo en zona segura) | T-01 | CA-02, CA-07, CA-08 | hecha | Registrado en [direccion-visual.md](direccion-visual.md) el 2027-01-01 (delegación acotada del usuario sobre la guía). |
| T-03 | Preparar copias `1080×1920` de las 3 imágenes y tarjeta inicial | T-02 | CA-05, CA-07, CA-08 | hecha | `img/prepare_images.py` e `img/render_card.py` → `img/e01.png`–`e03.png`, `img/card.png` (v2 y v3 usan las mismas copias limpias). |
| T-04 | Generar voz TTS por tramos y preparar mezcla (v3: ritmo natural `+0%` por la guía original, sin rellenos) | T-01 | CA-03, CA-06 | hecha | `audio/vo-master.wav` v3: `51,05 s` de voz (planos de 11,43 / 13,11 / 26,51 s) → `53,05 s` totales con la tarjeta; `-14,06 LUFS`, TP máster `-1,60 dBTP`; sin música. La v1/v2 con mínimo de 14 s/plano quedó sustituida (ver Bloqueos). |
| T-05 | Generar cues desde `WordBoundary` con offset `+2,0 s` y fin capado a +0,35 s, estilo `SubtitleBox` | T-04 | CA-05, CA-06 | hecha | `subs/source-cues.json` (21 cues) y ASS por plataforma vía `subs/build_subs.py`. |
| T-06 | Componer con tarjeta, transiciones de la guía y audio desplazado; exportar con ambos skills | T-03, T-04, T-05 | CA-02, CA-03, CA-04, CA-07, CA-08 | hecha | `compose_and_export.py` → másteres y `outputs/{reels,tiktok}/datos-sinteticos-colapso-*.mp4` (v3 vigente). Sin barra de progreso del pipeline. |
| T-07 | Validar exports (hechos, técnica, tarjeta/gancho, sincronía de cues, transiciones) y cerrar `MEMORY.md` | T-06 | CA-01 a CA-08 | hecha | Validación local completa el 2027-01-01 (ver evidencia). Pendiente solamente la escucha humana completa y la prueba como borrador en las apps reales, anotadas aparte. `MEMORY.md` actualizado a la v3. |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion e imágenes | cumple | Revisión cruzada guion ↔ planos ↔ `F-01`–`F-04`, 2027-01-01 | Afirmaciones respaldadas por Shumailov et al. (arXiv:2305.17493): defectos irreversibles y desaparición de colas al entrenar recursivamente con datos generados; usos buenos con ancla real/filtro como criterio cualitativo derivado. Sin cifras inventadas. | [spec.md](spec.md) |
| CA-02 | Reels / TikTok | cumple | Fotogramas del inicio del gancho en ambos exports, 2027-01-01 | El plano 01 empieza en `t=2,0 s` (< 3 s) con «DATOS SINTÉTICOS / COLAPSO DE MODELOS» y primer subtítulo legible en caja opaca, sincronizado con el inicio de la voz (`t=2,2 s`). | Export Reels `t≈2,5 s` inspeccionado |
| CA-03 | Reels / TikTok | cumple | `ffprobe` + `audio/timeline.json`, 2027-01-01 | Duración total `53,033 s` (tarjeta `2,0 s` + voz `51,05 s`, rango `45–55 s`); planos de 11,43 / 13,11 / 26,51 s por los tramos de la guía (0:00–0:14 / 0:14–0:34 / 0:34–cierre desplazados +2 s), sin rellenos. | Ambos exports |
| CA-04 | Reels / TikTok | cumple | `ffprobe` y decodificación `ffmpeg -f null -`, 2027-01-01 | MP4 H.264 High `1080×1920` `yuv420p` SAR `1:1` BT.709 (`tv`) `30 fps`, AAC `48 kHz` estéreo; decodificación completa sin errores en ambos; `faststart` del comando del skill. | `outputs/reels/`, `outputs/tiktok/` |
| CA-05 | Reels / TikTok | cumple | Revisión visual de tarjeta + 3 planos, 2027-01-01 | Contenidos y subtítulos `SubtitleBox` legibles en la zona inferior segura de cada plataforma; recogida la limitación de que la caja tapa parcialmente el arte inferior coincidente en los planos 01/03. Previsualización en apps reales: pendiente. | Ambos exports |
| CA-06 | Reels / TikTok | cumple | `loudnorm` JSON en ambos exports + alineación por `WordBoundary` con offset `+2,0 s` y cues capados a +0,35 s, 2027-01-01 | Audio `-14,06 LUFS ±1` y `-1,59 dBTP <= -1` en ambos exports. Sincronización verificada estructuralmente: cada cue empieza en su palabra (+2,0 s) y termina ≤0,35 s tras ella, sin estirarse sobre silencios (corrección de la desincronización reportada en la versión con rellenos); escucha humana completa pendiente antes de publicar. | `audio/timeline.json`, `subs/source-cues.json` |
| CA-07 | Correspondencia con la guía original y transiciones | cumple | Comparación con la guía del usuario y fotogramas por plano, 2027-01-01 | Orden 1→2→3 por contenido; reparto por tramos de la guía (1: atajo en bucle; 2: efecto fotocopia/colapso; 3: usos con ancla + eco + remate); fundido rápido de `0,25 s` solo al entrar en el tramo 2 y cortes secos en el resto (guía tal cual). | [direccion-visual.md](direccion-visual.md), exports |
| CA-08 | Tarjeta inicial y gancho en Reels / TikTok | cumple | Extracción e inspección del fotograma 0 de ambos exports + inicio del gancho, 2027-01-01 | Fotograma 0 = solo logo original + título editorial exacto, sin gancho ni subtítulos ni barra de progreso; tarjeta de `2,0 s` y plano 01 desde `t=2,0 s` (< 3 s) en ambos exports. | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2027-01-01 | Creación `r1` desde el guion y las imágenes del usuario en `tmp/1.jpeg`–`3.jpeg`, con la mejora de guía autorizada (mínimo de 14 s/plano, fundido solo 1→2, subtítulos abajo en zona segura). | La v1/v2 fijó el ritmo con rellenos de silencio por plano. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md`. |
| 2027-01-01 | El usuario reportó el subtítulo desincronizado en la versión con rellenos (los últimos cues de cada plano se estiraban sobre el silencio añadido). | CA-06 fallaba perceptivamente pese a la alineación por palabras al inicio de cada cue. | **Re-producción v3 según la guía original:** ritmo natural `+0%` sin rellenos ni mínimos, segmentación por contenido de los tramos de la guía, cues capados a +0,35 s tras su última palabra, fundido rápido solo al entrar en el tramo 2 y cortes secos en el resto; recompuesto y revalidado. T-04–T-07. |
| 2027-01-01 | Primera medición de voz a `+0%` con la segmentación por contenidos: `57,1 s` a ritmo natural en la v2 (con mínimos); en la v3 por tramos de guía el total es `53,1 s` sin rellenos. | CA-03 cumplido en la v3 sin ajustar el ritmo. | Registrado en `spec.md`/`plan.md`. T-04. |

## Cierre

- Estado real del vídeo: **producido (v3 vigente, según la guía original del usuario)** (tarjeta, montaje por tramos y exports generados y validados el 2027-01-01); **no publicado**. La v1/v2 con mínimos de 14 s/plano quedó sustituida por esta versión sin rellenos.
- Documentos o exports entregados y rutas: `videos/datos-sinteticos-colapso/{spec.md,plan.md,direccion-visual.md,tasks.md}` + producción en `audio/`, `img/`, `subs/`, `clips/`, `evidencias/frame0-*.png` y exports en `outputs/{reels,tiktok}/datos-sinteticos-colapso-*.mp4` (`53,033 s`).
- Criterios incumplidos y comprobaciones pendientes: ninguno de CA-01–CA-08 en la validación local, con la limitación registrada en CA-05 (la caja de subtítulos tapa parcialmente el arte inferior coincidente). Pendientes antes de publicar: escucha humana completa (incluida la confirmación de la sincronía corregida) y prueba como borrador en Instagram Reels y TikTok.
- Previsualización en las plataformas: pendiente.
- Aprendizajes incorporados a `MEMORY.md`: fila del vídeo actualizada a la v3 (guía original sin rellenos; cues capados a +0,35 s).
- Próximo paso: escucha completa y prueba como borrador en las apps reales; no publicar sin esa revisión.
