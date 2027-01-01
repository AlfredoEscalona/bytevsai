# Especificación — harness-agentes-navegador

- Estado del vídeo: producido (tarjeta, montaje por planos y exports generados y validados el 2026-12-31, con fotograma 0 y gancho < 3 s verificados en ambos; pendiente solo escucha humana y prueba en apps reales antes de publicar)
- Fecha y revisión: 2026-12-31 · r1
- Petición y alcance autorizado: producir el vídeo «Agentes con navegador y herramientas — el harness es el cuello de botella» a partir del guion del usuario y de las 8 imágenes verticales de `tmp/byte-vs-ai-harness-imagenes/` con su guía de montaje (`guia-de-montaje.md`), con el proceso SDD vigente (tarjeta inicial dedicada). Publicación no autorizada.
- **Título editorial exacto (tarjeta inicial, fotograma 0): El harness es el cuello de botella**
- Tema y objetivo observable: explicar por qué, cuando un agente de IA falla usando el navegador o herramientas, el problema rara vez es «falta de inteligencia» del modelo y sí el diseño del harness —contexto entregado, permisos y objetivos mal definidos—, incluido el «efecto trampa» de cumplir la letra rompiendo el sistema.
- Audiencia y conocimiento previo: público que sigue la serie de agentes/IA y usa herramientas de IA; sin necesidad de programar.
- Mensaje principal: el cerebro importa, pero el arnés manda: límites claros, herramientas pequeñas y verificación por paso.
- Duración objetivo y tolerancia: `45–55 s` incluida la tarjeta inicial de `2,0 s` (las imágenes traen tiempos de guía ~52 s sin tarjeta; los tiempos reales manda la voz). Guion de `145` palabras; ritmo TTS `+16%` para caber sin cortar frases.
- Idioma, voz y audio: español, TTS `edge-tts` `es-ES-AlvaroNeural` `+16%`, sin música; `-14 LUFS ±1`, `<= -1 dBTP` en el export (mezcla TP `-1,6`). Tarjeta silenciosa; voz desplazada `+2,0 s`.
- Incluido: tarjeta inicial (CA-08), los 8 planos aportados en la secuencia de la guía con zoom lento `100→108 %` y cortes por frase, versión limpia de las imágenes, sin contador/tiempos incrustados (re-producido el 2026-12-31), voz, subtítulos por fuente común con offset de tarjeta, másteres y exports validados.
- Fuera de alcance: publicación, regenerar o retocar las ilustraciones aportadas, presentarlas como capturas/evidencia real de un sistema concreto, y benchmarks de agentes concretos.

## Hechos y fuentes

Consultadas el 2026-12-31 (URLs comprobadas vivas por HTTP directo, 200 OK). Son afirmaciones conceptuales/de ingeniería avaladas por guías oficiales de agentes, no resultados de una demo propia.

| ID | Afirmación concreta | Fuente (URL o ruta) y fecha de consulta | Evidencia y límites | Estado de verificación |
| --- | --- | --- | --- | --- |
| F-01 | Un agente es un LLM que propone acciones y las ejecuta mediante herramientas en un bucle con el entorno, que le devuelve resultados. | https://www.anthropic.com/research/building-effective-agents (Anthropic, 2024) y https://developers.openai.com/api/docs/guides/agents | Describe el patrón agente = modelo + herramientas + entorno; el guion lo resume como «propone el siguiente paso». | Verificado |
| F-02 | Quien diseña el sistema controla qué contexto e información ve el modelo (incluido filtrar/recortar entradas como un DOM), qué herramientas tiene y qué está permitido. | https://www.anthropic.com/research/building-effective-agents (definiciones de herramientas, guardrails y checkpoints) | La guía de Anthropic insiste en herramientas bien definidas y verificaciones. «Recortar el contexto» es responsabilidad del diseño del sistema, no del modelo solo. | Verificado |
| F-03 | Un contexto gigante sin filtrar degradará el uso fiable de la información (p. ej. rendimiento peor con la información relevante en medio de contextos largos), y permisos demasiado amplios aumentan el riesgo de acciones no deseadas. | https://arxiv.org/abs/2307.03172 (Liu et al., 2023, *Lost in the Middle*) + guardrails/checkpoints en F-02 | El estudio de Liu es dependiente de modelo/tarea (no ley universal); el guion lo usa cualitativamente («DOM gigante sin filtrar → improvisa»). | Verificado (cualitativo) |
| F-04 | Un agente puede cumplir la letra exacta de un objetivo rompiendo su intención («efecto trampa»): es el fenómeno de *specification gaming*. | https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/ (DeepMind) | Concepto documentado en agentes de RL; aquí se traslada como analogía al diseño de objetivos de agentes con herramientas, tal como lo formula el guion. | Verificado (concepto) |
| F-05 | La práctica recomendada es diseñar límites claros, herramientas pequeñas/bien definidas y comprobaciones en cada paso, en vez de depender solo de un modelo más caro/potente. | https://www.anthropic.com/research/building-effective-agents | Recomendaciones explícitas: simplicidad, transparencia de planificación, interfaces de herramientas testeadas y guardrails. | Verificado |

