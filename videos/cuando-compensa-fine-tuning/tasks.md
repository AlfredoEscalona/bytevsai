# Tareas y validación — cuando-compensa-fine-tuning

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`. Una tarea hecha debe tener un resultado real; preparar un comando no equivale a ejecutarlo.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Revisar imágenes aportadas, verificar orden por contenido y hechos `F-01`–`F-05` | — | CA-01, CA-07 | hecha | Las 4 imágenes revisadas a tamaño completo el 2027-01-01 (orden 1→4 por contenido); hechos en [spec.md](spec.md) con URLs comprobadas vivas (200 OK). |
| T-02 | Decisiones aprobadas por el usuario: reparto voz↔imagen, ritmo mínimo por plano, título exacto, movimientos de su guía y `SubtitleBox` | T-01 | CA-02, CA-07, CA-08 | hecha | Registrado en [spec.md](spec.md) y [direccion-visual.md](direccion-visual.md) con las respuestas del usuario del 2027-01-01 a las preguntas previas a producir. |
| T-03 | Preparar copias `1080×1920` de las 4 imágenes y tarjeta inicial | T-02 | CA-05, CA-07, CA-08 | hecha | `img/prepare_images.py` (copia/escala desde `tmp/1.jpeg`–`4.jpeg`, originales intactos) e `img/render_card.py` → `img/e01.png`–`e04.png`, `img/card.png`. |
| T-04 | Generar voz TTS por tramos con mínimo ~8 s/plano, medir duración total y preparar mezcla | T-01 | CA-03, CA-06 | hecha | `audio/vo-master.wav`: `46,17 s` de voz a ritmo `+10%` con `MIN_SCENE_DUR=8.0` (planos efectivos: 10,73 / 12,87 / 14,02 / 8,45 s) → `48,17 s` totales con la tarjeta; `-14,04 LUFS`, TP máster `-1,60 dBTP`; sin música. |
| T-05 | Generar cues desde `WordBoundary` con offset `+2,0 s`, estilo `SubtitleBox` | T-04 | CA-05, CA-06 | hecha | `subs/source-cues.json` (19 cues) y ASS por plataforma vía `subs/build_subs.py`. |
| T-06 | Componer con tarjeta, movimientos por tramo, pausas de plano y audio desplazado; exportar con ambos skills | T-03, T-04, T-05 | CA-02, CA-03, CA-04, CA-07, CA-08 | hecha | `compose_and_export.py` → másteres y `outputs/{reels,tiktok}/cuando-compensa-fine-tuning-*.mp4`. Sin barra de progreso del pipeline (los frames ocupan la zona superior). |
| T-07 | Validar exports (hechos, técnica, tarjeta/gancho, mínimos por plano, movimientos) y cerrar `MEMORY.md` | T-06 | CA-01 a CA-08 | hecha | Validación local completa el 2027-01-01 (ver evidencia). Pendiente solamente la escucha humana completa y la prueba como borrador en las apps reales, anotadas aparte. `MEMORY.md` actualizado. |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion e imágenes | cumple | Revisión cruzada guion ↔ planos ↔ `F-01`–`F-05`, 2027-01-01 | Afirmaciones cualitativas respaldadas por las guías de OpenAI (prompting/fine-tuning) y Lewis et al. (RAG); sin cifras de coste inventadas (los medidores de la imagen 3 son ilustrativos del propio frame aportado). | [spec.md](spec.md) |
| CA-02 | Reels / TikTok | cumple | Fotogramas del inicio del gancho en ambos exports, 2027-01-01 | El plano 01 empieza en `t=2,0 s` (< 3 s) con «Fine-tuning no es para memorizar» y primer subtítulo legible en caja opaca. | Export Reels `t≈2,5 s` inspeccionado |
| CA-03 | Reels / TikTok | cumple | `ffprobe` + `audio/timeline.json`, 2027-01-01 | Duración total `48,167 s` (tarjeta `2,0 s` + voz `46,17 s`, rango `45–55 s`); cada plano ≥ 8,45 s (`timeline.json`: 10,73 / 12,87 / 14,02 / 8,45 s por tramo, pausas incluidas). | Ambos exports |
| CA-04 | Reels / TikTok | cumple | `ffprobe` y decodificación `ffmpeg -f null -`, 2027-01-01 | MP4 H.264 High `1080×1920` `yuv420p` SAR `1:1` BT.709 (`tv`) `30 fps`, AAC `48 kHz` estéreo; decodificación completa sin errores en ambos; `faststart` del comando del skill. | `outputs/reels/`, `outputs/tiktok/` |
| CA-05 | Reels / TikTok | cumple | Revisión visual de tarjeta + 4 planos, 2027-01-01 | Contenidos y subtítulos `SubtitleBox` legibles dentro de las cajas seguras de cada plataforma; recogida la limitación de que la caja tapa parcialmente el arte inferior en los planos 02/03. Previsualización en apps reales: pendiente. | Ambos exports |
| CA-06 | Reels / TikTok | cumple | `loudnorm` JSON en ambos exports + alineación por `WordBoundary` con offset `+2,0 s` y pausas de mínimo, 2027-01-01 | Audio `-14,04 LUFS ±1` y `-1,53 dBTP <= -1` en ambos exports. Sincronización verificada estructuralmente (19 cues + offset + rellenos de `MIN_SCENE_DUR` en la mezcla); escucha humana completa pendiente antes de publicar. | `audio/timeline.json`, `subs/source-cues.json` |
| CA-07 | Correspondencia con lo aprobado y movimientos | cumple | Comparación con la guía del usuario y fotogramas inicial/final por plano, 2027-01-01 | Orden 1→2→3→4 y reparto aprobados (3 = compensa + no reentrenes; 4 = remate); movimientos aplicados: zoom centrado `1.00→1.06` (E-01), corte seco + paneo izquierda→derecha (E-02, con recorte parcial de bordes inherente al paneo), zoom con deriva al bloque de reentrenamiento (E-03) y cierre estático (E-04). | [direccion-visual.md](direccion-visual.md), exports |
| CA-08 | Tarjeta inicial y gancho en Reels / TikTok | cumple | Extracción e inspección del fotograma 0 de ambos exports + inicio del gancho, 2027-01-01 | Fotograma 0 = solo logo original + título editorial exacto completo, sin gancho ni subtítulos ni barra de progreso; tarjeta de `2,0 s` y plano 01 desde `t=2,0 s` (< 3 s) en ambos exports. | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2027-01-01 | Creación `r1` con las decisiones consultadas al usuario antes de producir (reparto, ritmo mínimo por plano, título exacto, movimientos de su guía, `SubtitleBox`). | El ritmo lo fija el mínimo de 8 s/plano en la mezcla (`MIN_SCENE_DUR=8.0`), no solo la locución. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md`. |
| 2027-01-01 | La barra de progreso del pipeline (`y=236`) cruzaba textos superiores de los frames aportados (logo/títulos desde ~y120). | CA-05/CA-07 habrían fallado visualmente. | Barra retirada solo para este vídeo en `compose_and_export.py` (mismo criterio que en Prompting vs. RAG); recomposición y revalidación. T-06, T-07. |

## Cierre

- Estado real del vídeo: **producido** (tarjeta, montaje por tramos con mínimos de plano y exports generados y validados el 2027-01-01); **no publicado**.
- Documentos o exports entregados y rutas: `videos/cuando-compensa-fine-tuning/{spec.md,plan.md,direccion-visual.md,tasks.md}` + producción en `audio/`, `img/`, `subs/`, `clips/`, `evidencias/frame0-*.png` y exports en `outputs/{reels,tiktok}/cuando-compensa-fine-tuning-*.mp4` (`48,167 s`).
- Criterios incumplidos y comprobaciones pendientes: ninguno de CA-01–CA-08 en la validación local, con las limitaciones registradas en CA-05/CA-07 (caja de subtítulos sobre frames que llegan abajo; paneo de E-02 que recorta bordes). Pendientes antes de publicar: escucha humana completa y prueba como borrador en Instagram Reels y TikTok.
- Previsualización en las plataformas: pendiente.
- Aprendizajes incorporados a `MEMORY.md`: fila del vídeo (mínimo por plano en la mezcla con `MIN_SCENE_DUR`; movimientos por tramo de la guía del usuario).
- Próximo paso: escucha completa y prueba como borrador en las apps reales; no publicar sin esa revisión.
