---
trigger: always_on
description: Identidad de marca ByteVsAI, criterios editoriales (Tech vs IA sin humo, gancho en 3 s) y zonas seguras diferenciadas para Instagram Reels y TikTok.
---

# Identidad de Marca — ByteVsAI

## Posicionamiento

- **Eje editorial:** **Tech vs IA** — comparativas, pruebas y aplicaciones reales donde la tecnología tradicional y la inteligencia artificial compiten o se complementan.
- **Formato:** Vídeos verticales `9:16` (`1080x1920`), **sin salir en cámara** (capturas reales, terminal, código, interfaces, diagramas animados, voz en off y subtítulos claros).
- **Promesa:** **Demos reales, sin humo.**

## Principios editoriales y de tono

- **Evidencia primero:** mostrar el comando, el código, el resultado, la latencia o el coste real antes de sacar conclusiones. Evitar hype vacío, exageraciones y promesas sin respaldo.
- **Claridad técnica accesible:** directo, conciso y comprensible sin perder rigor. Usar ejemplos concretos frente a definiciones abstractas.
- **Honestidad ante limitaciones:** si una herramienta o modelo falla o no merece la pena, se muestra tal cual.
- **Ritmo ágil:** eliminar silencios innecesarios y planos estáticos largos; cada plano debe aportar información o evidencia visual nueva.

## Dirección visual y calidad gráfica

- Conservar la paleta y tipografías vigentes de `MEMORY.md` como identidad; «Terminal Nítido» no obliga a convertir todas las escenas en tarjetas de interfaz.
- Priorizar una composición específica para la idea: foco visual claro, jerarquía, relaciones espaciales y variedad entre escenas. Añadir profundidad, iluminación, textura o movimiento cuando ayuden a explicar; complejidad decorativa no equivale a calidad.
- Elegir el método por escena: ilustración generada para metáforas y ambientes; vector para diagramas exactos; gráficos trazados desde datos verificables para cifras; capturas reales para demos; composición o 3D cuando aporten una explicación espacial. Usar las herramientas y skills disponibles para el método elegido. HTML/CSS queda como opción justificada para interfaces o composición, no como sustituto automático de dirección artística.
- Separar ilustración y evidencia: una imagen generada no prueba el funcionamiento de una herramienta. No presentar reconstrucciones como capturas reales. Componer textos, etiquetas técnicas, cifras y conexiones que deban ser exactas en capas controladas y verificarlas.
- Evitar que barras o tamaños arbitrarios aparenten mediciones: cuando no haya datos, preferir un esquema cualitativo sin proporciones numéricas y etiquetarlo como ilustrativo.
- Antes de extender una dirección nueva, crear 2–3 fotogramas finales de muestra (gancho, explicación y, si aporta variedad, cierre) con zona reservada o muestra de subtítulos. Revisarlos a tamaño móvil y solicitar al usuario su elección o ajustes sobre esas imágenes concretas. Registrar la respuesta; no asumir aprobación por silencio.
- Tras aprobar las muestras, mantener coherencia de formas, color, materiales y composición. Revisar que los exports conservan esa calidad, además de cumplir los parámetros técnicos. Si una herramienta no está disponible, registrar la limitación y proponer una alternativa visual concreta antes de rebajar el acabado.

## Regla de los primeros 3 segundos (Gancho)

### Identidad desde el primer fotograma

En cada nuevo vídeo, el **primer fotograma del archivo final (fotograma 0)** debe mostrar simultáneamente el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el **título editorial exacto** definido en `spec.md` (no el ID técnico de la carpeta). Ambos deben estar completos, reconocibles y legibles dentro de la zona segura común de Reels y TikTok, sin tapar la demostración ni los subtítulos. Recurso canónico en slots cuadrados: `assets/byte-vs-ai-logo/byte-vs-ai-logo.png`. Variantes por contexto en esa carpeta: `byte-vs-ai-icono.png` para tamaños pequeños donde el texto del lockup no se lea, y `byte-vs-ai-horizontal.png` para cierres o formatos anchos; no recortar el lockup para forzar otra proporción.

Integrarlos en la escena de apertura junto al gancho, sin una intro adicional ni un fundido desde negro que oculte el logo o el título al comienzo. Mantenerlos el tiempo necesario para leerlos y registrar esa duración en `plan.md`; no limitar su aparición a un único fotograma imperceptible.

Usar el archivo de marca como recurso, sin redibujarlo con IA, deformarlo ni sobrescribirlo. Cualquier derivado necesario se guarda en `videos/<id>/`. La muestra de apertura debe incluir logo y título reales. Validar el fotograma 0 de **ambos exports finales**, además de revisar la apertura en reproducción; no basta con comprobar el máster o una portada independiente.

Todo vídeo debe abrir en los **primeros 3 segundos** con:
1. Un **conflicto, comparativa o resultado concreto** (ej. fallo real, métrica inesperada o contraste directo Tech vs IA).
2. Un **estímulo visual inmediato** (captura en acción o cambio claro en pantalla desde el fotograma inicial, sin intros ni logos lentos).
3. Un **titular/subtítulo legible** dentro de la zona segura común para retener incluso con el audio silenciado.

## Zonas seguras por plataforma (`1080x1920`)

No reutilizar ciegamente el mismo posicionamiento de textos, subtítulos o elementos críticos entre plataformas: la superposición de la interfaz es distinta en **Instagram Reels** y **TikTok**.

| Margen / Elemento | Instagram Reels (referencia) | TikTok (referencia) |
| :--- | :--- | :--- |
| **Superior (cabecera/tabs)** | `250 px` | `220 px` |
| **Inferior (usuario, caption, audio)** | `450 px` | `480 px` |
| **Derecho (iconos de interacción)** | `140 px` | `160 px` |
| **Izquierdo (margen visual)** | `60 px` | `60 px` |

Estos márgenes son convenciones internas conservadoras, no especificaciones oficiales. Esta tabla es la única fuente de valores para los skills. Con origen arriba a la izquierda, mantener las cajas completas de texto y gráficos dentro de `x: 60–940, y: 250–1470` para Reels y `x: 60–920, y: 220–1440` para TikTok. La zona común es `x: 60–920, y: 250–1440`.

Revisar el recorte de portada, feed y cuadrícula en la interfaz real antes de publicar; no asumir que comparten proporción ni que el título se conserva completo.

### Regla práctica para subtítulos y gráficos
- Mantener **todos los elementos clave** (titulares, subtítulos, métricas, código relevante) estrictamente dentro del área segura de la plataforma de destino.
- Exportar versiones separadas en `outputs/reels/` y `outputs/tiktok/` ajustando márgenes de texto/overlays cuando sea necesario.
- Verificar visualmente los márgenes reales en capturas o previsualización y registrar cualquier ajuste definitivo en `MEMORY.md`.
