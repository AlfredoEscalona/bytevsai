# Especificación — fin-del-transformer-puro

- Estado del vídeo: producido (tarjeta inicial y exports generados y validados el 2026-12-30, con fotograma 0 y gancho < 3 s verificados en ambos; pendiente solo escucha humana y prueba en apps reales antes de publicar)
- Fecha y revisión: 2026-12-30 · r1
- Petición y alcance autorizado: producir el vídeo «¿El fin del Transformer puro?» a partir del guion aportado por el usuario, con el proceso SDD vigente —incluida la **tarjeta inicial dedicada solo a logo + título** antes del gancho—. Publicación no autorizada.
- **Título editorial exacto (tarjeta inicial, fotograma 0): ¿El fin del Transformer puro?**
- Tema y objetivo observable: responder a la resaca del vídeo de 2017 (el coste cuadrático de la atención) explicando por qué existen la atención dispersa/por ventanas y las arquitecturas subcuadráticas, qué problema resuelven, y por qué el Transformer clásico sigue mandando en muchos casos (hardware optimizado y recuperación de detalles exactos), cerrando con el híbrido como ganador práctico.
- Audiencia y conocimiento previo: público que ya vio el vídeo del Transformer (2017) o conoce qué es la atención; sin necesidad de álgebra avanzada.
- Mensaje principal: no es un entierro, es una evolución por tramos: lo híbrido gana más que el reemplazo total.
- Duración objetivo y tolerancia: `45–55 s` **incluida** la tarjeta inicial (`2,0 s`). Guion de `159` palabras; ritmo TTS `+20%` (mismo criterio que MoE) para caber sin cortar frases; se verifica con el audio real.
- Idioma, voz y audio: español, TTS `edge-tts` `es-ES-AlvaroNeural` `+20%`, sin música; `-14 LUFS ±1`, `<= -1 dBTP` en el export (mezcla TP `-1,6`). La tarjeta inicial es silenciosa; la voz empieza al terminar la tarjeta.
- Incluido: guion del usuario en 5 escenas `E-01`–`E-05`, hechos `F-01`–`F-06`, tarjeta inicial logo+título (CA-08), gráficos vectoriales exactos con la dirección aprobada en MoE, subtítulos por fuente común, másteres y exports validados.
- Fuera de alcance: publicación, benchmarks propios, cifras de proveedores concretas, presentar esquemas ilustrativos como mediciones, y rediseñar los vídeos ya producidos con el criterio anterior de apertura.

## Hechos y fuentes

Consultadas el 2026-12-30 (URLs comprobadas vivas por HTTP directo, 200 OK).

| ID | Afirmación concreta | Fuente (URL o ruta) y fecha de consulta | Evidencia y límites | Estado de verificación |
| --- | --- | --- | --- | --- |
| F-01 | La atención estándar compara cada token con todos: coste por capa `O(n²·d)`. | https://arxiv.org/abs/1706.05509 — misma base que `F-03` de `origen-ia-transformer` | Definición de self-attention densa; es el cuello de botella que plantea el gancho. | Verificado |
| F-02 | La atención dispersa/por ventanas (Longformer, BigBird) evita mirar todo el contexto a la vez: atiende a vecinos cercanos (ventana deslizante) y a unos pocos tokens globales/anclajes, con coste creciente de forma mucho más suave que `n²` en contextos largos. | https://arxiv.org/abs/2004.0515 y https://arxiv.org/abs/2007.14062 | Longformer (Beltagy et al., 2020) y BigBird (Zaheer et al., 2020). La matriz de `E-02` es un esquema ilustrativo (franjas + anclajes), no la matriz de un modelo concreto. | Verificado |
| F-03 | Los modelos de espacio de estados (SSM) y en particular Mamba procesan secuencias con coste subcuadrático y memoria de inferencia constante respecto a la longitud (resumen recurrente de la secuencia), pensados para contextos largos y streaming. | https://arxiv.org/abs/2312.00752 (Gu & Dao, 2023) | Mamba: selective SSM con escalado casi lineal. «Cercano a lo lineal» del guion es una descripción cualitativa correcta; la curva de `E-03` se rotula ilustrativa. | Verificado |
| F-04 | Existen arquitecturas híbridas que combinan capas de atención con capas recurrentes/SSM (p. ej. Jamba) para quedarse con lo mejor de ambos mundos. | https://arxiv.org/abs/2403.19887 (Lieber et al., 2024) | Jamba mezcla Transformer, MoE y Mamba. El guion afirma la tendencia («gana lo híbrido»), no un benchmark concreto. | Verificado |
| F-05 | La atención exacta sobre GPU está hiperoptimizada en la práctica: FlashAttention la reescribe consciente de la jerarquía de memoria y la acelera sin aproximaciones. | https://arxiv.org/abs/2205.14135 (Dao et al., 2022) | Respalda «su hardware está hiperoptimizado» como ventaja práctica del Transformer clásico en el ecosistema actual. | Verificado |
| F-06 | Recuperar detalles exactos en medio de contextos largos es una capacidad específica y frágil: ciertos «retrieval heads» copian información exacta de posiciones lejanas, y quitarlos degrada esa recuperación. | https://arxiv.org/abs/2404.15945 (Wu et al., 2024) | Base para «recuperar detalles exactos en medio del texto es difícil de igualar». No afirma que ningún modelo subcuadrático lo logre nunca; el guion lo formula como ventaja comparativa actual. | Verificado |

