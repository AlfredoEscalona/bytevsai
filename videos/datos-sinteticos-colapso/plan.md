# Plan de producción — datos-sinteticos-colapso

- Revisión de especificación utilizada: [spec.md](spec.md) (`r1`, 2027-01-01)
- Título editorial exacto: **Datos sintéticos y colapso de modelos**
- Apertura (CA-08): tarjeta inicial dedicada de `2,0 s` solo con el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el título exacto, sin voz/sutilos; el gancho empieza en `t=2,0 s` (< 3 s) y voz/cues llevan offset `+2,0 s`.
- Material visual: las 3 imágenes aportadas en `tmp/1.jpeg`–`3.jpeg` (`1512×2688`, orden verificado por contenido: bucle de colapso → comparativa reales/sintéticos → regla clave/checklist), copiadas a `1080×1920` en `img/e01.png`–`e03.png` sin tocar los originales.
- Ritmo (guía del usuario, corrección r2): **sin mínimos ni rellenos**; manda la voz natural `+0%` por tramos (0:00–0:14 / 0:14–0:34 / 0:34–cierre, desplazados +2,0 s por la tarjeta) y cada cue termina a +0,35 s de su última palabra. La versión con mínimo de 14 s/plano desincronizaba los subtítulos al estirarlos sobre los silencios.
- Transiciones (guía del usuario): fundido rápido (`0,25 s`) solo entre los planos 1→2; corte seco tarjeta→1 (salida de tarjeta) y 2→3. Sin barra de progreso del pipeline (los frames aportados ocupan la zona superior, como en Prompting vs. RAG).
- Movimientos: zoom suave centrado `1.00→1.05` en los planos 1 y 2 (el del bucle y la comparativa se leen mejor sin paneos que recorten columnas); plano 3 estático a pantalla completa para leer el checklist.
- Subtítulos: fuente común desde `timeline.json` con `CARD_OFFSET=2.0`, estilo `SubtitleBox` en la zona inferior segura (márgenes de plantilla) → ASS de Reels/TikTok.

## Guion por planos (guion del usuario; `110` palabras)

> "Entrenar una IA con textos e imágenes generados por otra IA suena a atajo infinito. En la práctica, si cierras el bucle sin datos frescos, el modelo se empobrece. Es el efecto fotocopia de una fotocopia: primero se pierden los matices raros, luego se homogeneiza el estilo y al final el modelo olvida la cola larga de la realidad. A eso se le llama colapso de modelos. ¿Significa que los datos sintéticos no sirven? No. Sirven para formatear, simular casos difíciles o ampliar ejemplos, siempre que haya datos reales como ancla y un filtro humano o de verificación. Si el dataset es todo eco, la respuesta acaba siendo un eco. Ancla real, filtro estricto y cero bucles ciegos. En ByteVsAI la desmontamos paso a paso."

*(Tiempos reales = voz por plano con mínimo de 14 s, desplazados +2,0 s por la tarjeta.)*

| Plano | Imagen aportada | Voz en off (segmento TTS) | Transición / movimiento | Hechos y criterios |
| --- | --- | --- | --- | --- |
| Tarjeta inicial | `img/card.png` (logo + título) | — silencio `2,0 s` | Estática; salida con fundido corto a E-01 | CA-08 |
| E-01 | `1.jpeg` (bucle del colapso) | "Entrenar una IA con textos e imágenes generados por otra IA suena a atajo infinito. En la práctica, si cierras el bucle sin datos frescos, el modelo se empobrece." | Zoom centrado `1.00→1.05`; salida con fundido rápido `0,25 s` | `F-01`, `F-04`, CA-02, CA-07 |
| E-02 | `2.jpeg` (reales vs sintéticos) | "Es el efecto fotocopia de una fotocopia: primero se pierden los matices raros, luego se homogeneiza el estilo y al final el modelo olvida la cola larga de la realidad. A eso se le llama colapso de modelos." | Entrada con fundido; zoom centrado `1.00→1.05`; salida en corte seco | `F-01`, `F-02`, CA-07 |
| E-03 | `3.jpeg` (regla clave/checklist) | "¿Significa que los datos sintéticos no sirven? No. Sirven para formatear, simular casos difíciles o ampliar ejemplos, siempre que haya datos reales como ancla y un filtro humano o de verificación. Si el dataset es todo eco, la respuesta acaba siendo un eco. Ancla real, filtro estricto y cero bucles ciegos. En ByteVsAI la desmontamos paso a paso." | Corte seco de entrada; plano estático a pantalla completa | `F-03`, `F-04`, CA-03, CA-07 |

## Dirección visual

- Propuesta y decisión: [direccion-visual.md](direccion-visual.md) — material aportado por el usuario; la guía de montaje se mejora solo en ritmo (mínimo por plano) y en limitar el fundido al tramo 1→2, como se registra allí.
- Las imágenes llegan sin contador/tiempos quemados y con fondo continuo hasta los bordes; sin tratamiento necesario más allá de la copia a `1080×1920`.

## Recursos

| Recurso | Ruta o fuente | Disponible / pendiente | Procedencia y permiso de uso | Derivado previsto |
| --- | --- | --- | --- | --- |
| Guion por planos | Aportado por el usuario (2027-01-01) | Disponible | Texto del usuario para ByteVsAI. | `audio/vo_segments.json` (3 segmentos) |
| Imágenes `1`–`3` | `tmp/1.jpeg`–`3.jpeg` (`1512×2688`) | Disponible (orden verificado por contenido) | Aportadas por el usuario; ilustraciones conceptuales, no capturas. Originales intactos en `tmp/`. | `img/e01.png`–`e03.png` (`1080×1920`) |
| Logo ByteVsAI | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` | Disponible | Recurso de marca del usuario; original inmutable. | Tarjeta inicial (`img/card.png`) |
| Fuentes de hechos `F-01`–`F-04` | URLs en [spec.md](spec.md) | Disponible (200 OK, 2027-01-01) | Papers primarios. | Citas si se muestran cifras (no previsto) |
| Voz en off | TTS `edge-tts` (`es-ES-AlvaroNeural`, `+0%`) | Independiente: en curso | Voz sintética, sin música. | `audio/vo-master.wav` (mín. 14 s/plano, desplazada `+2,0 s` al componer) |
| Plantillas de subtítulos | `templates/subtitles-{reels,tiktok}.ass` | Disponible | Proyecto ByteVsAI. | `subs/subtitles-*.ass` (offset `+2,0 s`, `SubtitleBox`) |

Guardar derivados en `videos/datos-sinteticos-colapso/`; `assets/` y los originales de `tmp/` quedan intactos.

## Producción y adaptación

- **Orden:** convertir imágenes + tarjeta → voz con mínimo por plano y timeline → cues con offset → composición con transiciones/movimientos por tramo → másteres → exports → validación CA-01–CA-08.
- **Exports:** `outputs/reels/datos-sinteticos-colapso-reels.mp4` y `outputs/tiktok/datos-sinteticos-colapso-tiktok.mp4`.

## Validación prevista

- CA-08 fotograma 0 (solo tarjeta) y gancho en `t=2,0 s`; CA-03 duración total y mínimo de ~14 s/plano; CA-04 técnica; CA-05 márgenes y legibilidad de `SubtitleBox`; CA-06 `loudnorm` + sincronía con offset y pausas; CA-07 correspondencia plano↔frase y transiciones/movimientos.
- Repetir las comprobaciones afectadas si cambia voz, imágenes o composición. Pendiente antes de publicar: escucha humana completa y prueba como borrador en las apps reales.
