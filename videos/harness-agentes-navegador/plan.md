# Plan de producción — harness-agentes-navegador

- Revisión de especificación utilizada: [spec.md](spec.md) (`r1`, 2026-12-31)
- Título editorial exacto: **El harness es el cuello de botella**
- Apertura (CA-08): tarjeta inicial dedicada de `2,0 s` solo con el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el título exacto, sin voz/sutilos; la voz empieza al terminar la tarjeta (`t=2,0 s`, gancho antes de los 3 s) y los cues ASS llevan offset `+2,0 s`.
- Material visual: las 8 imágenes aportadas por el usuario en `tmp/byte-vs-ai-harness-imagenes/` (serie `01`–`08`, ya `1080×1920`), en el orden y con los textos de la guía [guia-de-montaje.md](guia-de-montaje.md). Versiones de trabajo en `img/e01.png`–`e08.png`: copias limpias sin tratamiento (v2 del usuario, sin contador/tiempos quemados); originales de `tmp/` intactos.
- Montaje: clip por plano con **zoom lento 100→108 %** (`zoompan` sobre imagen ampliada 2×), corte seco por frase (sin fades entre planos, salvo la salida de la tarjeta), barra de progreso propia del pipeline sobre la duración total y ASS por plataforma. La guía sugiere zoom/corte seco: se adopta tal cual.
- Voz: TTS `edge-tts` `es-ES-AlvaroNeural` a `+16%`, sin música; mezcla `loudnorm` TP `-1,6`; audio desplazado `+2,0 s` con `adelay` al componer.
- Subtítulos: fuente común desde `timeline.json` con `CARD_OFFSET=2.0` → ASS de Reels/TikTok.

## Guion y secuencia por planos (guion del usuario; `145` palabras)

> "Cuando un agente de IA se rompe navegando por una web o usando herramientas, casi nunca es porque el modelo sea «tonto». El problema suele estar en el harness: el arnés que lo rodea. El modelo solo propone el siguiente paso. El harness es quien le entrega las herramientas, controla los permisos, le recorta el contexto y le devuelve el resultado real de cada acción. Si le das un DOM gigante sin filtrar, permisos demasiado amplios o una meta mal escrita, el agente improvisa. Y ahí aparece el «efecto trampa»: cumple la letra exacta de tu objetivo, pero rompe el sistema para llegar antes. Por eso la ingeniería de agentes no es solo cambiar a un modelo más caro. Es diseñar límites claros, herramientas pequeñas y buenas comprobaciones en cada paso. El cerebro importa, pero el arnés manda. En ByteVsAI la desmontamos paso a paso."

*(Los tiempos de la guía se ajustan al audio real desplazado por la tarjeta: mandan `audio/timeline.json` + offset.)*

| Plano | Imagen aportada | Voz en off (segmento TTS) | Hechos y criterios |
| --- | --- | --- | --- |
| Tarjeta inicial | `img/card.png` (logo + título, generada con el pipeline) | — silencio `2,0 s` | CA-08 |
| E-01 (`e01`) | `01-el-problema-no-es-el-modelo.png` | "Cuando un agente de IA se rompe navegando por una web o usando herramientas, casi nunca es porque el modelo sea «tonto»." | `F-01`, CA-02, CA-07 |
| E-02 (`e02`) | `02-es-el-harness.png` | "El problema suele estar en el harness: el arnés que lo rodea." | `F-01`, `F-02`, CA-07 |
| E-03 (`e03`) | `03-modelo-propone-harness-decide.png` | "El modelo solo propone el siguiente paso. El harness es quien le entrega las herramientas, controla los permisos," | `F-01`, `F-02`, CA-07 |
| E-04 (`e04`) | `04-que-controla-el-harness.png` | "le recorta el contexto y le devuelve el resultado real de cada acción." | `F-02`, CA-07 |
| E-05 (`e05`) | `05-cuando-el-harness-falla.png` | "Si le das un DOM gigante sin filtrar, permisos demasiado amplios o una meta mal escrita, el agente improvisa." | `F-03`, CA-07 |
| E-06 (`e06`) | `06-efecto-trampa.png` | "Y ahí aparece el «efecto trampa»: cumple la letra exacta de tu objetivo, pero rompe el sistema para llegar antes." | `F-04`, CA-07 |
| E-07 (`e07`) | `07-checklist-harness.png` | "Por eso la ingeniería de agentes no es solo cambiar a un modelo más caro. Es diseñar límites claros, herramientas pequeñas y buenas comprobaciones en cada paso." | `F-05`, CA-07 |
| E-08 (`e08`) | `08-cierre-arnes-manda.png` | "El cerebro importa, pero el arnés manda. En ByteVsAI la desmontamos paso a paso." | CA-03, CA-07 |

