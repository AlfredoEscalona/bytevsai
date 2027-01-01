# Especificación — cuando-compensa-fine-tuning

- Estado del vídeo: producido (tarjeta, montaje por tramos y exports generados y validados el 2027-01-01, con fotograma 0 y gancho < 3 s verificados en ambos; pendiente solo escucha humana y prueba en apps reales antes de publicar)
- Fecha y revisión: 2027-01-01 · r1
- Petición y alcance autorizado: producir «Cuándo compensa fine-tuning frente a RAG / prompting» con el guion del usuario y sus imágenes `tmp/1.jpeg`–`4.jpeg`, con el proceso SDD vigente (tarjeta inicial dedicada). Por instrucción expresa del usuario no se tomaron decisiones sin consultarle: reparto voz↔imagen, ritmo mínimo por plano, título de tarjeta, movimientos y estilo de subtítulos quedaron aprobados por él antes de producir. Publicación no autorizada.
- **Título editorial exacto (tarjeta inicial, fotograma 0): Cuándo compensa fine-tuning frente a RAG / prompting**
- Tema y objetivo observable: aclarar para qué sirve de verdad el fine-tuning (comportamiento, formato y tareas repetitivas) y por qué usarlo para «memorizar datos» que cambian suele salir caro, frente a prompting (encargo) y RAG (hechos vivos).
- Audiencia y conocimiento previo: público que usa IA aplicada y confunde prompting, RAG y fine-tuning; continuación de la serie iniciada con «Prompting vs. RAG».
- Mensaje principal: entrena la forma, no el archivo; si el problema es falta de información, no reentrenes: recupera.
- Duración objetivo y tolerancia: `45–55 s` incluida la tarjeta inicial de `2,0 s`. Ritmo pedido por el usuario: **mínimo ~8 s por plano** (pausas sobre la misma imagen para reflexionar) — implementado con `MIN_SCENE_DUR=8.0` en la mezcla y ritmo TTS `+10%` (se verifica el total real y se ajusta solo el ritmo técnico si hiciera falta).
- Idioma, voz y audio: español, TTS `edge-tts` `es-ES-AlvaroNeural` `+10%`, sin música; `-14 LUFS ±1`, `<= -1 dBTP` en el export (mezcla TP `-1,6`). Tarjeta silenciosa; voz desplazada `+2,0 s`.
- Incluido: tarjeta inicial (CA-08), los 4 planos aportados en orden `1→2→3→4` con los movimientos aprobados de la guía del usuario (zoom al bloque de aviso, corte seco + destaque por columnas, zoom con énfasis en el aviso de reentrenamiento/deriva, cierre limpio), reparto aprobado (imagen 3 = «cuándo compensa» + «no reentrenes: recupera»; imagen 4 = remate), subtítulos `SubtitleBox` con offset, másteres y exports validados.
- Fuera de alcance: publicación, regenerar las ilustraciones aportadas, presentarlas como capturas o mediciones, y benchmarks/cifras de proveedores concretos.

## Hechos y fuentes

Consultadas el 2027-01-01 (URLs comprobadas vivas por HTTP directo, 200 OK; las dos primeras ya verificadas en el vídeo anterior de la serie).

| ID | Afirmación concreta | Fuente (URL o ruta) y fecha de consulta | Evidencia y límites | Estado de verificación |
| --- | --- | --- | --- | --- |
| F-01 | El prompting define el encargo: instrucción, formato, tono y reglas de salida, sin cambiar los pesos del modelo. | https://developers.openai.com/api/docs/guides/prompt-engineering | Guía oficial de OpenAI. | Verificado |
| F-02 | El RAG aporta hechos vivos: recupera fragmentos relevantes de tus documentos y los pega en el contexto antes de generar. | https://arxiv.org/abs/2005.11401 (Lewis et al., 2020) | Paper fundacional de RAG; resume el flujo buscar→contexto→generar. | Verificado |
| F-03 | El fine-tuning ajusta cómo responde el modelo (tono, formato estricto, estilo/comportamiento), útil cuando el prompting con ejemplos no basta para un comportamiento consistente. | https://developers.openai.com/api/docs/guides/fine-tuning (best practices) | La guía lo recomienda para comportamiento/formato consistente más allá de lo que da el prompt. | Verificado |
| F-04 | Usar fine-tuning como base de datos (precios, políticas o PDFs que cambian cada semana) quema dinero y no evita alucinaciones por desactualización: cada cambio exigiría reentrenar. | Consecuencia de `F-02`/`F-03`: el conocimiento cambiante vive fuera de los pesos, en el corpus recuperable | Criterio de ingeniería cualitativo del guion; sin cifras concretas. | Verificado (cualitativo) |
| F-05 | El fine-tuning compensa de verdad con miles de casos reales, volumen alto de llamadas y necesidad de un modelo especializado más rápido o barato en inferencia. | https://developers.openai.com/api/docs/guides/fine-tuning (casos de uso: tareas consistentes a escala con modelos más pequeños) | La guía lo plantea para tareas repetitivas/consistentes donde un modelo afinado reduce latencia/coste. Sin umbrales numéricos inventados. | Verificado (cualitativo) |

## Entregables

