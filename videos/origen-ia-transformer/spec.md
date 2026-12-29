# Especificación — origen-ia-transformer

- Estado del vídeo: producido (másteres y exports generados y validados el 2026-12-29; pendiente solo la prueba en las apps reales, T-10; no publicado)
- Fecha y revisión: 2026-12-29 · r3 (producción)
- Petición y alcance autorizado: guion y planificación SDD del primer vídeo. Guion aprobado el 2026-12-29; producción (voz TTS, gráficos, subtítulos, másteres y exports) autorizada por el usuario al retomar la tarea ese mismo día. Publicación no autorizada.
- Tema y objetivo observable: explicar el origen de la IA generativa actual desde el algoritmo Transformer (2017) hasta la llegada de ChatGPT (2022), incluyendo qué era el paper original, qué son las RNN, qué es el Transformer (*self-attention* con ejemplo concreto), su ventaja real en GPU, su coste cuadrático (`O(n²)`) y por qué se popularizó al publicarse el estudio y su código en abierto.
- Audiencia y conocimiento previo: público tech curioso o general con interés en IA, sin necesidad de conocimientos previos de redes neuronales ni álgebra lineal.
- Mensaje principal: la IA generativa actual descansa en una arquitectura de 2017 (Transformer) combinada con escala (2018–2020) y alineación con feedback humano (2022).
- Duración objetivo y tolerancia: `~95 s` (`90–105 s`, según ritmo real de locución; `253` palabras = `~101,2 s` a `150 ppm` / `~94,9 s` a `160 ppm`).
- Idioma, voz y tratamiento del audio: español (neutro/España según locutor), voz en off clara y ágil sin silencios muertos; referencia interna de sonoridad de los skills (`-14 LUFS ±1 LU`, `<= -1 dBTP`).
- Incluido: guion aprobado (`r2`) por escenas, texto/subtítulos base alineados a la identidad **Terminal Nítido**, tabla de hechos verificados (`F-01` a `F-09`), plan de recursos y tareas SDD.
- Fuera de alcance: publicación en redes y cobertura de arquitecturas posteriores a 2022 (p. ej. modelos de razonamiento, MoE avanzados o variantes *linear attention*).

## Hechos y fuentes