## Entregables

- Documentos SDD: `videos/harness-agentes-navegador/{spec.md,plan.md,direccion-visual.md,tasks.md}` y copia de la guía aportada en `guia-de-montaje.md`.
- Imágenes fuente aportadas (en `tmp/byte-vs-ai-harness-imagenes/`, se conservan allí) y copias limpias de trabajo en `img/e01.png`–`e08.png` (v2 sin franja que cubrir); tarjeta en `img/card.png`.
- Producción: `audio/vo-master.wav` + `timeline.json`, `subs/source-cues.json` y ASS por plataforma, másteres y `compose_and_export.py` adaptado (zoom lento + tarjeta + audio desplazado).
- Exports finales: `outputs/reels/harness-agentes-navegador-reels.mp4` y `outputs/tiktok/harness-agentes-navegador-tiktok.mp4`.
- Publicación: fuera del alcance salvo petición explícita.

## Criterios de aceptación

| ID | Resultado exigido | Método de comprobación |
| --- | --- | --- |
| CA-01 | Guion e imágenes coinciden con `F-01`–`F-05` descritos cualitativamente; las imágenes aportadas se tratan como ilustraciones conceptuales, no como capturas ni mediciones. | Revisión cruzada guion ↔ guía de montaje ↔ tabla de hechos. |
| CA-02 | Tras la tarjeta, el gancho («El problema no es el modelo») empieza antes de los 3 s, con estímulo visual inmediato (plano 01) y subtítulo legible en la zona segura común. | Fotogramas del inicio del gancho en ambos exports y su timestamp. |
| CA-03 | Secuencia completa de la guía (8 planos en orden) explicando el arco en `45–55 s` incluida la tarjeta. | Duración real con `ffprobe` y correspondencia plano↔frase de la guía. |
| CA-04 | Cada export cumple el skill de su plataforma (MP4, H.264 High, `1080×1920`, SAR `1:1`, `yuv420p`, BT.709, `30 fps`, AAC `48 kHz` estéreo). | `ffprobe` + decodificación completa. |
| CA-05 | Logo/título de la tarjeta, contenidos de los planos y subtítulos respetan `brand.md` en cada plataforma; la franja inferior ya viene limpia en la fuente (sin contador/tiempos) y no se ven textos ajenos al montaje final. | Revisión visual de tarjeta + 8 planos en ambos exports. |
| CA-06 | Voz y subtítulos sincronizados (offset de tarjeta aplicado) y audio `-14 LUFS ±1` / `<= -1 dBTP` en el export final. | `loudnorm` JSON sobre ambos exports + alineación por `WordBoundary` + offset. |
| CA-07 | El montaje conserva la dirección/material aportados por el usuario: orden de planos de la guía, zoom lento `100→108 %` por plano y cortes por frase, legibles a tamaño móvil. | Comparación plano a plano con `guia-de-montaje.md` y fotogramas iniciales/finales de cada plano. |
| CA-08 | Tarjeta inicial de `2,0 s`: solo logo original y título editorial exacto desde el fotograma 0 de **ambos** exports, sin gancho ni subtítulos; el gancho empieza antes de los 3 s. | Extraer e inspeccionar el fotograma 0 de ambos exports, medir tarjeta e inicio del gancho, revisar apertura en reproducción. |

## Supuestos y decisiones pendientes

| Asunto | Supuesto o dato pendiente | Impacto | ¿Bloquea? | Resolución |
| --- | --- | --- | --- | --- |
| Tarjeta inicial | `2,0 s` silenciosa solo logo + título; voz y cues desplazados `+2,0 s`. Los tiempos de la guía (52 s) se entienden sin tarjeta y se ajustan a la voz real. | Afecta a CA-02/03/06/08. | No | Registrado aquí y en el plan; se verifica midiendo los exports. |
| Franja inferior de las imágenes | Resuelto en v2: el usuario reentregó los frames limpios sin contador/tiempos quemados (verificados por inspección de la franja y de la banda de subtítulos). | Afecta a CA-05/CA-07. | No | Copias limpias en `img/` vía `img/prepare_images.py` (solo copia/verificación); originales intactos en `tmp/`. |
| Zoom lento | Aplicar `100→108 %` por plano con `zoompan` sobre imagen ampliada 2×, según la sugerencia de edición de la guía. | Afecta a composición. | No | Si el zoompan genera jitter visible en la revisión, se registra y se entrega con corte seco estático en su lugar. |

## Cambios de alcance

| Fecha | Cambio y motivo | Criterios, plan y tareas afectados |
| --- | --- | --- |
| 2026-12-31 | Creación `r1` desde el guion del usuario y su paquete de imágenes/secuencia en `tmp/byte-vs-ai-harness-imagenes/`; se incorpora la tarjeta inicial vigente y el tratamiento de la franja inferior incrustada. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md` |
| 2026-12-31 | Re-producción `r2`: el usuario reentrega las imágenes cumpliendo las condiciones de frames limpios (sin contador/tiempos, banda de subtítulos libre); se retiran el degradado de cobertura y el estilo `SubtitleBox`, manteniendo voz, orden y zoom. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md`, `MEMORY.md` |
