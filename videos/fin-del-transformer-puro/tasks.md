# Tareas y validación — fin-del-transformer-puro

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`. Una tarea hecha debe tener un resultado real; preparar un comando no equivale a ejecutarlo.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Verificar hechos y fuentes primarias (`F-01` a `F-06`) | — | CA-01 | hecha | Tabla verificada el 2026-12-30 en [spec.md](spec.md) (URLs arXiv comprobadas vivas por HTTP directo, 200 OK). |
| T-02 | Dirección visual: reutilizar la aprobada en MoE y definir la tarjeta inicial | Guion y objetivo definidos | CA-02, CA-07, CA-08 | hecha | Registrado en [direccion-visual.md](direccion-visual.md): misma dirección vectorial aprobada el 2026-12-30 en MoE (sin muestras nuevas por misma técnica/alcance); tarjeta dedicada de `2,0 s` solo logo + título. |
| T-03 | Generar voz TTS, medir duración (tarjeta incluida) y preparar mezcla | T-01 | CA-03, CA-06 | hecha | `audio/vo-master.wav`: `50,80 s` de voz a ritmo `+20%` → `52,80 s` totales con la tarjeta de `2,0 s`; `-14,04 LUFS`, TP máster `-1,60 dBTP`; sin música. |
| T-04 | Producir tarjeta inicial y gráficos `E-01`–`E-05` siguiendo la dirección aprobada | T-02 | CA-01, CA-05, CA-07, CA-08 | hecha | `img/card.png` + `img/e01.png`–`e05.png` renderizados con `img/render_scenes.py` (SVG exactos + logo real). Corregido antes de componer: el tercer bloque de `E-04` se salía del lienzo y la nota de `E-03` excedía el margen derecho. |
| T-05 | Generar cues desde `WordBoundary` con offset `+2,0 s` + ASS por plataforma | T-03 | CA-05, CA-06 | hecha | `subs/source-cues.json` (26 cues con offset de tarjeta aplicado vía `CARD_OFFSET=2.0` en `subs/build_subs.py`) y ASS por plataforma. |
| T-06 | Componer con tarjeta (2,0 s, sin fundido de entrada) y audio desplazado; exportar con ambos skills | T-03, T-04, T-05 | CA-02, CA-03, CA-04, CA-08 | hecha | `compose_and_export.py` → `master-reels.mp4`, `master-tiktok.mp4`, `outputs/reels/fin-del-transformer-puro-reels.mp4`, `outputs/tiktok/fin-del-transformer-puro-tiktok.mp4`. |
| T-07 | Validar exports (hechos, técnica, tarjeta/gancho CA-08, comparativa CA-07) y cerrar `MEMORY.md` | T-06 | CA-01 a CA-08 | hecha | Validación local completa el 2026-12-30 (ver evidencia). Pendiente solamente la escucha humana completa y la prueba como borrador en las apps reales, anotadas aparte (no bloquean el export; sí la publicación). `MEMORY.md` actualizado. |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion y gráficos | cumple | Revisión cruzada guion ↔ gráficos ↔ `F-01`–`F-06`, 2026-12-30 | Matriz dispersa y curvas rotuladas «ilustrativas» (sin valores inventados); «2–3»/híbridos descritos cualitativamente con sus fuentes (Longformer/BigBird, Mamba, Jamba, FlashAttention, retrieval heads). Ningún esquema presentado como medición. | [spec.md](spec.md), `img/e02.png`, `img/e03.png` |
| CA-02 | Reels / TikTok | cumple | Fotogramas del inicio del gancho en ambos exports, 2026-12-30 | El gancho empieza en `t=2,0 s` (< 3 s): pregunta «¿Ya tiene sustituto?» + `O(n²)` tachado a medias y primer subtítulo legible en la zona segura. | Export Reels `t≈2,5 s` inspeccionado |
| CA-03 | Reels / TikTok | cumple | `ffprobe` + `audio/timeline.json`, 2026-12-30 | Duración total `52,798 s` (tarjeta `2,0 s` + voz `50,80 s`, rango `45–55 s`); arco completo hasta el remate. | Ambos exports |
| CA-04 | Reels / TikTok | cumple | `ffprobe` y decodificación `ffmpeg -f null -`, 2026-12-30 | MP4 H.264 High `1080×1920` `yuv420p` SAR `1:1` BT.709 (`tv`) `30 fps`, AAC `48 kHz` estéreo; decodificación completa sin errores en ambos; `faststart` del comando del skill. | `outputs/reels/`, `outputs/tiktok/` |
| CA-05 | Reels / TikTok | cumple | Revisión visual de tarjeta + 5 escenas `t≈0–49 s`, 2026-12-30 | Logo/título, titulares, matriz, curvas, bloques, etiquetas y subtítulos dentro de las cajas seguras de cada plataforma; márgenes ASS diferenciados. Previsualización en apps reales: pendiente (anotada aparte). | Ambos exports |
| CA-06 | Reels / TikTok | cumple | `loudnorm` JSON en ambos exports + alineación por `WordBoundary` con offset `+2,0 s`, 2026-12-30 | Audio `-14,04 LUFS ±1` y `-1,57 dBTP <= -1` en ambos exports (audio desplazado con `adelay=2000`). Sincronización verificada estructuralmente (26 cues + offset); escucha humana completa pendiente antes de publicar. | `audio/timeline.json`, `subs/source-cues.json` |
| CA-07 | Dirección visual y escenas finales | cumple | Comparación con la dirección aprobada en MoE y fotogramas finales, 2026-12-30 | Mismo mundo/paleta/tipografías y capas exactas que las muestras aprobadas de MoE; diagramas nuevos legibles a tamaño móvil, sin artefactos tras corregir el bloque de `E-04` y la nota de `E-03`. | [direccion-visual.md](direccion-visual.md) |
| CA-08 | Tarjeta inicial y gancho en Reels / TikTok | cumple | Extracción e inspección del fotograma 0 de ambos exports + inicio del gancho, 2026-12-30 | Fotograma 0 = solo logo original + título editorial exacto, completos y legibles, sin gancho ni subtítulos; tarjeta de `2,0 s` y gancho en `t=2,0 s` (< 3 s) en ambos exports. No es una portada externa ni un fotograma único: es el plano inicial del archivo. | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2026-12-30 | Creación `r1` desde el guion del usuario, con la tarjeta inicial dedicada (criterio vigente) y la dirección vectorial de MoE reutilizada sin muestras nuevas. | La voz y los subtítulos llevan offset `+2,0 s`; duración total incluye la tarjeta (`52,80 s`). | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md`. |
| 2026-12-30 | En la revisión visual previa a la exportación, el tercer bloque de `E-04` se salía del lienzo SVG y la nota de `E-03` excedía el margen derecho seguro para TikTok. | CA-05/CA-07 habrían fallado en esas escenas. | Geometría de bloques corregida (230 px, sin desborde) y nota de `E-03` acortada; re-render, recomposición y revalidación completas. T-04, T-06, T-07. |

## Cierre

- Estado real del vídeo: **producido** (tarjeta inicial, másteres y exports generados y validados el 2026-12-30, con fotograma 0 y gancho < 3 s verificados en ambos exports); **no publicado**.
- Documentos o exports entregados y rutas: `videos/fin-del-transformer-puro/{spec.md,plan.md,direccion-visual.md,tasks.md}` + producción en `audio/`, `img/`, `subs/`, `clips/`, `evidencias/frame0-*.png` y exports en `outputs/{reels,tiktok}/fin-del-transformer-puro-*.mp4` (`52,798 s`).
- Criterios incumplidos y comprobaciones pendientes: ninguno de CA-01–CA-08 en la validación local. Pendientes antes de publicar: escucha humana completa y prueba como borrador en Instagram Reels y TikTok (márgenes/portada en las apps reales).
- Previsualización en las plataformas: pendiente.
- Aprendizajes incorporados a `MEMORY.md`: fila del vídeo (primer vídeo con tarjeta inicial dedicada de 2,0 s según el criterio vigente; offset de audio/subtítulos al componer).
- Próximo paso: escucha completa y prueba como borrador en las apps reales; no publicar sin esa revisión.
