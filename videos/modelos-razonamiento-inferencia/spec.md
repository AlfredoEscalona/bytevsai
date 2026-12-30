# Especificación — modelos-razonamiento-inferencia

- Estado del vídeo: producido (másteres y exports generados y validados el 2026-12-30; pendiente solo la prueba en las apps reales, T-08; no publicado)
- Fecha y revisión: 2026-12-30 · r1
- Petición y alcance autorizado: generar el siguiente vídeo de ByteVsAI a partir del guion «Modelos de razonamiento» aportado por el usuario, respetando siempre el proceso SDD del proyecto. Incluye producción completa (voz, gráficos, subtítulos, másteres y exports). Publicación no autorizada.
- Tema y objetivo observable: explicar por qué el salto actual en IA ya no es solo entrenar modelos más grandes, sino gastar cómputo al responder (inferencia / *test-time compute*), cómo eso mejora la precisión en tareas exigentes y cómo cambia el coste por consulta (latencia y tokens), introduciendo el enrutado de consultas como práctica de ingeniería.
- Audiencia y conocimiento previo: público tech curioso o general interesado en IA, sin conocimientos previos de inferencia ni de tokens.
- Mensaje principal: pensar más al responder no es gratis: es cómputo en inferencia, y por eso se enruta cada consulta al modelo adecuado.
- Duración objetivo y tolerancia: `~50 s` (`45–55 s`). Guion de `131` palabras ≈ `52,4 s @ 150 ppm` / `49,1 s @ 160 ppm`, antes de pausas entre escenas.
- Idioma, voz y tratamiento del audio: español, voz en off clara y ágil sin silencios muertos (TTS `edge-tts` `es-ES-AlvaroNeural` `+12%`, mismo criterio que el vídeo anterior); referencia interna de sonoridad de los skills (`-14 LUFS ±1 LU`, `<= -1 dBTP`, con objetivo TP de mezcla `-1,6 dBTP` para absorber la codificación AAC); sin música de fondo.
- Incluido: guion aportado por el usuario (5 bloques por escenas), verificación de hechos `F-01`–`F-06`, gráficos propios Terminal Nítido, voz TTS, subtítulos desde fuente común para Reels y TikTok, másteres y exports validados.
- Fuera de alcance: publicación en redes, cifras concretas de precio/latencia de proveedores concretos (no verificables de forma estable), benchmarks numéricos de modelos concretos y animación generativa de las escenas con texto (las escenas con texto/diagramas se renderizan de forma determinista HTML→PNG + FFmpeg, como en el vídeo anterior, para no deformar el texto).

## Hechos y fuentes

| ID | Afirmación concreta | Fuente (URL o ruta) y fecha de consulta | Evidencia y límites | Estado de verificación |
| --- | --- | --- | --- | --- |
| F-01 | La nueva generación de modelos (p. ej. la serie o1 de OpenAI) está entrenada para «pensar más» antes de responder, usando una cadena de pensamiento interna; escalar el tiempo de pensamiento en inferencia mejora el rendimiento en problemas difíciles. | https://openai.com/index/learning-to-reason-with-llms/ (comprobada viva el 2026-12-30) | Publicación de OpenAI (sep 2024). Describe su serie o1; no generaliza a todos los proveedores. | Verificado |
| F-02 | Escalar el cómputo en tiempo de inferencia (*test-time*) mejora el desempeño en tareas de razonamiento y, usado de forma óptima, puede ser más eficaz que simplemente escalar el modelo. | https://arxiv.org/abs/2408.03314 (comprobada viva el 2026-12-30) | Snell et al. (2024), «Scaling LLM Test-Time Compute Optimally…». Resultados en conjuntos de razonamiento concretos; el guion solo afirma la dirección cualitativa. | Verificado |
| F-03 | Los modelos de razonamiento pueden aprender cadenas de pensamiento largas (comprobar, revisar y corregir antes de responder) mediante aprendizaje por refuerzo a gran escala. | https://arxiv.org/abs/2501.12948 (comprobada viva el 2026-12-30) | DeepSeek-R1 (2025). El paper muestra esas conductas en su modelo; el guion las describe de forma genérica. | Verificado |
| F-04 | Pedir al modelo que razone paso a paso (cadena de pensamiento) mejora de forma sustancial el desempeño en problemas aritméticos, lógicos y de sentido común. | https://arxiv.org/abs/2201.11903 (comprobada viva el 2026-12-30) | Wei et al. (2022), *Chain-of-Thought Prompting*. El guion lo resume como «en lógica, código o matemáticas, pensar más sube la precisión», cualitativo y sin cifras. | Verificado |
| F-05 | Generar más tokens internos/visibles implica más tiempo de generación (latencia) y más coste por consulta, porque el cómputo y la facturación crecen con los tokens procesados. | Consecuencia directa de `F-01`–`F-03`; patrón de coste/latencia discutido en https://www.anthropic.com/research/building-effective-agents (comprobada viva el 2026-12-30) | Sin cifras concretas: la magnitud depende del modelo, el proveedor y el precio por token vigentes. El vídeo usa comparación cualitativa (barras ilustrativas, sin cantidades inventadas). | Verificado (cualitativo) |
| F-06 | Una práctica de ingeniería habitual es enrutar cada consulta al modelo adecuado: lo simple a un modelo rápido/barato y lo complejo a uno con razonamiento profundo (patrón *routing*). | https://www.anthropic.com/research/building-effective-agents (comprobada viva el 2026-12-30) | Anthropic, «Building effective agents» (2024): describe el patrón de enrutado por clasificación de la consulta. | Verificado |

