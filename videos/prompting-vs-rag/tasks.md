# Tareas y validación — prompting-vs-rag

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`. Una tarea hecha debe tener un resultado real; preparar un comando no equivale a ejecutarlo.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Revisar paquete aportado, verificar orden por títulos y hechos `F-01`–`F-05` | — | CA-01, CA-07 | hecha | Guía e imágenes revisadas el 2026-12-31; orden verificado por títulos en `tmp/prompting_vs_rag/` (el `.zip` traía contenidos rotados y se descartó por instrucción del usuario). Hechos en [spec.md](spec.md), URLs comprobadas vivas (200 OK). |
| T-02 | Dirección visual y decisiones de montaje aprobadas por el usuario (movimientos de la guía, `SubtitleBox`) | T-01 | CA-02, CA-07, CA-08 | hecha | Registrado en [direccion-visual.md](direccion-visual.md) con las respuestas del usuario del 2026-12-31 (incluida la verificación posterior del directorio frente al zip). |
| T-03 | Preparar copias `1080×1920` de las 4 imágenes y tarjeta inicial | T-02 | CA-05, CA-07, CA-08 | hecha | `img/prepare_images.py` (copia/escala desde `tmp/prompting_vs_rag/`, originales intactos) e `img/render_card.py` → `img/e01.png`–`e04.png`, `img/card.png`. |
| T-04 | Generar voz TTS por tramos, medir duración (tarjeta + cola incluidas) y preparar mezcla | T-01 | CA-03, CA-06 | hecha | `audio/vo-master.wav`: `47,10 s` de voz a ritmo `+16%` → `50,60 s` totales (tarjeta `2,0 s` + cola `1,5 s`); `-14,03 LUFS`, TP máster `-1,60 dBTP`; sin música. |
| T-05 | Generar cues desde `WordBoundary` con offset `+2,0 s`, estilo `SubtitleBox` | T-04 | CA-05, CA-06 | hecha | `subs/source-cues.json` (22 cues) y ASS por plataforma vía `subs/build_subs.py`. |
| T-06 | Componer con tarjeta, movimientos por tramo y audio desplazado/cola; exportar con ambos skills | T-03, T-04, T-05 | CA-02, CA-03, CA-04, CA-07, CA-08 | hecha | `compose_and_export.py` → másteres y `outputs/{reels,tiktok}/prompting-vs-rag-*.mp4`. Sin barra de progreso del pipeline (ver Bloqueos). |
| T-07 | Validar exports (hechos, técnica, tarjeta/gancho, correspondencia con la guía, movimientos) y cerrar `MEMORY.md` | T-06 | CA-01 a CA-08 | hecha | Validación local completa el 2026-12-31 (ver evidencia). Pendiente solamente la escucha humana completa y la prueba como borrador en las apps reales, anotadas aparte. `MEMORY.md` actualizado. |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion e imágenes | cumple | Revisión cruzada guion ↔ guía ↔ `F-01`–`F-05`, 2026-12-31 | Afirmaciones cualitativas respaldadas por OpenAI (prompting/fine-tuning) y Lewis et al. (RAG); las imágenes aportadas se tratan como ilustraciones conceptuales, no como capturas ni mediciones. | [spec.md](spec.md), [guia-de-montaje.md](guia-de-montaje.md) |
| CA-02 | Reels / TikTok | cumple | Fotogramas del inicio del gancho en ambos exports, 2026-12-31 | El plano 01 empieza en `t=2,0 s` (< 3 s) con el bloque «ALUCINA DATOS» y primer subtítulo legible en caja opaca. | Export Reels `t≈2,5 s` inspeccionado |
| CA-03 | Reels / TikTok | cumple | `ffprobe` + `audio/timeline.json`, 2026-12-31 | Duración total `50,600 s` (tarjeta `2,0 s` + voz `47,10 s` + cola `1,5 s`, rango `45–55 s`); los 4 tramos de la guía en orden. | Ambos exports |
| CA-04 | Reels / TikTok | cumple | `ffprobe` y decodificación `ffmpeg -f null -`, 2026-12-31 | MP4 H.264 High `1080×1920` `yuv420p` SAR `1:1` BT.709 (`tv`) `30 fps`, AAC `48 kHz` estéreo; decodificación completa sin errores en ambos; `faststart` del comando del skill. | `outputs/reels/`, `outputs/tiktok/` |
| CA-05 | Reels / TikTok | cumple | Revisión visual de tarjeta + 4 planos, 2026-12-31 | Contenidos y subtítulos `SubtitleBox` legibles dentro de las cajas seguras de cada plataforma; recogida la limitación de que la caja tapa parcialmente el arte inferior en los planos 01/02 (frames que llegan a la banda). Previsualización en apps reales: pendiente. | Ambos exports |
| CA-06 | Reels / TikTok | cumple | `loudnorm` JSON en ambos exports + alineación por `WordBoundary` con offset `+2,0 s`, 2026-12-31 | Audio `-14,01 LUFS ±1` y `-1,55 dBTP <= -1` en ambos exports (con `apad` para la cola). Sincronización verificada estructuralmente (22 cues + offset); escucha humana completa pendiente antes de publicar. | `audio/timeline.json`, `subs/source-cues.json` |
| CA-07 | Correspondencia con la guía y movimientos | cumple | Comparación con [guia-de-montaje.md](guia-de-montaje.md) y fotogramas por plano, 2026-12-31 | Orden por contenido verificado (01→02→03→04 del directorio); zoom al bloque rojo (E-01), paneo L→R (E-02, con recorte parcial de la columna izquierda inherente al paneo aprobado), zoom con deriva por columna (E-03, necesariamente sutil a 1.04) y cierre estático con cola de lectura (E-04). | Exports, [direccion-visual.md](direccion-visual.md) |
| CA-08 | Tarjeta inicial y gancho en Reels / TikTok | cumple | Extracción e inspección del fotograma 0 de ambos exports + inicio del gancho, 2026-12-31 | Fotograma 0 = solo logo original + título editorial exacto, sin gancho ni subtítulos; tarjeta de `2,0 s` y plano 01 desde `t=2,0 s` (< 3 s) en ambos exports. | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2026-12-31 | El `.zip` de `tmp/` traía los contenidos de 02/03/04 rotados respecto a la guía. Tras preguntar al usuario, ordenó usar el directorio `tmp/prompting_vs_rag/` (verificado correcto por títulos) y aprobó movimientos según la guía y `SubtitleBox` antes de producir. | El montaje usa el directorio; el zip queda descartado y registrado. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md` (T-01, T-02). |
| 2026-12-31 | En la primera composición, la barra de progreso del pipeline (`y=236`) cruzaba el subtítulo del plano de cierre y el logo superior de los frames aportados. | CA-05/CA-07 habrían fallado visualmente en E-04. | Barra retirada solo para este vídeo en `compose_and_export.py`; recomposición y revalidación completas. T-06, T-07. |