| ID | Afirmación concreta | Fuente (URL o ruta) y fecha de consulta | Evidencia y límites | Estado de verificación |
| --- | --- | --- | --- | --- |
| F-01 | El paper *"Attention Is All You Need"* (`arXiv:1706.03762`) se envió el 12 de junio de 2017, con 8 autores liderados por Ashish Vaswani (Google Brain / Google Research / University of Toronto), y presentó la arquitectura Transformer basada solo en mecanismos de atención, sin recurrencia ni convoluciones. | https://arxiv.org/abs/1706.03762 (consultado 2026-12-29) | Resumen y metadatos de arXiv v1. El paper evalúa transducción de secuencias en traducción automática (WMT 2014). | Verificado |
| F-02 | En la Tabla 1 del paper, **Self-Attention** requiere `O(1)` operaciones secuenciales y camino máximo `O(1)` frente a **Recurrent** (`O(n)` en ambos), lo que permite paralelizar el entrenamiento. | https://arxiv.org/abs/1706.03762 (consultado 2026-12-29) | Complejidad teórica por capa; en la práctica el paralelismo total también depende de memoria y hardware. | Verificado |
| F-03 | La complejidad por capa de **Self-Attention** es `O(n² · d)` frente a `O(n · d²)` de una capa recurrente (`n` = longitud de secuencia, `d` = dimensión de representación). | https://arxiv.org/abs/1706.03762 (consultado 2026-12-29) | Válido para atención estándar (sin optimizaciones posteriores como FlashAttention o atención dispersa). | Verificado |
| F-04 | El Transformer *"big"* alcanzó `28.4 BLEU` en WMT 2014 EN-DE y `41.8 BLEU` como modelo único (*single-model*) en WMT 2014 EN-FR tras entrenar `3,5 días` en `8 GPUs NVIDIA P100`. | https://arxiv.org/abs/1706.03762 (consultado 2026-12-29) | El abstract reporta `41.8` para EN-FR; algunas revisiones/tablas reportan variantes cercanas (`41.0–41.1`). Especificar siempre `single-model` en pantalla. | Verificado |
| F-05 | **BERT** (`arXiv:1810.04805`, Google) se publicó en arXiv el 11 de octubre de 2018 introduciendo preentrenamiento bidireccional con Transformers para comprensión del lenguaje. | https://arxiv.org/abs/1810.04805 (consultado 2026-12-29) | Fecha de envío inicial en arXiv. | Verificado |
| F-06 | **GPT-1** (*"Improving Language Understanding by Generative Pre-Training"*, 11 jun 2018) tenía `117M` parámetros; **GPT-2** (*"Language Models are Unsupervised Multitask Learners"*, 14 feb 2019), `1.5B`; **GPT-3** (`arXiv:2005.14165`, mayo 2020), `175B` (~`1.495×` frente a GPT-1). | https://openai.com/index/language-unsupervised/ y https://arxiv.org/abs/2005.14165 (consultado 2026-12-29) | Comparación basada únicamente en número de parámetros (no refleja coste de entrenamiento ni datos por separado). | Verificado |
| F-07 | **InstructGPT** (`arXiv:2203.02155`, marzo 2022) aplicó aprendizaje por refuerzo con feedback humano (RLHF) para alinear modelos de lenguaje a instrucciones de usuario. | https://arxiv.org/abs/2203.02155 (consultado 2026-12-29) | Fecha de envío inicial en arXiv. | Verificado |
| F-08 | **ChatGPT** se lanzó como vista previa de investigación el **30 de noviembre de 2022** como modelo hermano de InstructGPT ajustado para diálogo. | https://openai.com/index/chatgpt/ (consultado 2026-12-29) | Publicación oficial de OpenAI. Evitar afirmaciones no verificadas de récord de crecimiento si no se cita fuente específica. | Verificado |
| F-09 | Google Brain publicó la implementación oficial de referencia del Transformer en GitHub dentro de `tensorflow/tensor2tensor` (`tensor2tensor/models/transformer.py`) bajo licencia **Apache 2.0**. | https://github.com/tensorflow/tensor2tensor (consultado 2026-12-29) | Repositorio hoy obsoleto/archivado en favor de sucesores como Trax, pero respalda la disponibilidad original en código abierto. | Verificado |

## Entregables

- **En esta fase (planificación):** `videos/origen-ia-transformer/spec.md`, `plan.md` y `tasks.md`.
- **Producción (generada el 2026-12-29):**
  - Voz TTS y pista de audio: `audio/vo-master.wav` y `audio/timeline.json` (`96,17 s`, `-14,03 LUFS`, `-1,60 dBTP`).
  - Gráficos de escena: `img/e01.png`–`img/e09.png` (HTML/CSS renderizados con `img/render_scenes.py`).
  - Subtítulos desde fuente común: `subs/source-cues.json` → `subs/subtitles-reels.ass` y `subs/subtitles-tiktok.ass` (basados en `templates/`).
  - Másters `master-reels.mp4` y `master-tiktok.mp4`, clips por escena en `clips/` y script `compose_and_export.py`.
  - Exports finales: `outputs/reels/origen-ia-transformer-reels.mp4` y `outputs/tiktok/origen-ia-transformer-tiktok.mp4` (`96,167 s`, validados; ver [tasks.md](tasks.md)).
- **Publicación:** fuera del alcance salvo petición explícita.

## Criterios de aceptación

