# Dirección visual — mixture-of-experts

- Fecha y revisión: 2026-12-30 · v1 (propuesta con muestras pendientes de revisión)
- Objetivo visual de [spec.md](spec.md): que se entienda al instante la idea «gigante por fuera, solo una parte encendida por token», con el router como «recepcionista» de especialistas y la VRAM como la factura oculta. Logo original + título editorial exacto desde el fotograma 0.
- Estado: elegida por el usuario (2026-12-30)
- Dirección nueva: sí. No se reutiliza la dirección aprobada de `ventana-contexto-memoria` (allí el mundo era mesa/archivo); aquí se propone un mundo de red física coherente con ella en materiales y paleta, pero con concepto y composición propios.
- Limitación registrada (2026-12-30): la generación de imágenes no está disponible sin saldo en OpenCode Console (fallaron `muse-image-2.0`, `seedream-5.5` y `grok-imagine-image-2.0`; detalle en `visual/generacion-v1.json`). Alternativa concreta propuesta, sin rebajar el acabado: **diagramas vectoriales SVG exactos** (red de nodos, router→expertos, rack de memoria) con el texto como capas controladas. Las muestras v1 presentadas usan esta técnica; la ilustración 3D generada queda como alternativa si se recarga el saldo.

## Propuesta artística

