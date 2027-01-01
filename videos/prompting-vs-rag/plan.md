# Plan de producción — prompting-vs-rag

- Revisión de especificación utilizada: [spec.md](spec.md) (`r1`, 2026-12-31)
- Título editorial exacto: **Prompting vs. RAG**
- Apertura (CA-08): tarjeta inicial dedicada de `2,0 s` solo con el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el título exacto, sin voz ni subtítulos; el gancho empieza en `t=2,0 s` (< 3 s) y voz/cues llevan offset `+2,0 s`.
- Material visual: las 4 imágenes de `tmp/prompting_vs_rag/` verificadas por título (01 portada → 02 comparativa → 03 matriz → 04 orden correcto), en el orden de la guía [guia-de-montaje.md](guia-de-montaje.md). Se descartó el `.zip` del mismo nombre por instrucción del usuario (traía los contenidos rotados: 02↔04 intercambiados en cadena).
- Movimientos (aprobados por el usuario «según la guía»): E-01 zoom `1.00→1.05` hacia el bloque rojo «ALUCINA DATOS»; E-02 paneo izquierda (Prompting) → derecha (RAG) a zoom fijo `1.05` con crossfade del pipeline; E-03 zoom `1.00→1.04` con desplazamiento sutil hacia la columna que describe la voz (con un 4 % de zoom la ventana apenas puede desplazarse: deriva máxima posible); E-04 entrada limpia sin zoom y cola de lectura de `1,5 s` tras la última frase manteniendo el plano (logo/firma legibles).
- Voz: TTS `edge-tts` `es-ES-AlvaroNeural` `+16%`, sin música; mezcla `loudnorm` TP `-1,6`; audio desplazado `+2,0 s` (`adelay`) y con `apad` para la cola final silenciosa.
- Subtítulos: fuente común desde `timeline.json` con `CARD_OFFSET=2.0`, estilo `SubtitleBox` (caja opaca, aprobado) → ASS de Reels/TikTok.

## Guion por tramos (guía del usuario; tiempos reales = tarjeta + voz)

> "Si tu IA inventa datos de tu empresa, el primer impulso es reescribir el prompt. Pero a veces el problema no es cómo pides las cosas, sino qué tiene delante. El prompting es la instrucción y el estilo: funciona genial para formato, tono y reglas fijas. El RAG —recuperación aumentada— es buscar primero en tus documentos y pegar solo los fragmentos relevantes en el contexto. ¿Cuándo conviene cada uno? Si el conocimiento cabe en unas líneas y cambia poco, prompt. Si tienes manuales, precios vivos o cientos de PDFs, RAG. El error caro es forzar fine-tuning para meter datos que cambian cada semana, o montar un RAG gigante para responder tres preguntas. Primero pide bien; luego recupera; solo al final entrena. En ByteVsAI la desmontamos paso a paso."

| Tramo | Imagen (directorio verificado) | Voz en off | Movimiento (guía) | Hechos y criterios |
| --- | --- | --- | --- | --- |
| Tarjeta inicial | `img/card.png` (logo + título) | — silencio `2,0 s` | Estática, sin fundido de entrada | CA-08 |
| E-01 Gancho | `01-portada-prompting-alucina.jpeg` | "Si tu IA inventa datos de tu empresa, el primer impulso es reescribir el prompt. Pero a veces el problema no es cómo pides las cosas, sino qué tiene delante." | Zoom suave `1.00→1.05` hacia el bloque rojo «ALUCINA DATOS» | `F-01`, CA-02, CA-07 |
| E-02 Conceptos | `02-comparativa-estrategia.jpeg` | "El prompting es la instrucción y el estilo: funciona genial para formato, tono y reglas fijas. El RAG —recuperación aumentada— es buscar primero en tus documentos y pegar solo los fragmentos relevantes en el contexto." | Paneo izquierda (Prompting) → derecha (RAG), crossfade del pipeline | `F-01`, `F-02`, CA-07 |
| E-03 Decisión | `03-matriz-decision.jpeg` | "¿Cuándo conviene cada uno? Si el conocimiento cabe en unas líneas y cambia poco, prompt. Si tienes manuales, precios vivos o cientos de PDFs, RAG." | Zoom `1.00→1.04` con deriva hacia la columna descrita (izquierda→derecha según la frase) | `F-03`, CA-07 |
| E-04 Error caro y cierre | `04-orden-correcto-cierre.jpeg` | "El error caro es forzar fine-tuning para meter datos que cambian cada semana, o montar un RAG gigante para responder tres preguntas. Primero pide bien; luego recupera; solo al final entrena. En ByteVsAI la desmontamos paso a paso." | Entrada limpia a pantalla completa, sin zoom; cola de `1,5 s` tras el audio con el plano/firma legibles | `F-04`, `F-05`, CA-03, CA-07 |