## Cierre

- Estado real del vídeo: **producido** (tarjeta, montaje por tramos con movimientos de la guía y exports generados y validados el 2026-12-31); **no publicado**.
- Documentos o exports entregados y rutas: `videos/prompting-vs-rag/{spec.md,plan.md,direccion-visual.md,tasks.md,guia-de-montaje.md}` + producción en `audio/`, `img/`, `subs/`, `clips/`, `evidencias/frame0-*.png` y exports en `outputs/{reels,tiktok}/prompting-vs-rag-*.mp4` (`50,600 s`).
- Criterios incumplidos y comprobaciones pendientes: ninguno de CA-01–CA-08 en la validación local, con las limitaciones registradas en CA-05/CA-07 (caja de subtítulos sobre frames que llegan abajo; paneo de E-02 que recorta la columna izquierda). Pendientes antes de publicar: escucha humana completa y prueba como borrador en Instagram Reels y TikTok.
- Previsualización en las plataformas: pendiente.
- Aprendizajes incorporados a `MEMORY.md`: fila del vídeo (flujo con paquete del usuario: verificar orden por títulos frente a zip rotado, movimientos por tramo con `zoompan`, retirada de la barra del pipeline cuando los frames ocupan la zona superior).
- Próximo paso: escucha completa y prueba como borrador en las apps reales; no publicar sin esa revisión.