## Entregables

- Documentos SDD: `videos/fin-del-transformer-puro/{spec.md,plan.md,direccion-visual.md,tasks.md}`.
- Tarjeta inicial: `img/card.png` (logo original + título exacto, sin voz ni subtítulos).
- Producción: `audio/vo-master.wav` + `timeline.json`, `img/e01.png`–`e05.png`, `subs/source-cues.json` y ASS por plataforma, másteres y `compose_and_export.py` adaptado (tarjeta + audio desplazado).
- Exports finales: `outputs/reels/fin-del-transformer-puro-reels.mp4` y `outputs/tiktok/fin-del-transformer-puro-tiktok.mp4`.
- Publicación: fuera del alcance salvo petición explícita.

## Criterios de aceptación

| ID | Resultado exigido | Método de comprobación |
| --- | --- | --- |
| CA-01 | Guion y gráficos coinciden con `F-01`–`F-06`; matriz y curva de coste son esquemas ilustrativos rotulados, sin cifras ni curvas de medición inventadas. | Revisión cruzada guion ↔ gráficos ↔ tabla de hechos. |
| CA-02 | Tras la tarjeta inicial, el gancho (pregunta + `O(n²)` tachado a medias) empieza antes de los 3 s, con estímulo visual inmediato y titular legible en la zona segura común. | Fotogramas del inicio del gancho en ambos exports y su timestamp. |
| CA-03 | Arco completo (cuello `O(n²)` → dispersa → subcuadrática → ventaja del clásico → híbrido → remate) en `45–55 s` incluida la tarjeta. | Duración real con `ffprobe` (tarjeta + voz). |
| CA-04 | Cada export cumple el skill de su plataforma (MP4, H.264 High, `1080×1920`, SAR `1:1`, `yuv420p`, BT.709, `30 fps`, AAC `48 kHz` estéreo). | `ffprobe` + decodificación completa. |
| CA-05 | Textos y elementos clave respetan `brand.md` y la identidad vigente en cada plataforma. | Revisión visual por escena y plataforma; apps reales anotadas aparte. |
| CA-06 | Voz y subtítulos sincronizados (con el desplazamiento de la tarjeta aplicado) y audio `-14 LUFS ±1` / `<= -1 dBTP` en el export final. | `loudnorm` JSON sobre ambos exports + alineación por `WordBoundary` + offset de tarjeta. |
| CA-07 | Las escenas finales conservan la dirección visual aprobada reutilizada (vectorial exacta de MoE): coherencia, legibilidad móvil, artefactos y etiquetas. | Comparación con las muestras aprobadas de MoE y revisión de fotogramas finales. |
| CA-08 | Tarjeta inicial de `2,0 s`: solo logo original y título editorial exacto, completos y legibles desde el fotograma 0 de **ambos** exports, sin gancho ni subtítulos; el gancho empieza antes de los 3 s. | Extraer e inspeccionar el fotograma 0 de ambos exports, medir la tarjeta y el inicio del gancho, revisar la apertura en reproducción. |

## Supuestos y decisiones pendientes

| Asunto | Supuesto o dato pendiente | Impacto | ¿Bloquea? | Resolución |
| --- | --- | --- | --- | --- |
| Tarjeta inicial | Duración fijada en `2,0 s` (dentro del orientativo `1,5–2,5 s` de `brand.md`), silenciosa y sin subtítulos; la voz se desplaza `+2,0 s` y los cues ASS llevan el mismo offset. | Afecta a composición, CA-02/03/06/08. | No | Registrado aquí y en el plan; se verifica midiendo la tarjeta en los exports. |
| Dirección visual | Se reutiliza la dirección vectorial aprobada por el usuario en MoE (2026-12-30) por ser la misma técnica y alcance (diagramas exactos); no se piden muestras nuevas. | Afecta a T-02/T-03. | No | Referencia y decisión registradas en `direccion-visual.md`. |
| Ritmo de voz | `+20%` para cumplir `45–55 s` incluyendo la tarjeta, sin cortar el guion. | Afecta a CA-03. | No | Verificar con el audio real; si excede, ajustar ritmo y registrar. |

## Cambios de alcance

| Fecha | Cambio y motivo | Criterios, plan y tareas afectados |
| --- | --- | --- |
| 2026-12-30 | Creación `r1` desde el guion del usuario, con la tarjeta inicial dedicada (criterio vigente de `brand.md`) y la dirección vectorial aprobada en MoE reutilizada. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md` |