## Entregables

- Documentos SDD: `videos/modelos-razonamiento-inferencia/{spec.md,plan.md,tasks.md}`.
- Producción: `audio/vo-master.wav` + `audio/timeline.json`, `img/e01.png`–`e05.png`, `subs/source-cues.json` y `subs/subtitles-{reels,tiktok}.ass`, másteres `master-reels.mp4` / `master-tiktok.mp4` y `compose_and_export.py`.
- Exports finales: `outputs/reels/modelos-razonamiento-inferencia-reels.mp4` y `outputs/tiktok/modelos-razonamiento-inferencia-tiktok.mp4`.
- Publicación: fuera del alcance salvo petición explícita.

## Criterios de aceptación

| ID | Resultado exigido | Método de comprobación |
| --- | --- | --- |
| CA-01 | Todas las afirmaciones del guion y los gráficos coinciden con los hechos verificados `F-01`–`F-06`, sin cifras de coste/latencia inventadas (comparación solo cualitativa/ilustrativa). | Revisión cruzada guion ↔ gráficos ↔ tabla de hechos. |
| CA-02 | Los primeros 3 s muestran el contraste concreto (`training` vs. `inference`: «gastar cómputo al responder»), estímulo visual inmediato y titular `Hook` legible dentro de la zona segura común de `brand.md`. | Revisión de fotogramas `0,0–3,0 s` en ambos exports. |
| CA-03 | La pieza explica el arco completo (modelo clásico de 1 pase → razonamiento paso a paso → precisión vs. factura → enrutado) en `45–55 s` con locución comprensible. | Lectura cronometrada y medición de duración con `ffprobe`. |
| CA-04 | Cada export cumple las especificaciones del skill de su plataforma (MP4, H.264 High, `1080×1920`, SAR `1:1`, `yuv420p`, SDR BT.709, `30 fps`, AAC `48 kHz` estéreo, `+faststart`). | `ffprobe` y decodificación `ffmpeg -f null -` según `export-reels` / `export-tiktok`. |
| CA-05 | Cajas completas de `Hook`, subtítulos, etiquetas y métricas respetan `.agents/rules/brand.md` y la identidad Terminal Nítido en cada plataforma. | Revisión visual de cada escena; anotar aparte la previsualización en apps reales (pendiente, T-08). |
| CA-06 | Voz y subtítulos sincronizados y audio a `-14 LUFS ±1 LU` y `<= -1 dBTP` en el export final. | Alineación por `WordBoundary`/`timeline.json` + medición JSON `loudnorm` en ambos exports. |

## Supuestos y decisiones pendientes

| Asunto | Supuesto o dato pendiente | Impacto | ¿Bloquea? | Resolución |
| --- | --- | --- | --- | --- |
| Método de producción visual | Se asume el pipeline consolidado del proyecto (HTML/CSS → PNG `1080×1920` + FFmpeg), no clips generativos, porque todas las escenas llevan texto/datos que un modelo generativo deformaría. | Afecta a gráficos y composición. | No | Se documenta aquí; si el usuario quiere clips con modelo de vídeo generativo, se planifica como variante aparte. |
| Duración y escenas | Se adoptan los 5 bloques del guion (`E-01`–`E-05`) con los ritmos orientativos de las notas de edición del usuario, ajustados al audio real. | Afecta a tiempos de montaje. | No | Tiempos finales = `audio/timeline.json`. |
| Voz y música | TTS `es-ES-AlvaroNeural +12%`, sin música, mismo criterio que `origen-ia-transformer`. | Afecta a mezcla y subtítulos. | No | Decidido por consistencia con el flujo consolidado. |

## Cambios de alcance

| Fecha | Cambio y motivo | Criterios, plan y tareas afectados |
| --- | --- | --- |
| 2026-12-30 | Creación de la especificación `r1` a partir del guion aportado por el usuario (bloques `E-01`–`E-05`, `45–55 s`) y autorización de producción completa. | `spec.md`, `plan.md`, `tasks.md` |
