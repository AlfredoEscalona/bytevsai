# Especificación — ventana-contexto-memoria

- Revisión: r1 · 2026-12-30.
- Estado: en producción (exports producidos y validados técnicamente; pendiente escucha humana y prueba en apps para cierre completo).
- Alcance autorizado: producir Reels/TikTok con el guion aportado; no publicar.
- Título editorial exacto: **Ventana de contexto vs. memoria**.
- Objetivo: distinguir contexto de una llamada, persistencia externa y recuperación selectiva.
- Audiencia: público interesado en IA; no requiere conocer APIs.
- Duración objetivo: 45–55 s; medir voz antes de cerrar montaje. Si no cabe con dicción clara, informar y acordar ajuste, no cortar frases silenciosamente.
- Voz: español, misma voz sintética del proyecto, sin música por defecto.
- Guion: [original del usuario](guion-original.md), 145 palabras. Preservado; matices editoriales explícitos en pantalla.
- Entregables: `outputs/reels/ventana-contexto-memoria-reels.mp4` y `outputs/tiktok/ventana-contexto-memoria-tiktok.mp4`, documentos SDD, voz, subtítulos y evidencias.

## Hechos y fuentes

Consulta: 2026-12-30. Son explicaciones conceptuales, no resultados de una demo ni benchmarks propios.

| ID | Afirmación verificada | Fuente | Límite y tratamiento editorial |
| --- | --- | --- | --- |
| F-01 | Las llamadas de generación independientes no mantienen por sí solas el historial. La aplicación puede suministrarlo o usar un servicio de estado. | [OpenAI: estado](https://developers.openai.com/api/docs/guides/conversation-state) | No significa que todo chat carezca de memoria ni que siempre se use un resumen. E-01: «La app reenvía historial o resumen». |
| F-02 | La ventana tiene un presupuesto de tokens que incluye entrada y salida, y razonamiento en modelos aplicables. | [OpenAI: estado](https://developers.openai.com/api/docs/guides/conversation-state) | Mesa/RAM es analogía, no equivalencia de hardware. E-02: «Analogía · contexto limitado por tokens». |
| F-03 | La memoria externa permite recuperar fragmentos relevantes de datos persistidos. | [OpenAI: retrieval](https://developers.openai.com/api/docs/guides/retrieval), [RAG, Lewis et al.](https://arxiv.org/abs/2005.11401) | Aquí «memoria» significa almacenamiento externo de la aplicación, no conocimiento en pesos. Recuperar no garantiza relevancia ni exactitud. |
| F-04 | El estudio Lost in the Middle observó peor rendimiento al situar información relevante en el medio de contextos largos. | [Liu et al., 2023](https://arxiv.org/abs/2307.03172) | Resultado dependiente de modelos y tareas, no ley de todos los modelos actuales. E-03: «Puede fallar · depende del modelo y la tarea». No inventar una curva numérica. |
| F-05 | El contexto consume tokens; el impacto en coste depende del modelo y de la caché. | [OpenAI: estado](https://developers.openai.com/api/docs/guides/conversation-state) | No mostrar precios ni prometer un aumento proporcional. «Atención se diluye» se trata como metáfora de uso menos fiable, no una medición de pesos de atención. |

## Dirección visual

«Mesa de trabajo / archivo»: ilustración tridimensional editorial con materiales físicos, luz cian y ámbar y espacio negativo. Tipografías y paleta existentes; evitar tarjetas HTML como base visual. Imágenes generadas conceptuales, no capturas de software. Logo original superpuesto y textos exactos como capas independientes.

## Criterios de aceptación

| ID | Resultado | Comprobación |
| --- | --- | --- |
| CA-01 | Guion fiel al aportado y matices F-01–F-05 visibles sin afirmaciones universales falsas. | Comparar guion, voz y rótulos con fuentes. |
| CA-02 | Gancho visual y verbal en 0–3 s, sin intro previa. | Inspeccionar apertura y reproducir. |
| CA-03 | Duración de 45–55 s con voz inteligible. | Medición más escucha. |
| CA-04 | Dos exports separados, 1080×1920, H.264 High/BT.709, 30 fps, AAC 48 kHz estéreo según skills. | ffprobe y decodificación completa. |
| CA-05 | Textos y elementos clave dentro de zonas de brand.md. | Revisar cada escena; anotar prueba en apps pendiente. |
| CA-06 | Subtítulos sincronizados; audio -14 LUFS ±1 y pico ≤ -1 dBTP en ambos exports. | Timeline, escucha y medición final. |
| CA-07 | Muestras visuales revisadas por usuario o elección delegada; montaje coherente con la dirección elegida. | Decisión en direccion-visual.md y comparación de fotogramas. |
| CA-08 | Fotograma 0 muestra logo original y título editorial exacto, legibles en zona segura común. | Extraer frame 0 de ambos exports y revisar tiempo de lectura. |

## Supuestos y decisiones

- Mantener la voz previa `es-ES-AlvaroNeural` a +12% inicialmente; cambiar ritmo solo si la duración lo exige y sigue siendo inteligible.
- Logo y título visibles al menos los primeros 4 s; una portada externa no sustituye este requisito.
- Notas opcionales de corte a cámara se adaptan a ilustraciones: formato sin salir en cámara.
- El usuario autorizó continuar con las muestras v1 y enviar el guion a speech.platform.bing.com mediante «procede» el 2026-12-30. Voz medida: 50,390 s, -14,04 LUFS y -1,60 dBTP.
