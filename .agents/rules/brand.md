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

## Regla de los primeros 3 segundos (Gancho)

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
