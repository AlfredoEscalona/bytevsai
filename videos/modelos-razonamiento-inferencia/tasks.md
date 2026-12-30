# Tareas y validación — modelos-razonamiento-inferencia

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Verificar hechos y fuentes primarias (`F-01` a `F-06`) | — | CA-01 | hecha | Tabla verificada el 2026-12-30 en [spec.md](spec.md) (URLs primarias comprobadas vivas por HTTP directo, 200 OK; la búsqueda web del entorno no tenía créditos). |
| T-02 | Adaptar el guion del usuario a escenas, visuales y plan de producción (`r1`) | T-01 | CA-01, CA-02, CA-03 | hecha | 5 escenas `E-01`–`E-05` con visuales, voz y criterios en [plan.md](plan.md); guion de `131` palabras. |
| T-03 | Generar voz en off TTS y mezcla (`-14 LUFS ±1`, `<= -1 dBTP` en el export) | T-02 | CA-03, CA-06 | hecha | `audio/vo-master.wav`: `48,37 s`, `-14,04 LUFS`, pico verdadero máster `-1,60 dBTP` (objetivo TP `-1,6`); sin música. Escenas: E-01 `0,10–8,07`, E-02 `8,07–19,50`, E-03 `19,50–30,69`, E-04 `30,69–41,35`, E-05 `41,35–48,37`. |
| T-04 | Crear gráficos de escena `E-01`–`E-05` en Terminal Nítido (`1080×1920`, zona segura común) | T-02 | CA-01, CA-02, CA-05 | hecha | `img/e01.png`–`e05.png` renderizados con Chrome headless (`img/render_scenes.py`); comparación de coste/latencia solo cualitativa, sin cifras inventadas (CA-01). |
| T-05 | Generar cues desde `WordBoundary` + `subtitles-reels.ass` y `subtitles-tiktok.ass` | T-03 | CA-01, CA-05, CA-06 | hecha | `subs/source-cues.json` (24 cues) y ASS por plataforma vía `subs/build_subs.py`, alineados a los timestamps reales de `audio/timeline.json`. |
| T-06 | Componer montaje base y renderizar másteres por plataforma con `ffmpeg-full` | T-03, T-04, T-05 | CA-02, CA-03, CA-05 | hecha | `compose_and_export.py` → `master-reels.mp4`, `master-tiktok.mp4` y `base_video.mp4` (clips en `clips/`). |
| T-07 | Exportar con `export-reels` y `export-tiktok` hacia `outputs/` | T-06 | CA-04 | hecha | `outputs/reels/modelos-razonamiento-inferencia-reels.mp4` y `outputs/tiktok/modelos-razonamiento-inferencia-tiktok.mp4`. |
| T-08 | Validación completa (hechos, `ffprobe`, decodificación, `loudnorm`, revisión visual) y prueba en apps reales | T-07 | CA-01 a CA-06 | pendiente | Validación local hecha el 2026-12-30 (ver tabla de evidencia). Pendiente solamente la parte en apps reales (borrador en Instagram/TikTok, márgenes/portada) y la escucha humana completa antes de publicar. |
| T-09 | Actualizar `MEMORY.md` con estado, rutas y aprendizajes | T-08 | CA-05 | hecha | Fila añadida en «Vídeos producidos» y nota de entorno (`.venv` con `edge-tts`) en `MEMORY.md` el 2026-12-30. |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion y gráficos | cumple | Revisión cruzada guion ↔ gráficos ↔ `F-01`–`F-06`, 2026-12-30 | Afirmaciones cualitativas respaldadas por OpenAI (o1), Snell et al. (arXiv:2408.03314), DeepSeek-R1 (arXiv:2501.12948), Wei et al. (arXiv:2201.11903) y Anthropic (*routing*). Sin cifras de precio/latencia inventadas; barras etiquetadas como ilustrativas. | [spec.md](spec.md), [plan.md](plan.md), `img/e03.png` |
| CA-02 | Reels / TikTok | cumple | Revisión de fotogramas `0,0–3,0 s`, 2026-12-30 | Desde el fotograma 0, contraste `TRAINING` vs. `INFERENCE` con titular «El cómputo ya no se gasta solo entrenando» y subtítulo legible en la zona segura común. Sin intro. | Ambos exports, `t=0,5 s` |
| CA-03 | Reels / TikTok | cumple | `ffprobe` + `audio/timeline.json`, 2026-12-30 | Duración `48,374 s` (rango `45–55 s`); arco completo clásico → razonamiento → precisión/factura → enrutado → remate. | Ambos exports |
| CA-04 | Reels / TikTok | cumple | `ffprobe` y decodificación `ffmpeg -f null -`, 2026-12-30 | MP4 H.264 High `1080×1920` `yuv420p` SAR `1:1` BT.709 (`color_space/transfer/primaries=bt709`, `range=tv`) `30 fps`, AAC `48 kHz` estéreo; decodificación completa sin errores en ambos; `faststart` aplicado por el comando del skill. | `outputs/reels/`, `outputs/tiktok/` |
| CA-05 | Reels / TikTok | cumple | Revisión visual de las 5 escenas (`0,5–45 s`), 2026-12-30 | Titulares, tarjetas, barras, esquema de router, subtítulos y firma dentro de las cajas seguras de cada plataforma; márgenes ASS diferenciados Reels/TikTok; Terminal Nítido. Previsualización en apps reales: pendiente (T-08, anotación aparte). | Ambos exports |
| CA-06 | Reels / TikTok | cumple | `loudnorm` JSON en ambos exports + alineación por `WordBoundary`/`timeline.json`, 2026-12-30 | Audio `-14,04 LUFS ±1` y `-1,55 dBTP <= -1` en ambos exports. Sincronización verificada estructuralmente (24 cues con timestamps por palabra); escucha humana completa pendiente antes de publicar. | `audio/timeline.json`, `subs/source-cues.json` |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2026-12-30 | Creación `r1` desde el guion del usuario; búsqueda web sin créditos (402), fuentes verificadas por HTTP directo (200 OK). | Sin bloqueo; evidencia registrada en `spec.md`. | `spec.md`, `plan.md`, `tasks.md` (T-01, T-02). |
| 2026-12-30 | `edge_tts` no estaba instalado en el Python del sistema (entorno externamente gestionado). | Bloqueaba T-03. | Creado `.venv/` del repo (ignorado por Git) con `edge-tts`; voz y mezcla generadas sin cambios de guion. T-03. |
| 2026-12-30 | Decisión de método: no usar clips de vídeo generativo para estas escenas (texto/diagramas), sino el pipeline consolidado HTML→PNG + FFmpeg. | Ninguno sobre el guion; garantiza legibilidad del texto y de las barras. | Registrado en `spec.md` (fuera de alcance/supuestos) y `plan.md`. T-04, T-06. |

## Cierre

- Estado real del vídeo: **producido** (másteres y exports generados y validados el 2026-12-30); **no publicado**. Pendiente solo la parte de T-08 en apps reales y la escucha humana completa previa a publicar.
- Documentos entregados: `videos/modelos-razonamiento-inferencia/{spec.md,plan.md,tasks.md}` + producción en `audio/`, `img/`, `subs/`, `clips/` y `compose_and_export.py`.
- Exports: `outputs/reels/modelos-razonamiento-inferencia-reels.mp4` y `outputs/tiktok/modelos-razonamiento-inferencia-tiktok.mp4` (`48,374 s`).
- Criterios: CA-01 a CA-06 cumplen la evidencia registrada; la parte de CA-05 en apps reales queda anotada en T-08.
- Aprendizajes incorporados a `MEMORY.md`: fila del vídeo y nota de entorno (`.venv` + `edge-tts`).
- Próximo paso: escucha completa y prueba como borrador en Instagram Reels y TikTok (resto de T-08); no publicar sin esa revisión.
