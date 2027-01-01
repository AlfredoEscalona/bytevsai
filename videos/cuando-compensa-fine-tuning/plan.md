# Plan de producción — cuando-compensa-fine-tuning

- Revisión de especificación utilizada: [spec.md](spec.md) (`r1`, 2027-01-01)
- Título editorial exacto: **Cuándo compensa fine-tuning frente a RAG / prompting** (aprobado por el usuario; tarjeta en 2–3 líneas centradas)
- Apertura (CA-08): tarjeta inicial dedicada de `2,0 s` solo con el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el título exacto, sin voz/sutilos; el gancho empieza en `t=2,0 s` (< 3 s) y voz/cues llevan offset `+2,0 s`.
- Material visual: las 4 imágenes aportadas en `tmp/1.jpeg`–`4.jpeg` (`1512×2688`, orden 1→4 verificado por contenido), copiadas a `1080×1920` en `img/e01.png`–`e04.png` sin tocar los originales.
- Ritmo (aprobado): **mínimo ~8 s por plano** — si la frase acaba antes, pausa silenciosa sobre la misma imagen (`MIN_SCENE_DUR=8.0` en la mezcla) para que dé tiempo a reflexionar; ritmo TTS `+10%` y verificación de que el total (tarjeta incluida) queda en `45–55 s`.
- Movimientos (guía del usuario, aprobados): E-01 zoom `1.00→1.06` hacia el aviso/bloque principal; E-02 corte seco entre planos y paneo que destaca primero la columna fine-tuning y luego la de RAG (zoom fijo `1.06`, desplazamiento izquierda→derecha); E-03 zoom `1.00→1.06` con el centro derivando hacia el bloque inferior de reentrenamiento/deriva al final del tramo; E-04 cierre limpio estático a pantalla completa. Fades del pipeline reducidos a corte casi seco donde la guía pide corte (transiciones de 0,14 s solo como antialias entre clips).
- Voz: TTS `edge-tts` `es-ES-AlvaroNeural` `+10%`, sin música; mezcla `loudnorm` TP `-1,6`; audio desplazado `+2,0 s` (`adelay`) al componer.
- Subtítulos: fuente común desde `timeline.json` con `CARD_OFFSET=2.0`, estilo `SubtitleBox` (aprobado) → ASS de Reels/TikTok.
- Composición: `compose_and_export.py` adaptado (movimientos por plano + tarjeta + audio desplazado, sin barra de progreso del pipeline porque los frames aportados ya omiten —como en Prompting vs. RAG, la barra cruzaba textos superiores—; se mantiene solo si la revisión lo confirma).

## Guion por planos (guion del usuario; `110` palabras)

> "El fine-tuning no es una base de datos. Si intentas meter ahí precios, políticas o PDFs que cambian cada semana, vas a quemar dinero y seguirás teniendo alucinaciones. El prompting define el encargo. El RAG aporta los hechos vivos. El fine-tuning ajusta cómo responde el modelo: su tono, un formato estricto o un estilo muy específico que cuesta explicar con ejemplos. ¿Cuándo compensa de verdad? Cuando tienes miles de casos reales, un volumen alto de llamadas y necesitas un modelo especializado más rápido o barato en inferencia. Si el problema es falta de información, no reentrenes: recupera. Entrena la forma, no el archivo. En ByteVsAI la desmontamos paso a paso."

*(Tiempos reales = voz por plano con mínimo de 8 s, desplazados +2,0 s por la tarjeta.)*