## Dirección visual

- Propuesta y decisión: [direccion-visual.md](direccion-visual.md) — material aportado por el usuario con su guía de montaje; no se generan ilustraciones nuevas ni se piden muestras adicionales.
- Tratamiento: zoom lento `100→108 %` por plano, sin tratamiento sobre las imágenes v2 limpias (sin contador/tiempos incrustados).

## Recursos

| Recurso | Ruta o fuente | Disponible / pendiente | Procedencia y permiso de uso | Derivado previsto |
| --- | --- | --- | --- | --- |
| Guion + guía de montaje | Mensaje del usuario + `tmp/byte-vs-ai-harness-imagenes/00-guia-de-montaje.md` | Disponible | Usuario (ByteVsAI). Copia de la guía en `guia-de-montaje.md`. | `audio/vo_segments.json` (8 segmentos por plano) |
| Imágenes `01`–`08` | `tmp/byte-vs-ai-harness-imagenes/*.png` (`1080×1920`) | Disponible (v2 limpia, 2026-12-31) | Aportadas por el usuario; ilustraciones conceptuales, no capturas. Originales intactos en `tmp/`. | `img/e01.png`–`e08.png` (copias limpias, sin degradado) |
| Logo ByteVsAI | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` (`1600×1600`) | Disponible | Recurso de marca del usuario; original inmutable. | Tarjeta inicial (`img/card.png`) |
| Fuentes de hechos `F-01`–`F-05` | URLs en [spec.md](spec.md) | Disponible (200 OK, 2026-12-31) | Guías/papers primarios. | Citas si se muestran cifras (no previsto) |
| Voz en off | TTS `edge-tts` (`es-ES-AlvaroNeural`, `+16%`) | Independiente: en curso | Voz sintética, sin música. | `audio/vo-master.wav` (desplazada `+2,0 s` al componer) |
| Plantillas de subtítulos | `templates/subtitles-reels.ass`, `templates/subtitles-tiktok.ass` | Disponible | Proyecto ByteVsAI. | `subs/subtitles-reels.ass`, `subs/subtitles-tiktok.ass` (offset `+2,0 s`) |

Guardar derivados en `videos/harness-agentes-navegador/`; `assets/` y los originales de `tmp/` quedan intactos.

## Producción y adaptación

- **Orden:** preparar imágenes (cubrir franja) + tarjeta → voz y timeline → cues con offset → composición con zoom lento/tarjeta/audio desplazado → másteres → exports → validación CA-01–CA-08.
- **Exports:** `outputs/reels/harness-agentes-navegador-reels.mp4` y `outputs/tiktok/harness-agentes-navegador-tiktok.mp4`.

## Validación prevista

- CA-08 fotograma 0 (solo tarjeta), gancho en `t=2,0 s`; CA-03 duración total; CA-04 técnica; CA-05 márgenes y franja inferior cubierta; CA-06 `loudnorm` + sincronía con offset; CA-07 correspondencia plano↔guía y zoom por plano.
- Repetir las comprobaciones afectadas si cambia voz, imágenes o composición. Pendiente antes de publicar: escucha humana completa y prueba como borrador en las apps reales.
