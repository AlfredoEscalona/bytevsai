# Especificación — prompting-vs-rag

- Estado del vídeo: producido (tarjeta, montaje por tramos y exports generados y validados el 2026-12-31, con fotograma 0 y gancho < 3 s verificados en ambos; pendiente solo escucha humana y prueba en apps reales antes de publicar)
- Fecha y revisión: 2026-12-31 · r1
- Petición y alcance autorizado: producir «Prompting vs. RAG» con el guion del usuario y las imágenes de `tmp/prompting_vs_rag/` (guía de montaje incluida), siguiendo el proceso SDD (tarjeta inicial dedicada). Por instrucción expresa del usuario no se han tomado decisiones sin consultarle ante dudas: orden de imágenes, movimientos y estilo de subtítulos quedaron aprobados por él antes de producir. Publicación no autorizada.
- **Título editorial exacto (tarjeta inicial, fotograma 0): Prompting vs. RAG**
- Tema y objetivo observable: explicar cuándo basta ajustar el prompt y cuándo toca meter RAG (recuperación de información) para no quemar presupuesto ni complejidad, cerrando con la escalera de coste: primero pide bien; luego recupera; solo al final entrena.
- Audiencia y conocimiento previo: público que usa IA para trabajo/empresa y confunde prompting, RAG y fine-tuning.
- Mensaje principal: si el conocimiento cabe en unas líneas y cambia poco, prompt; si hay manuales, precios vivos o cientos de PDFs, RAG; fine-tuning al final y no para memorizar datos.
- Duración objetivo y tolerancia: `45–55 s` incluida la tarjeta inicial de `2,0 s`. La guía estima ~50 s sin tarjeta; los tiempos reales manda la voz (ritmo TTS `+16%`, sin cortar el guion).
- Idioma, voz y audio: español, TTS `edge-tts` `es-ES-AlvaroNeural` `+16%`, sin música; `-14 LUFS ±1`, `<= -1 dBTP` en el export (mezcla TP `-1,6`). Tarjeta silenciosa; voz desplazada `+2,0 s`; cola final de `1,5 s` sobre el plano de cierre (logo legible) tras la última frase.
- Incluido: tarjeta inicial (CA-08), los 4 planos aportados en el orden de la guía verificado por contenido (01 portada → 02 comparativa → 03 matriz → 04 orden correcto), movimientos por tramo según la guía aprobados por el usuario (zoom al bloque rojo, paneo, zoom por columna, cierre limpio), subtítulos `SubtitleBox` con offset de tarjeta, másteres y exports validados.
- Fuera de alcance: publicación, usar el `.zip` (descartado por el usuario a favor del directorio `tmp/prompting_vs_rag/`), regenerar las ilustraciones aportadas, y presentarlas como capturas o mediciones de un sistema concreto.

## Hechos y fuentes

Consultadas el 2026-12-31 (URLs comprobadas vivas por HTTP directo, 200 OK).

| ID | Afirmación concreta | Fuente (URL o ruta) y fecha de consulta | Evidencia y límites | Estado de verificación |
| --- | --- | --- | --- | --- |
| F-01 | El prompting (instrucciones en el prompt del sistema/usuario) controla formato, tono y reglas fijas de la respuesta sin cambiar los pesos del modelo. | https://developers.openai.com/api/docs/guides/prompt-engineering | Guía oficial de OpenAI: el prompt da instrucción, contexto y ejemplos; es la vía más simple/barata para comportamiento. | Verificado |
| F-02 | RAG combina conocimiento paramétrico con recuperación en documentos: se buscan fragmentos relevantes y se pegan en el contexto antes de generar. | https://arxiv.org/abs/2005.11401 (Lewis et al., 2020) | Paper fundacional de RAG. El guion lo resume como «buscar primero… y pegar solo los fragmentos relevantes». | Verificado |
| F-03 | Si el conocimiento es pequeño y estable, basta el prompt; si hay muchos documentos o datos que cambian (manuales, precios vivos, cientos de PDFs), conviene recuperar en vez de meterlo todo en la instrucción. | Consecuencia de `F-01`/`F-02` y del límite de contexto: el prompt no escala a corpus grandes ni cambiante sin reescribirse | Criterio de ingeniería cualitativo del guion; sin cifras de coste concretas. | Verificado (cualitativo) |
| F-04 | Forzar fine-tuning para meter datos que cambian cada semana es un error caro: el fine-tune adapta comportamiento/estilo, no sirve como base de conocimiento actualizable; para datos cambiantes conviene recuperarlos. | https://developers.openai.com/api/docs/guides/fine-tuning (best practices) y `F-02` | La guía de OpenAI recomienda fine-tuning cuando el prompt no basta para comportamiento/formato; el conocimiento vivo se aporta por contexto/RAG. | Verificado (cualitativo) |
| F-05 | Orden de coste/complejidad creciente: primero prompt, luego RAG, y solo al final fine-tuning. | Consecuencia de `F-01`–`F-04` (prompt: sin infraestructura; RAG: retrieval + índice; fine-tune: entrenamiento y mantenimiento) | Escalera del guion («primero pide bien; luego recupera; solo al final entrena»), sin cantidades de precio. | Verificado (cualitativo) |