| Plano | Imagen aportada | Voz en off (segmento TTS) | Movimiento (guía del usuario) | Hechos y criterios |
| --- | --- | --- | --- | --- |
| Tarjeta inicial | `img/card.png` (logo + título) | — silencio `2,0 s` | Estática, sin fundido de entrada | CA-08 |
| E-01 | `1.jpeg` (Fine-tuning no es para memorizar) | "El fine-tuning no es una base de datos. Si intentas meter ahí precios, políticas o PDFs que cambian cada semana, vas a quemar dinero y seguirás teniendo alucinaciones." | Zoom suave `1.00→1.06` hacia el bloque de aviso | `F-01`–`F-04`, CA-02, CA-07 |
| E-02 | `2.jpeg` (Fine-tuning vs RAG: cómo vs qué) | "El prompting define el encargo. El RAG aporta los hechos vivos. El fine-tuning ajusta cómo responde el modelo: su tono, un formato estricto o un estilo muy específico que cuesta explicar con ejemplos." | Corte seco; paneo que destaca primero la columna fine-tuning (izquierda) y luego RAG (derecha) | `F-01`–`F-03`, CA-07 |
| E-03 | `3.jpeg` (Coste y mantenimiento) | "¿Cuándo compensa de verdad? Cuando tienes miles de casos reales, un volumen alto de llamadas y necesitas un modelo especializado más rápido o barato en inferencia. Si el problema es falta de información, no reentrenes: recupera." | Zoom `1.00→1.06` con énfasis derivado hacia el bloque de reentrenamiento/deriva (abajo) al final | `F-04`, `F-05`, CA-07 |
| E-04 | `4.jpeg` (El orden correcto + firma) | "Entrena la forma, no el archivo. En ByteVsAI la desmontamos paso a paso." | Cierre limpio a pantalla completa, sin zoom; cola de lectura hasta completar el mínimo de plano | CA-03, CA-07 |

## Dirección visual

- Propuesta y decisión: [direccion-visual.md](direccion-visual.md) — material aportado por el usuario, verificado por contenido; movimientos y subtítulos aprobados por él antes de producir.
- Las imágenes llegan a `1512×2688` sin contador/tiempos quemados y con la banda inferior libre para subtítulos (verificado por inspección).

## Recursos

| Recurso | Ruta o fuente | Disponible / pendiente | Procedencia y permiso de uso | Derivado previsto |
| --- | --- | --- | --- | --- |
| Guion por planos | Aportado por el usuario (2027-01-01) | Disponible | Texto del usuario para ByteVsAI. | `audio/vo_segments.json` (4 segmentos) |
| Imágenes `1`–`4` | `tmp/1.jpeg`–`4.jpeg` (`1512×2688`) | Disponible (orden verificado por contenido) | Aportadas por el usuario; ilustraciones conceptuales, no capturas. Originales intactos en `tmp/`. | `img/e01.png`–`e04.png` (`1080×1920`) |
| Logo ByteVsAI | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` | Disponible | Recurso de marca del usuario; original inmutable. | Tarjeta inicial (`img/card.png`) |
| Fuentes de hechos `F-01`–`F-05` | URLs en [spec.md](spec.md) | Disponible (200 OK, 2027-01-01) | Guías/papers primarios. | Citas si se muestran cifras (no previsto) |
| Voz en off | TTS `edge-tts` (`es-ES-AlvaroNeural`, `+10%`) | Independiente: en curso | Voz sintética, sin música. | `audio/vo-master.wav` (mín. 8 s/plano, desplazada `+2,0 s` al componer) |
| Plantillas de subtítulos | `templates/subtitles-{reels,tiktok}.ass` | Disponible | Proyecto ByteVsAI. | `subs/subtitles-*.ass` (offset `+2,0 s`, `SubtitleBox`) |

Guardar derivados en `videos/cuando-compensa-fine-tuning/`; `assets/` y los originales de `tmp/` quedan intactos.

## Producción y adaptación

- **Orden:** convertir imágenes + tarjeta → voz con mínimo por plano y timeline → cues con offset → composición con movimientos por tramo → másteres → exports → validación CA-01–CA-08.
- **Exports:** `outputs/reels/cuando-compensa-fine-tuning-reels.mp4` y `outputs/tiktok/cuando-compensa-fine-tuning-tiktok.mp4`.

## Validación prevista

- CA-08 fotograma 0 (solo tarjeta) y gancho en `t=2,0 s`; CA-03 duración total y mínimo de ~8 s por plano (de los clips/timeline); CA-04 técnica; CA-05 márgenes y legibilidad de `SubtitleBox`; CA-06 `loudnorm` + sincronía con offset y pausas; CA-07 correspondencia plano↔frase y movimientos por plano.
- Repetir las comprobaciones afectadas si cambia voz, imágenes o composición. Pendiente antes de publicar: escucha humana completa y prueba como borrador en las apps reales.
