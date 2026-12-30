# Tareas y validación — mixture-of-experts

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`. Una tarea hecha debe tener un resultado real; preparar un comando no equivale a ejecutarlo.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Verificar hechos y fuentes primarias (`F-01` a `F-06`) | — | CA-01 | hecha | Tabla verificada el 2026-12-30 en [spec.md](spec.md) (URLs arXiv comprobadas vivas por HTTP directo, 200 OK). |
| T-02 | Definir dirección visual y preparar 2–3 muestras representativas (`E-01`, `E-03`, `E-04`) | Guion y objetivo definidos | CA-02, CA-07 | hecha | Propuesta en [direccion-visual.md](direccion-visual.md). Generación de imágenes no disponible (saldo vacío, 3 modelos); muestras v1 vectoriales SVG en `visual/e01-muestra-v1.png`, `e03-muestra-v1.png`, `e04-muestra-v1.png` (`visual/make_samples.py`), inspeccionadas a tamaño completo el 2026-12-30. |
| T-03 | Presentar las muestras y registrar elección/ajustes del usuario o delegación explícita | T-02 | CA-07 | hecha | Usuario: «Aprobar vectorial (Recomendado)» el 2026-12-30. Registrado en [direccion-visual.md](direccion-visual.md) (sección «Decisión sobre el estilo») antes de producir el resto. |
| T-04 | Producir gráficos restantes (`E-02`, `E-05` y capas exactas) siguiendo la dirección elegida | T-03 resuelta | CA-05, CA-07 | hecha | `img/e01.png`–`e05.png` renderizados con `img/render_scenes.py` (SVG exactos + logo real como capas). |
| T-05 | Integrar logo original y título editorial desde el fotograma 0 y comprobar la apertura de ambos exports | Composición y exports disponibles | CA-02, CA-08 | hecha | Logo `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` (150 px) + título exacto en `E-01` durante toda la escena (~8,8 s). Fotogramas 0 extraídos e inspeccionados: `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png`. |
| T-06 | Generar voz TTS (independiente de la revisión visual), medir duración y preparar mezcla | T-01 | CA-03, CA-06 | hecha | `audio/vo-master.wav`: `50,89 s` (rango `45–55 s` a ritmo `+20%`, sin cortar el guion), `-14,06 LUFS`, TP máster `-1,60 dBTP`; sin música. |
| T-07 | Generar cues desde `WordBoundary` + `subtitles-reels.ass` y `subtitles-tiktok.ass` | T-06 | CA-01, CA-05, CA-06 | hecha | `subs/source-cues.json` (26 cues, `0,196–50,073 s`) y ASS por plataforma vía `subs/build_subs.py`. |
| T-08 | Componer montaje, renderizar másteres por plataforma y exportar con ambos skills | T-04, T-05, T-07 | CA-02, CA-03, CA-04, CA-05, CA-08 | hecha | `compose_and_export.py` → `master-reels.mp4`, `master-tiktok.mp4`, `outputs/reels/mixture-of-experts-reels.mp4`, `outputs/tiktok/mixture-of-experts-tiktok.mp4`. |
| T-09 | Validar exports (hechos, técnica, comparativa visual con muestras CA-07, fotograma 0 CA-08) y cerrar `MEMORY.md` | T-08 | CA-01 a CA-08 | hecha | Validación local completa el 2026-12-30 (ver evidencia). Pendiente solamente la escucha humana completa y la prueba como borrador en las apps reales, anotadas aparte (no bloquean el export; sí la publicación). `MEMORY.md` actualizado. |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion y gráficos | cumple | Revisión cruzada guion ↔ gráficos ↔ `F-01`–`F-06`, 2026-12-30 | «2–3 expertos» rotulado como esquema ilustrativo (Switch=1, Mixtral=2 en las fuentes); ejemplos con cifra atribuidos a su modelo (DeepSeek-V3 citado solo en la especificación, sin cifra inventada en pantalla); VRAM/cómputo en comparación cualitativa. Ninguna ilustración presentada como evidencia real. | [spec.md](spec.md), `img/e03.png`, `img/e04.png` |
| CA-02 | Reels / TikTok | cumple | Fotogramas `0,0–3,0 s` de ambos exports, 2026-12-30 | Desde t=0: logo + título exacto + gancho «Enorme por fuera, mínimo por token» con red de pocos nodos encendidos; subtítulo legible con audio silenciado. Sin intro ni fundido. | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` |
| CA-03 | Reels / TikTok | cumple | `ffprobe` + `audio/timeline.json`, 2026-12-30 | Duración `50,894 s` (rango `45–55 s`); arco completo denso → router → cómputo pequeño/VRAM → remate. | Ambos exports |
| CA-04 | Reels / TikTok | cumple | `ffprobe` y decodificación `ffmpeg -f null -`, 2026-12-30 | MP4 H.264 High `1080×1920` `yuv420p` SAR `1:1` BT.709 (`tv`) `30 fps`, AAC `48 kHz` estéreo; decodificación completa sin errores en ambos; `faststart` del comando del skill. | `outputs/reels/`, `outputs/tiktok/` |
| CA-05 | Reels / TikTok | cumple | Revisión visual de las 5 escenas en exports, 2026-12-30 | Logo/título, titulares, etiquetas y subtítulos dentro de las cajas seguras de cada plataforma; márgenes ASS diferenciados. Previsualización en apps reales: pendiente (anotada aparte). | Ambos exports |
| CA-06 | Reels / TikTok | cumple | `loudnorm` JSON en ambos exports + alineación por `WordBoundary`, 2026-12-30 | Audio `-14,05 LUFS ±1` y `-1,59 dBTP <= -1` en ambos exports. Sincronización verificada estructuralmente (26 cues por palabra); escucha humana completa pendiente antes de publicar. | `audio/timeline.json`, `subs/source-cues.json` |
| CA-07 | Dirección visual y escenas finales | cumple | Comparación muestras v1 aprobadas ↔ fotogramas finales, 2026-12-30 | `E-01`/`E-03`/`E-04` conservan composición, paleta y etiquetas de las muestras; `E-02`/`E-05` siguen el mismo acabado. Sin artefactos de texto (todas las capas son exactas) y sin deformación del logo. | [direccion-visual.md](direccion-visual.md) («Comparación con el resultado») |
| CA-08 | Fotograma 0 y apertura de Reels / TikTok | cumple | Extracción e inspección del fotograma 0 de ambos exports + revisión en `t=0,5 s`, 2026-12-30 | Logo original y título editorial exacto completos, reconocibles y legibles desde el fotograma 0 de ambos exports, visibles durante toda `E-01` (~8,8 s de lectura). No es un único fotograma ni una portada externa. | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2026-12-30 | Creación `r1` desde el guion del usuario. `158` palabras excederían `55 s` a `+12%`; ritmo fijado a `+20%` sin cortar frases (resultado real: `50,89 s`). | CA-03 cumplido con la medición real. | `spec.md`, `plan.md`, `tasks.md` (T-06). |
| 2026-12-30 | Generación de imágenes no disponible: `muse-image-2.0`, `seedream-5.5` y `grok-imagine-image-2.0` exigen saldo (vacío) en OpenCode Console. | La propuesta inicial (ilustración 3D) no pudo generarse. | Alternativa concreta registrada en `direccion-visual.md`/`visual/generacion-v1.json`: muestras vectoriales SVG exactas, aprobadas por el usuario antes de producir el resto. T-02–T-04. |
| 2026-12-30 | En `E-02` las etiquetas de escena se partían en dos líneas y podían rozar los subtítulos. | Riesgo menor de colisión con los ASS. | Etiquetas acortadas a una línea (`img/render_scenes.py`) y re-render antes de componer. T-04. |

## Cierre

- Estado real del vídeo: **producido** (másteres y exports generados y validados el 2026-12-30, con dirección visual aprobada y fotograma 0 verificado en ambos exports); **no publicado**.
- Documentos o exports entregados y rutas: `videos/mixture-of-experts/{spec.md,plan.md,direccion-visual.md,tasks.md}` + producción en `audio/`, `img/`, `visual/`, `subs/`, `clips/`, `evidencias/frame0-*.png` y exports en `outputs/{reels,tiktok}/mixture-of-experts-*.mp4` (`50,894 s`).
- Criterios incumplidos y comprobaciones pendientes: ninguno de CA-01–CA-08 en la validación local. Pendientes antes de publicar: escucha humana completa y prueba como borrador en Instagram Reels y TikTok (márgenes/portada en las apps reales).
- Previsualización en las plataformas: pendiente.
- Aprendizajes incorporados a `MEMORY.md`: fila del vídeo (método vectorial aprobado cuando la generación no está disponible; ritmo TTS `+20%` para guiones de ~158 palabras en 45–55 s).
- Próximo paso: escucha completa y prueba como borrador en las apps reales; no publicar sin esa revisión. Si se recarga el saldo, puede valorarse una variante con ilustración generada sin tocar esta dirección aprobada.
