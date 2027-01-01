# Dirección visual — fin-del-transformer-puro

- Fecha y revisión: 2026-12-30 · v1
- Objetivo visual de [spec.md](spec.md): responder si el Transformer tiene sustituto con tres diagramas exactos —matriz de atención que pasa de completa a dispersa, curvas de coste cuadrática/híbrida/lineal y bloques híbridos— más la nueva **tarjeta inicial dedicada solo a logo + título**.
- Estado: elegida por reutilización de una dirección ya aprobada (sin muestras nuevas).
- Dirección reutilizada: la **vectorial SVG exacta aprobada por el usuario el 2026-12-30** en `videos/mixture-of-experts/direccion-visual.md` (muestras `visual/*-muestra-v1.png` de MoE, misma técnica, paleta `#0B0F14`/cian/ámbar/rojo/verde y tipografías). Es la misma técnica y el mismo alcance (diagramas exactos con capas controladas); por la regla vigente de `brand.md` no se repite la revisión de estilo. La generación de imágenes sigue sin estar disponible (saldo vacío, ya registrado en MoE), y aquí el vector es además la técnica adecuada: matrices, curvas y bloques deben ser exactos y legibles.

## Propuesta artística

- Concepto: mundo oscuro de estudio con la red de nodos como hilo conductor (continuidad con MoE), adaptado a tres ideas nuevas: la **matriz** que se vuelve dispersa, las **curvas** de coste y los **bloques** que se combinan.
- Composición: ilustraciones centradas en la banda media con espacio negativo arriba (titulares) y abajo (subtítulos); la tarjeta inicial es un plano propio y limpio: logo grande centrado + título exacto debajo, sin ningún otro elemento.
- Apertura: tarjeta de `2,0 s` solo con `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y «¿El fin del Transformer puro?»; el gancho empieza al terminar la tarjeta, antes de los 3 s. Sin fundido de entrada.
- Movimiento previsto: fades cortos entre clips (pipeline existente), la matriz/curvas/bloques son imágenes fijas con capas exactas; la barra de progreso marca el avance sobre la duración total incluida la tarjeta.
- Patrones que evitar: curvas o barras que aparenten mediciones (se rotulan «ilustrativas», sin valores), tarjetas HTML genéricas como estructura dominante, y texto dentro de arte generado (no hay arte generado: todo es vector + capas).
- Zonas seguras y subtítulos: `brand.md`; la tarjeta respeta la zona segura común y no lleva subtítulos.

## Técnica por escena

| Escena | Qué explica la imagen | Técnica y motivo | Capas de texto/datos exactos | Fuente, recurso o instrucciones de generación | Limitaciones |
| --- | --- | --- | --- | --- | --- |
| Tarjeta inicial | Marca + título del vídeo antes del gancho | Composición con el logo original (archivo de marca) | Logo + título editorial exacto | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png`; render en `img/render_scenes.py` | Sin voz ni subtítulos; duración fijada en 2,0 s |
| E-01 | El coste al cuadrado pasa a estar en duda | Vector SVG/texto exacto (`O(n²)` tachado a medias) | Titular y pregunta del gancho | `img/render_scenes.py` | El tachado es retórico, no un dato |
| E-02 | Dispersa: vecinos + anclajes en vez de todo | Vector SVG (matriz de atención) | Etiquetas `COMPLETA`/`DISPERSA`, «esquema ilustrativo» | `img/render_scenes.py` | Patrón ilustrativo de Longformer/BigBird (`F-02`), no una matriz real |
| E-03 | Subcuadrático ≈ lineal frente a cuadrático | Vector SVG (curvas cualitativas) | Etiquetas `CUADRÁTICA`/`HÍBRIDA`/`LINEAL`, «curvas ilustrativas» | `img/render_scenes.py` | Sin valores numéricos: formas cualitativas (`F-03`) |
| E-04 | Híbrido: atención + estado, sin perder recuperación exacta | Vector SVG (bloques unidos) | Etiquetas `ATENCIÓN`/`ESTADO`/`HÍBRIDO` | `img/render_scenes.py` | Esquema de Jamba y afines (`F-04`); no un benchmark |
| E-05 | Remate con firma | Vector SVG (red) + composición tipográfica | Firma y cierre exactos | `img/render_scenes.py` | — |

## Muestras concretas

No se preparan muestras nuevas: se reutiliza la dirección aprobada en MoE (`videos/mixture-of-experts/visual/*-muestra-v1.png`, aprobada el 2026-12-30). La tarjeta inicial es un plano nuevo y simple (logo + título centrados) que se valida en los exports finales (CA-08) y en su fotograma de render.

## Decisión sobre el estilo

- Muestras presentadas y fecha: las de MoE, presentadas y aprobadas el 2026-12-30 («Aprobar vectorial (Recomendado)»).
- Respuesta del usuario o enlace a aprobación previa: aprobación de la dirección vectorial en `videos/mixture-of-experts/direccion-visual.md`, aplicable aquí por misma técnica y alcance.
- Versión elegida y ajustes solicitados: vectorial SVG exacta; único ajuste nuevo, exigido por `brand.md` vigente: tarjeta inicial dedicada de 2,0 s antes del gancho.
- Si delegó expresamente la elección, registrar la delegación y la decisión del agente: no aplica (aprobación previa del usuario).
- Pendientes que bloquean los gráficos restantes: ninguno.

## Comparación con el resultado

| Escena / export | Fotograma final o instante | Muestra de referencia | Coherencia, legibilidad, exactitud y artefactos | Resultado / corrección |
| --- | --- | --- | --- | --- |
| Tarjeta inicial / ambos exports | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` (t=0) y gancho en `t≈2,5 s` | Muestras v1 de MoE (acabado) | Solo logo + título en el fotograma 0 (sin gancho ni subtítulos); gancho desde `t=2,0 s` con primer subtítulo legible. | Cumple (CA-07/CA-08) |
| E-02 / E-03 | `img/e02.png`, `img/e03.png` inspeccionados | Muestras v1 de MoE (acabado) | Matriz dispersa y curvas de coste legibles, rotuladas ilustrativas; sin artefactos. | Cumple (CA-07) |
| E-04 | Fotograma final `t≈38 s` (Reels) | Muestras v1 de MoE (acabado) | Bloques `ATENCIÓN/ESTADO` completos dentro del lienzo tras corregir el desborde del tercer bloque. | Cumple tras corrección (CA-07) |