## Dirección visual

- Propuesta y decisión: [direccion-visual.md](direccion-visual.md) — material aportado por el usuario, verificado por títulos; movimientos y estilo de subtítulos aprobados por él antes de producir.
- Las imágenes llegan a `1512×2688` (9:16) sin contador/tiempos quemados; se copian a `1080×1920` en `img/` como derivados de trabajo, sin tocar los originales.

## Recursos

| Recurso | Ruta o fuente | Disponible / pendiente | Procedencia y permiso de uso | Derivado previsto |
| --- | --- | --- | --- | --- |
| Guion + guía de montaje | Mensaje del usuario + `tmp/prompting_vs_rag/gu_a_de_montaje_prompting_vs_rag_bytevsai.md` | Disponible | Usuario (ByteVsAI). Copia en `guia-de-montaje.md`. | `audio/vo_segments.json` (4 tramos) |
| Imágenes `01`–`04` | `tmp/prompting_vs_rag/*.jpeg` (`1512×2688`) | Disponible (orden verificado por títulos, 2026-12-31) | Aportadas por el usuario; ilustraciones conceptuales. Originales intactos. El `.zip` homónimo no se usa (contenidos rotados). | `img/e01.png`–`e04.png` (`1080×1920`) |
| Logo ByteVsAI | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` | Disponible | Recurso de marca del usuario; original inmutable. | Tarjeta inicial (`img/card.png`) |
| Fuentes de hechos `F-01`–`F-05` | URLs en [spec.md](spec.md) | Disponible (200 OK, 2026-12-31) | Guías/papers primarios. | Citas si se muestran cifras (no previsto) |
| Voz en off | TTS `edge-tts` (`es-ES-AlvaroNeural`, `+16%`) | Independiente: en curso | Voz sintética, sin música. | `audio/vo-master.wav` (desplazada `+2,0 s` + cola con `apad`) |
| Plantillas de subtítulos | `templates/subtitles-{reels,tiktok}.ass` | Disponible | Proyecto ByteVsAI. | `subs/subtitles-*.ass` (offset `+2,0 s`, estilo `SubtitleBox`) |

Guardar derivados en `videos/prompting-vs-rag/`; `assets/` y los originales de `tmp/` quedan intactos.

## Producción y adaptación

- **Orden:** copiar/convertir imágenes + tarjeta → voz y timeline → cues con offset → composición con movimientos por tramo, tarjeta, audio desplazado y cola → másteres → exports → validación CA-01–CA-08.
- **Exports:** `outputs/reels/prompting-vs-rag-reels.mp4` y `outputs/tiktok/prompting-vs-rag-tiktok.mp4`.

## Validación prevista

- CA-08 fotograma 0 (solo tarjeta) y gancho en `t=2,0 s`; CA-03 duración total; CA-04 técnica; CA-05 márgenes y legibilidad de `SubtitleBox`; CA-06 `loudnorm` + sincronía con offset y cola; CA-07 correspondencia plano↔tramo y movimientos por plano (inicio/fin de cada plano).
- Repetir las comprobaciones afectadas si cambia voz, imágenes o composición. Pendiente antes de publicar: escucha humana completa y prueba como borrador en las apps reales.