- Documentos SDD: `videos/cuando-compensa-fine-tuning/{spec.md,plan.md,direccion-visual.md,tasks.md}`.
- Imágenes fuente en `tmp/1.jpeg`–`4.jpeg` (intactas) y copias de trabajo verticales en `img/e01.png`–`e04.png`; tarjeta en `img/card.png`.
- Producción: `audio/vo-master.wav` + `timeline.json`, `subs/source-cues.json` y ASS por plataforma, másteres y `compose_and_export.py` adaptado (movimientos por tramo + tarjeta + audio desplazado).
- Exports finales: `outputs/reels/cuando-compensa-fine-tuning-reels.mp4` y `outputs/tiktok/cuando-compensa-fine-tuning-tiktok.mp4`.
- Publicación: fuera del alcance salvo petición explícita.

## Criterios de aceptación

| ID | Resultado exigido | Método de comprobación |
| --- | --- | --- |
| CA-01 | Guion y planos coinciden con `F-01`–`F-05` descritos cualitativamente; las imágenes aportadas se tratan como ilustraciones conceptuales, no como capturas ni mediciones. | Revisión cruzada guion ↔ planos ↔ tabla de hechos. |
| CA-02 | Tras la tarjeta, el gancho (plano 01: «fine-tuning no es para memorizar») empieza en `t=2,0 s` (< 3 s) con subtítulo legible. | Fotogramas del inicio del gancho en ambos exports. |
| CA-03 | Arco completo en `45–55 s` incluida la tarjeta, con **cada plano visible ≥ ~8 s** para reflexionar (pausas sobre la misma imagen si la frase acaba antes). | Duración real con `ffprobe` + duraciones por plano de `timeline.json`/clips. |
| CA-04 | Cada export cumple el skill de su plataforma (MP4, H.264 High, `1080×1920`, SAR `1:1`, `yuv420p`, BT.709, `30 fps`, AAC `48 kHz` estéreo). | `ffprobe` + decodificación completa. |
| CA-05 | Contenidos y subtítulos (`SubtitleBox`) respetan `brand.md` en cada plataforma y son legibles sobre los frames aportados. | Revisión visual de tarjeta + 4 planos en ambos exports. |
| CA-06 | Voz y subtítulos sincronizados (offset de tarjeta y pausas de mínimo por plano aplicados en la mezcla) y audio `-14 LUFS ±1` / `<= -1 dBTP` en el export final. | `loudnorm` JSON en ambos exports + alineación por `WordBoundary` con offsets. |
| CA-07 | El montaje sigue lo aprobado por el usuario: orden 1→2→3→4, reparto de voz imagen 3 = compensa + no reentrenes / imagen 4 = remate, y movimientos de su guía por tramo. | Comparación plano a plano con lo aprobado (inicio/fin de cada plano). |
| CA-08 | Tarjeta inicial de `2,0 s`: solo logo original y título editorial exacto desde el fotograma 0 de **ambos** exports, sin gancho ni subtítulos; el gancho empieza antes de los 3 s. | Extraer e inspeccionar el fotograma 0 de ambos exports, medir tarjeta e inicio del gancho, revisar apertura en reproducción. |

## Supuestos y decisiones pendientes

| Asunto | Supuesto o dato pendiente | Impacto | ¿Bloquea? | Resolución |
| --- | --- | --- | --- | --- |
| Reparto voz↔imagen | Aprobado por el usuario: imagen 3 lleva «¿Cuándo compensa…?» + «Si el problema es falta de información, no reentrenes: recupera»; imagen 4 solo el remate «Entrena la forma, no el archivo…». | Afecta a segmentación TTS y CA-07. | No | Registrado; segmentación en 4 tramos alineada a las imágenes. |
| Ritmo por plano | Aprobado: mínimo ~8 s por plano con pausas sobre la misma imagen. Implementación: `MIN_SCENE_DUR=8.0` en `assemble_audio.py` (relleno de silencio tras cada frase corta) + ritmo TTS `+10%`; si el total quedara fuera de `45–55 s`, se ajusta solo el ritmo técnico y se registra. | Afecta a CA-03/CA-06. | No | Verificar con el audio real. |
| Movimientos | Aprobados según la guía del usuario: E-01 zoom `1.00→1.06` hacia el aviso; E-02 corte seco + destaque primero columna fine-tuning y luego RAG (paneo); E-03 zoom con énfasis hacia el bloque de reentrenamiento/deriva; E-04 cierre limpio. | Afecta a composición. | No | Implementado con `zoompan` por plano; limitaciones registradas en la validación. |
| Título y subtítulos | Título exacto largo aprobado para la tarjeta; subtítulos `SubtitleBox` aprobados. | Afecta a CA-05/CA-08. | No | Aplicado en tarjeta y `subs/build_subs.py`. |

## Cambios de alcance

| Fecha | Cambio y motivo | Criterios, plan y tareas afectados |
| --- | --- | --- |
| 2027-01-01 | Creación `r1` desde el guion del usuario y sus imágenes `tmp/1.jpeg`–`4.jpeg`, con las decisiones de reparto, ritmo mínimo por plano, título, movimientos y subtítulos aprobadas por él antes de producir. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md` |
