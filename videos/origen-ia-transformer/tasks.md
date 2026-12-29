# Tareas y validación — origen-ia-transformer

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Verificar fechas, cifras y fuentes primarias (`F-01` a `F-09`) | — | CA-01 | hecha | Tabla de hechos verificada el 2026-12-29 (incluido `tensorflow/tensor2tensor` Apache 2.0) en [spec.md](spec.md). |
| T-02 | Redactar guion por escenas, visuales, subtítulos y plan de producción (`r2`) | T-01 | CA-01, CA-02, CA-03 | hecha | Guion aprobado de `253` palabras (`~94,9 s @ 160 ppm` / `~101,2 s @ 150 ppm`) en [plan.md](plan.md). |
| T-03 | Aprobar guion final y decidir voz (humana/TTS) y herramienta de gráficos | T-02 | CA-01, CA-03 | hecha | Guion `r2` aprobado el 2026-12-29; producción retomada con autorización del usuario ese mismo día. Voz: TTS `edge-tts` `es-ES-AlvaroNeural` (`+12%`). Gráficos: HTML/CSS → PNG con `img/render_scenes.py`. |
| T-04 | Capturar encabezado de `arXiv:1706.03762`, referencia `tensor2tensor` y producir diagramas/clips (`E-01`–`E-09`) | T-03 | CA-02, CA-05 | hecha | Escenas renderizadas a `1080×1920` en `img/e01.png`–`img/e09.png` (fuentes `img/e01.html`–`e09.html`); la cabecera del paper es una reconstrucción propia con atribución visible, no una captura. |
| T-05 | Grabar/generar voz en off y preparar mezcla (`-14 LUFS ±1 LU`, `<= -1 dBTP`) | T-03 | CA-03, CA-06 | hecha | `audio/vo-master.wav`: `96,17 s`, `-14,03 LUFS`, pico verdadero `-1,60 dBTP` (objetivo TP `-1,6` para absorber la subida del AAC; ver Bloqueos). Sin música de fondo. |
| T-06 | Extraer timestamps y generar fuente común + `subtitles-reels.ass` y `subtitles-tiktok.ass` | T-05 | CA-01, CA-05, CA-06 | hecha | Cues desde los `WordBoundary` de TTS + offsets reales de `audio/timeline.json`: `subs/source-cues.json` (44 cues, `0,197–95,302 s`) y `subs/subtitles-reels.ass` / `subs/subtitles-tiktok.ass` vía `subs/build_subs.py`. |
| T-07 | Componer montaje base y renderizar `master-reels.mp4` y `master-tiktok.mp4` con `ffmpeg-full` | T-04, T-06 | CA-02, CA-03, CA-05 | hecha | `compose_and_export.py`: clips por escena + barra de progreso + ASS por plataforma → `master-reels.mp4` y `master-tiktok.mp4` (más `base_video.mp4`). |
| T-08 | Exportar con `export-reels` y `export-tiktok` hacia `outputs/` | T-07 | CA-04 | hecha | `outputs/reels/origen-ia-transformer-reels.mp4` y `outputs/tiktok/origen-ia-transformer-tiktok.mp4` (comando de los skills: H.264 High, BT.709 `tv`, `30 fps`, AAC `192 kbps`/`48 kHz`/estéreo, `+faststart`). |
| T-09 | Validar exports (`ffprobe`, decodificación, `loudnorm`, revisión visual de escenas y márgenes) | T-08 | CA-01 a CA-06 | hecha | 2026-12-29: `ffprobe` (1080×1920, `yuv420p`, SAR 1:1, BT.709 tv, 30 fps, AAC 48 kHz/2 ch, `96,167 s`), decodificación completa OK en ambos, `loudnorm` `-14,03 LUFS` / `-1,57 dBTP` en ambos y revisión visual de fotogramas `0,5–90 s` de las 9 escenas. Detalle en la tabla de evidencia. |
| T-10 | Probar borrador/vista previa en las apps reales de Reels y TikTok y cerrar `MEMORY.md` | T-09 | CA-05 | pendiente | `MEMORY.md` actualizado al producir. Pendiente: previsualizar/subir como borrador en Instagram y TikTok y comprobar márgenes, portada y recorte en cuadrícula/feed reales. No publicado. |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion (`plan.md`, `r2`) | cumple | Revisión cruzada 2026-12-29 | Cifras, fechas, código abierto (`F-09`) y `single-model` (`41.8 BLEU`) coinciden con `F-01`–`F-09`. | [spec.md](spec.md), [plan.md](plan.md) |
| CA-01 | Vídeo final (`.ass` / gráficos) | cumple | Revisión visual de fotogramas de `E-01`–`E-09` en el export de Reels, 2026-12-29 | `41.8 BLEU` etiquetado `single-model`, `28.4 BLEU`, `8× P100 · 3,5 días`, `O(n²·d)`, GPT `117M/1,5B/175B`, BERT oct 2018, InstructGPT mar 2022 y ChatGPT 30 nov 2022 coinciden con `F-01`–`F-09`. | `outputs/reels/origen-ia-transformer-reels.mp4`, `img/e01.png`–`e09.png` |
| CA-02 | Reels / TikTok | cumple | Revisión de fotogramas `0,0–3,0 s`, 2026-12-29 | Desde el fotograma 0: etiqueta `2017 → IA ACTUAL`, titular del paper y subtítulo `Hook` legibles en la zona segura común; sin intro. | Ambos exports, `t=0,5 s` |
| CA-03 | Reels / TikTok | cumple | `ffprobe` + `audio/timeline.json`, 2026-12-29 | Duración `96,167 s` (rango `90–105 s`); arco completo paper → RNN → Transformer → `O(n²)` → escala → RLHF/ChatGPT en las 9 escenas. | Ambos exports |
| CA-04 | Reels / TikTok | cumple | `ffprobe` y decodificación `ffmpeg -f null -`, 2026-12-29 | MP4 H.264 High `1080×1920` `yuv420p` SAR `1:1` BT.709 (`tv`) `30 fps`, AAC `48 kHz` estéreo, `faststart` aplicado por el comando del skill; decodificación completa sin errores en ambos. | `outputs/reels/`, `outputs/tiktok/` |
| CA-05 | Reels / TikTok | cumple | Revisión visual de las 9 escenas, 2026-12-29 | Titulares, subtítulos, etiquetas y métricas dentro de las cajas seguras de cada plataforma; subtítulos con márgenes diferenciados Reels/TikTok; identidad Terminal Nítido. Previsualización en apps reales: pendiente (T-10, anotación aparte). | Ambos exports |
| CA-06 | Reels / TikTok | cumple | `loudnorm` JSON en ambos exports + alineación por `WordBoundary`/`timeline.json`, 2026-12-29 | Audio `-14,03 LUFS ±1` y `-1,57 dBTP <= -1` en ambos exports. Sincronización voz/subtítulos verificada estructuralmente (timestamps por palabra de TTS + offsets de mezcla, 44 cues); la escucha humana completa queda como comprobación manual previa a publicar. | `audio/timeline.json`, `subs/source-cues.json` |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2026-12-29 | Revisión `r2`: guion ampliado y aprobado (`253` palabras, `~95–101 s`). | Ajuste de duración objetivo (`90–105 s`), añadido `F-09` (`tensorflow/tensor2tensor`). | Actualizados `spec.md`, `plan.md`, `tasks.md` y `MEMORY.md`. |
| 2026-12-29 | Primera validación: el export AAC medía `input_tp=-0,97 dBTP` (límite `<= -1`), aunque el WAV cumplía `TP=-1,0`. | CA-06 no cumplía en el export final. | Objetivo TP de `assemble_audio.py` a `-1,6 dBTP` (margen para el AAC); regenerados `vo-master.wav` (`-14,03 LUFS`/`-1,60 dBTP`) y ambos exports (`-1,57 dBTP`) y repetidas `loudnorm`/`ffprobe`. T-05, T-09. |
| 2026-12-29 | La máscara sólida de la barra de progreso dejaba una costura oscura de `x=0–60` sobre el degradado. | Artefacto fuera del margen izquierdo seguro. | Sustituida en `compose_and_export.py` por una franja recortada del propio fotograma (`crop=60:6:0:236`); recomposición y nueva revisión visual. T-07, T-09. |

## Cierre

- Estado real del vídeo: **producido** (másteres y exports generados y validados el 2026-12-29); **no publicado**. Pendiente solo T-10 (prueba en las apps reales) y la escucha humana completa previa a publicar.
- Documentos entregados: `videos/origen-ia-transformer/{spec.md,plan.md,tasks.md}` + producción en `audio/`, `img/`, `subs/`, `clips/` y `compose_and_export.py`.
- Exports: `outputs/reels/origen-ia-transformer-reels.mp4` y `outputs/tiktok/origen-ia-transformer-tiktok.mp4` (`96,167 s`).
- Criterios: CA-01 a CA-06 cumplen la evidencia registrada; la parte de CA-05 en apps reales queda anotada en T-10.
- Aprendizajes incorporados a `MEMORY.md`: fila de vídeos producidos y entradas de errores/soluciones (margen TP para AAC, máscara de barra de progreso con franja del fotograma).
- Próximo paso: escucha completa y prueba como borrador en Instagram Reels y TikTok (T-10); no publicar sin esa revisión.