| ID | Resultado exigido | Método de comprobación |
| --- | --- | --- |
| CA-01 | Todas las fechas, cifras y afirmaciones técnicas del guion y gráficos coinciden con la tabla de hechos verificados (`F-01` a `F-09`). | Revisión cruzada entre `plan.md`, texto final de `.ass` y fuentes de `spec.md`. |
| CA-02 | Los primeros `3–5 s` muestran conflicto/contraste concreto (`2017 → IA actual`), estímulo visual inmediato (encabezado real del paper) y titular `Hook` legible dentro de la zona segura común de `brand.md`. | Revisión de fotogramas `0.0 s – 3.0 s` en ambos exports. |
| CA-03 | La pieza explica el arco completo (paper + código abierto → RNN → Transformer / *self-attention* → `O(n²)` → escala → RLHF/ChatGPT) en `90–105 s` con locución comprensible (`~150–160 ppm`). | Lectura cronometrada y medición de duración con `ffprobe`. |
| CA-04 | Cada export cumple las especificaciones técnicas del skill de su plataforma (MP4, H.264 High, `1080×1920`, `SAR 1:1`, `yuv420p`, SDR `BT.709`, `30 fps`, AAC `48 kHz` estéreo, `-movflags +faststart`). | Comprobación `ffprobe` y decodificación `ffmpeg -f null -` según `export-reels` y `export-tiktok`. |
| CA-05 | Cajas completas de `Hook`, subtítulos, etiquetas `TECH`/`IA` y métricas respetan `.agents/rules/brand.md` y la identidad **Terminal Nítido** en cada plataforma. | Revisión visual de cada escena y anotación aparte de la previsualización en apps reales. |
| CA-06 | Voz y subtítulos están sincronizados y el audio cumple `-14 LUFS ±1 LU` y `<= -1 dBTP`. | Escucha completa y medición JSON con `loudnorm` en ambos exports. |

## Supuestos y decisiones pendientes

| Asunto | Supuesto o dato pendiente | Impacto | ¿Bloquea? | Resolución |
| --- | --- | --- | --- | --- |
| Origen de la voz en off | Resuelto: TTS `edge-tts`, voz `es-ES-AlvaroNeural` a `+12%`, con `WordBoundary` por palabra para sincronizar subtítulos. | Define la tarea de audio y la sincronización de timestamps `.ass`. | No | TTS `+12%` para ritmo ágil (~158 ppm); escucha humana completa pendiente antes de publicar. |
| Herramienta de gráficos/diagramas | Resuelto: HTML/CSS renderizado a PNG `1080×1920` con `img/render_scenes.py`. | Afecta al tiempo de producción visual. | No | HTML/CSS → PNG; la cabecera del paper es una reconstrucción propia con atribución visible. |
| Música de fondo | Resuelto: sin música, solo voz, para máxima claridad de locución y subtítulos. | Solo afecta a la mezcla final. | No | Sin pista musical en `vo-master.wav`. |

## Cambios de alcance

| Fecha | Cambio y motivo | Criterios, plan y tareas afectados |
| --- | --- | --- |
| 2026-12-29 | Creación inicial (`r1`) — solo guion y planificación SDD (`~46 s`). | `spec.md`, `plan.md`, `tasks.md` |
| 2026-12-29 | Revisión `r2` — guion ampliado y aprobado por el usuario (`253` palabras, `~95 s @ 160 ppm` / `~101 s @ 150 ppm`) para explicar el paper + código abierto (`F-09`), RNN, Transformer con ejemplo cotidiano y nuevo cierre de ByteVsAI. | `spec.md` (`F-09`, duración, `CA-01`, `CA-03`), `plan.md`, `tasks.md` |
| 2026-12-29 | Producción `r3` — el usuario autoriza retomar y terminar la producción: voz TTS, gráficos HTML→PNG, subtítulos por `WordBoundary`, másteres y exports validados (`96,167 s`). Publicación sigue fuera de alcance (T-10 en apps reales). | `spec.md` (estado, alcance, entregables, supuestos), `plan.md`, `tasks.md`, `MEMORY.md` |