## Entregables

- Documentos SDD: `videos/prompting-vs-rag/{spec.md,plan.md,direccion-visual.md,tasks.md}` y copia de la guía aportada en `guia-de-montaje.md`.
- Imágenes fuente en `tmp/prompting_vs_rag/` (intactas; el `.zip` homónimo quedó descartado por instrucción del usuario) y copias de trabajo verticales en `img/e01.png`–`e04.png`; tarjeta en `img/card.png`.
- Producción: `audio/vo-master.wav` + `timeline.json`, `subs/source-cues.json` y ASS por plataforma, másteres y `compose_and_export.py` adaptado (movimientos por tramo + tarjeta + cola final).
- Exports finales: `outputs/reels/prompting-vs-rag-reels.mp4` y `outputs/tiktok/prompting-vs-rag-tiktok.mp4`.
- Publicación: fuera del alcance salvo petición explícita.

## Criterios de aceptación

| ID | Resultado exigido | Método de comprobación |
| --- | --- | --- |
| CA-01 | Guion y planos coinciden con `F-01`–`F-05` descritos cualitativamente; las imágenes aportadas se tratan como ilustraciones conceptuales, no como capturas ni mediciones. | Revisión cruzada guion ↔ guía ↔ tabla de hechos. |
| CA-02 | Tras la tarjeta, el gancho (plano 01, prompt que «alucina datos») empieza en `t=2,0 s` (< 3 s) con subtítulo legible. | Fotogramas del inicio del gancho en ambos exports. |
| CA-03 | Los 4 tramos de la guía explican el arco completo en `45–55 s` incluida la tarjeta (y la cola final de lectura). | Duración real con `ffprobe` y correspondencia plano↔frase. |
| CA-04 | Cada export cumple el skill de su plataforma (MP4, H.264 High, `1080×1920`, SAR `1:1`, `yuv420p`, BT.709, `30 fps`, AAC `48 kHz` estéreo). | `ffprobe` + decodificación completa. |
| CA-05 | Contenidos y subtítulos respetan `brand.md` en cada plataforma; subtítulos en caja opaca legibles sobre los frames que llegan a la banda inferior. | Revisión visual de tarjeta + 4 planos en ambos exports. |
| CA-06 | Voz y subtítulos sincronizados (offset de tarjeta) y audio `-14 LUFS ±1` / `<= -1 dBTP` en el export final, incluida la cola silenciosa. | `loudnorm` JSON en ambos exports + alineación por `WordBoundary` + offset. |
| CA-07 | El montaje sigue la guía aprobada por el usuario: orden por contenido verificado (01→02→03→04 del directorio), movimientos por tramo (zoom al bloque rojo, paneo, zoom por columna) y cierre limpio con cola de lectura. | Comparación plano a plano con `guia-de-montaje.md` y fotogramas inicial/final de cada plano. |
| CA-08 | Tarjeta inicial de `2,0 s`: solo logo original y título editorial exacto desde el fotograma 0 de **ambos** exports, sin gancho ni subtítulos; el gancho empieza antes de los 3 s. | Extraer e inspeccionar el fotograma 0 de ambos exports, medir tarjeta e inicio del gancho, revisar apertura en reproducción. |

## Supuestos y decisiones pendientes

| Asunto | Supuesto o dato pendiente | Impacto | ¿Bloquea? | Resolución |
| --- | --- | --- | --- | --- |
| Orden de imágenes | Verificado por títulos en `tmp/prompting_vs_rag/`: 01 portada, 02 comparativa, 03 matriz, 04 orden correcto — coincide con la guía. El `.zip` traía los contenidos rotados y quedó descartado por instrucción del usuario. | Afecta a CA-07. | No | Se usa el directorio; registrado en `direccion-visual.md`. |
| Movimientos por plano | Aprobados por el usuario «según la guía»: zoom `1.00→1.05` al bloque rojo (E-01), paneo izquierda→derecha (E-02), zoom `1.00→1.04` por columna (E-03) y entrada limpia con cola de lectura (E-04). Con zoom del 4 % el desplazamiento entre columnas es necesariamente sutil (la ventana visible apenas se desplaza). | Afecta a composición. | No | Implementado con `zoompan` por plano; la limitación del paneo en E-03 se registra en la validación. |
| Estilo de subtítulos | `SubtitleBox` (caja opaca), aprobado por el usuario, porque los frames 01/04 llegan a la banda inferior. | Afecta a CA-05/CA-06. | No | Aplicado en `subs/build_subs.py`. |

## Cambios de alcance

| Fecha | Cambio y motivo | Criterios, plan y tareas afectados |
| --- | --- | --- |
| 2026-12-31 | Creación `r1` desde el guion del usuario y su paquete en `tmp/prompting_vs_rag/`. Tras revisar el `.zip` y detectar contenidos rotados respecto a la guía, el usuario ordenó verificar el directorio (correcto) y aprobó movimientos de la guía y `SubtitleBox` antes de producir. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md` |
