# Dirección visual — prompting-vs-rag

- Fecha y revisión: 2026-12-31 · v1
- Objetivo visual de [spec.md](spec.md): montar el vídeo con las 4 imágenes aportadas en `tmp/prompting_vs_rag/` siguiendo la guía del usuario, con tarjeta inicial dedicada logo + título antes del gancho.
- Estado: elegida por material aportado y decisiones aprobadas por el usuario el 2026-12-31 (orden verificado, movimientos según la guía, subtítulos `SubtitleBox`).
- Verificación de orden (2026-12-31): por títulos de cada archivo en el directorio, `01` = portada «PROMPTING vs RAG / ALUCINA DATOS», `02` = comparativa «¿Cómo elegir tu estrategia?», `03` = «MATRIZ DE DECISIÓN», `04` = «EL ORDEN CORRECTO» — coincide con la escaleta de la guía. El `.zip` homónimo traía los contenidos rotados (02↔04 en cadena) y fue descartado por instrucción del usuario.

## Propuesta artística

- Concepto: mundo oscuro neón de ByteVsAI ya presente en las imágenes aportadas (chip BvsAI, columnas Prompting/RAG, escalera de coste). El montaje no añade arte nuevo salvo la tarjeta inicial del pipeline.
- Composición: la de cada imagen aportada, respetada tal cual (ya `9:16`, `1512×2688` → copias `1080×1920`).
- Movimiento por tramo (aprobado «según la guía»): E-01 zoom `1.00→1.05` hacia el bloque rojo; E-02 paneo izquierda→derecha a zoom fijo `1.05`; E-03 zoom `1.00→1.04` con deriva hacia la columna descrita (limitado por el propio zoom: con 4 % la ventana apenas se desplaza); E-04 entrada limpia sin zoom y cola de `1,5 s` tras el audio con el plano completo legible.
- Patrones que evitar: no tocar los textos incrustados de las imágenes; la franja inferior de los frames 01/04 llega a la banda de subtítulos, por eso se aprobó `SubtitleBox`. La barra de progreso del pipeline se retiró solo en este vídeo: los frames aportados ya ocupan la zona superior (logo/títulos desde ~y120) y la barra en `y=236` cruzaba el subtítulo del plano de cierre.
- Apertura: tarjeta de `2,0 s` solo con el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el título exacto «Prompting vs. RAG», ya visibles en el fotograma 0; el plano 01 empieza en `t=2,0 s`.

## Técnica por escena

| Escena | Qué explica la imagen | Técnica y motivo | Capas de texto/datos exactos | Fuente, recurso o instrucciones de generación | Limitaciones |
| --- | --- | --- | --- | --- | --- |
| Tarjeta inicial | Marca + título antes del gancho | Composición con el logo original | Logo + título editorial exacto | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png`; render HTML→PNG | Sin voz ni subtítulos |
| E-01 | Prompt que alucina datos vs RAG con datos reales | Imagen aportada + zoom al bloque rojo | Las de la propia imagen | `tmp/prompting_vs_rag/01-portada-prompting-alucina.jpeg` | Ilustración conceptual, no captura |
| E-02 | Prompting = reglas/estilo; RAG = datos vivos | Imagen aportada + paneo L→R | Las de la propia imagen | `tmp/prompting_vs_rag/02-comparativa-estrategia.jpeg` | Comparativa ilustrativa |
| E-03 | Matriz de decisión prompting vs RAG | Imagen aportada + zoom con deriva por columna | Las de la propia imagen | `tmp/prompting_vs_rag/03-matriz-decision.jpeg` | La deriva a zoom 1.04 es necesariamente sutil |
| E-04 | Orden correcto y error del fine-tuning prematuro | Imagen aportada a pantalla completa + cola de lectura | Las de la propia imagen | `tmp/prompting_vs_rag/04-orden-correcto-cierre.jpeg` | Incluye CTA «Suscríbete» de la propia imagen |

## Muestras concretas

No hay gate de muestras: el usuario aportó las imágenes finales y su guía, y aprobó expresamente movimientos y estilo de subtítulos tras revisar la discrepancia de orden con el `.zip`.

## Decisión sobre el estilo

- Muestras presentadas y fecha: paquete aportado y revisado el 2026-12-31 (guía, 4 imágenes y verificar el orden por títulos).
- Respuesta del usuario: «según la guía» para movimientos, `SubtitleBox` para subtítulos, y «olvídate del .zip, fíjate en las imágenes del directorio prompting_vs_rag y verifica su correcto orden» — verificado correcto por títulos.
- Versión elegida y ajustes solicitados: montaje por tramos de la guía con las imágenes del directorio, en su orden de nombre verificado.
- Si delegó expresamente la elección, registrar la delegación y la decisión del agente: no aplica.
- Pendientes que bloquean los gráficos restantes: ninguno.

## Comparación con el resultado

| Escena / export | Fotograma final o instante | Muestra de referencia | Coherencia, legibilidad, exactitud y artefactos | Resultado / corrección |
| --- | --- | --- | --- | --- |
| Tarjeta + E-01 / ambos exports | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` (t=0), gancho `t≈2,5 s` | `img/card.png` + guía (gancho) | Fotograma 0 = solo logo + título; zoom hacia el bloque rojo «ALUCINA DATOS» aplicado; subtítulo en caja legible. | Cumple (CA-07/CA-08) |
| E-02 / E-03 | Fotogramas `t≈16 s` y `t≈28 s` (Reels) | Guía (conceptos/decisión) | Paneo L→R aplicado (con recorte parcial de la columna izquierda al final del paneo, inherente al movimiento aprobado); zoom con deriva por columna, necesariamente sutil a zoom 1.04. | Cumple con limitación registrada (CA-07) |
| E-04 | Fotograma `t≈45 s` y cola `t≈50 s` (Reels) | Guía (cierre) | Plano completo sin zoom y barra del pipeline retirada (cruzaba el subtítulo del frame); cola de lectura con el plano/firma legibles. | Cumple tras corrección (CA-07) |