- Concepto que conecta las escenas: **un hospital de especialistas en miniatura / una red con la luz encendida solo en unas pocas salas**. El «cerebro gigante» es una estructura física de módulos y nodos en un estudio oscuro; en MoE solo se iluminan 2–3 módulos por token, el resto permanece en sombra pero ocupando espacio (VRAM).
- Referencias visuales: continuidad de materiales del vídeo anterior aprobado (`videos/ventana-contexto-memoria/visual/`, cristal cian + metal cálido ámbar sobre `#0B0F14`); de aquí no se copia la composición (mesa/archivo), solo el acabado lumínico y la paleta de `MEMORY.md`.
- Composición, foco y jerarquía: ilustración central en la banda media (`y ≈ 34–62 %`) con espacio negativo arriba para logo/título/titular y abajo para subtítulos. En `E-01` el foco es la red con pocos nodos ámbar encendidos; en `E-03`, el token entrando por un router/recepción hacia 2–3 especialistas iluminados entre varios apagados; en `E-04`, una estructura de memoria llena (muchos módulos presentes) con un único módulo activo.
- Formas, materiales, iluminación y profundidad: render 3D editorial premium, materiales físicos (metal oscuro, cristal), luz cian de ambiente (`#22D3EE`) y ámbar cálido (`#F59E0B`) solo donde hay actividad. Contraste encendido/apagado = explicación visual del ahorro de cómputo.
- Paleta y tipografías: identidad vigente (`#0B0F14`, cian Tech, ámbar IA, rojo solo para el coste/aviso, verde para el beneficio). `SF Compact Display` para titulares y `Menlo` para etiquetas técnicas. Sin variaciones de marca.
- Movimiento previsto y función narrativa: planos/reencuadres suaves sobre las ilustraciones y encendidos progresivos por capas exactas (token → router → expertos) con FFmpeg; el movimiento sirve para mostrar la selección, no como decoración. En `E-02` el contraste es la misma red con todos los módulos encendidos.
- Patrones que evitar: tarjetas HTML de interfaz como estructura dominante, diagramas de cajas con flechas genéricas sin foco, texto incrustado en la imagen generada (todo el texto son capas exactas posteriores), y un «cerebro» biológico literal.
- Zonas seguras y reserva de subtítulos: composición dentro de `x: 60–920, y: 250–1440` (zona común); banda inferior para subtítulos sin pisar el arte.
- Apertura: logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` (~150 px en la muestra, esquina superior izquierda dentro de la zona segura) y título editorial exacto «MoE: gigante, pero solo enciende una parte» a su derecha, ambos legibles desde el fotograma 0 y visibles durante toda `E-01` (≥ 4 s; la escena supera los 8 s previstos). Sin fundido inicial.

## Técnica por escena

| Escena | Qué explica la imagen | Técnica y motivo | Capas de texto/datos exactos | Fuente, recurso o instrucciones de generación | Limitaciones |
| --- | --- | --- | --- | --- | --- |
| E-01 | Gigante con solo una parte encendida por respuesta | Vector SVG exacto (red de nodos con 3 encendidos) + composición de apertura | Logo original, título editorial exacto, titular gancho y subtítulo | `visual/make_samples.py`; intentos de generación fallidos en `visual/generacion-v1.json` | Es un esquema ilustrativo, no una medición de parámetros |
| E-02 | Modelo denso: todo activo para cada token (hospital entero por un ibuprofeno) | Ilustración 3D generada (misma red, todos los módulos encendidos) | Etiqueta `DENSO · TODO ACTIVO` y subtítulo | Arte derivado por generar tras la aprobación (misma serie) | La analogía del hospital es retórica (`F-05`) |
| E-03 | Router que elige 2–3 expertos por token y apaga el resto | Vector SVG exacto (token → router → 8 expertos, 2 encendidos) | `TOKEN → ROUTER`, `2–3 EXPERTOS ENCENDIDOS`, `EL RESTO, APAGADO` | `visual/make_samples.py`; conexiones nativas del SVG | «2–3» es el esquema del guion; los modelos reales varían (1 en Switch, 2 en Mixtral: `F-02`/`F-03`) |
| E-04 | Factura real: VRAM completa frente a cómputo por token bajo | Vector SVG exacto (rack de memoria con un módulo activo + chip) | `VRAM · TODOS LOS EXPERTOS` / `CÓMPUTO POR TOKEN · SOLO 2–3` | `visual/make_samples.py` | Comparación cualitativa; ejemplo con cifra atribuido a DeepSeek-V3 (`F-04`) solo si se incluye |
| E-05 | Remate: especialización con firma | Composición tipográfica sobre fondo del mundo v1 | Firma y línea de cierre exactas | Capa posterior | — |

## Muestras concretas

| Muestra / versión | Escena | Ruta de imagen | Qué permite evaluar | Revisión a tamaño móvil y con subtítulos |
| --- | --- | --- | --- | --- |
| e01-muestra-v1 | E-01 (apertura) | `visual/e01-muestra-v1.png` | Logo + título desde fotograma 0, gancho y reserva de subtítulos | Inspeccionada a tamaño completo el 2026-12-30 al componerla |
| e03-muestra-v1 | E-03 (router) | `visual/e03-muestra-v1.png` | Legibilidad de etiquetas exactas sobre la ilustración y jerarquía token → router → expertos | Inspeccionada a tamaño completo el 2026-12-30 al componerla |
| e04-muestra-v1 | E-04 (VRAM) | `visual/e04-muestra-v1.png` | Contraste memoria completa vs. cómputo activo bajo sin cifras inventadas | Inspeccionada a tamaño completo el 2026-12-30 al componerla |

Fuentes e instrucciones: `visual/generacion-v1.json` (prompts íntegros, fecha y herramienta). Composición de muestras: `visual/compose_samples.py` (logo real y textos como capas con la tipografía de marca).

## Decisión sobre el estilo

- Muestras presentadas y fecha: `visual/e01-muestra-v1.png`, `visual/e03-muestra-v1.png` y `visual/e04-muestra-v1.png` (vectoriales SVG, `visual/make_samples.py`), presentadas al usuario el 2026-12-30 en esta sesión, con la limitación de generación registrada arriba.
- Respuesta del usuario o enlace a aprobación previa: el usuario respondió «Aprobar vectorial (Recomendado)» a la pregunta de aprobación de estilo del 2026-12-30. No hay aprobación previa aplicable (dirección nueva).
- Versión elegida y ajustes solicitados: dirección vectorial SVG v1 aprobada sin ajustes adicionales; producidas `E-02` y `E-05` con el mismo acabado (`img/render_scenes.py`).
- Si delegó expresamente la elección, registrar la delegación y la decisión del agente: no ha habido delegación.
- Pendientes que bloquean los gráficos restantes: ninguno. La revisión quedó registrada antes de producir `E-02`/`E-05` y el montaje.

No registrar una propuesta ni el silencio como aprobación. Avanzar las tareas independientes mientras se resuelve la revisión.

## Comparación con el resultado

| Escena / export | Fotograma final o instante | Muestra de referencia | Coherencia, legibilidad, exactitud y artefactos | Resultado / corrección |
| --- | --- | --- | --- | --- |
| E-01 / ambos exports | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` (t=0) | `visual/e01-muestra-v1.png` | Logo original y título editorial exacto completos y legibles desde el fotograma 0 en ambos exports; composición coherente con la muestra (sin el subtítulo de muestra, quemado por ASS en su zona). | Cumple (CA-07/CA-08) |
| E-03 | Fotograma final `t≈24 s` (Reels) | `visual/e03-muestra-v1.png` | Mismo esquema token→router→expertos, etiquetas exactas y subtítulo real sin colisiones. | Cumple (CA-07) |
| E-04 | `img/e04.png` render final | `visual/e04-muestra-v1.png` | Mismo rack VRAM/módulo activo; comparación cualitativa rotulada. | Cumple (CA-07) |
| E-02 / E-05 | `img/e02.png`, `img/e05.png` y fotograma `t≈12 s` | — (escenas nuevas con el acabado aprobado) | Misma red de nodos (E-02 todo encendido; E-05 remate con pocos nodos), sin artefactos ni textos generados deformados. | Cumple (CA-07) |
