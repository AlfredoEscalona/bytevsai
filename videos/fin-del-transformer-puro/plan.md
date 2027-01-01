# Plan de producción — fin-del-transformer-puro

- Revisión de especificación utilizada: [spec.md](spec.md) (`r1`, 2026-12-30)
- Título editorial exacto: **¿El fin del Transformer puro?**
- Apertura (CA-08): **tarjeta inicial dedicada** de `2,0 s` solo con el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` (cuadrado, centrado grande) y el título editorial exacto debajo, dentro de la zona segura común y ya visibles en el fotograma 0. Sin voz, sin gancho y sin subtítulos sobre la tarjeta. La voz y los cues se desplazan `+2,0 s`; el gancho (`E-01`) empieza en `t=2,0 s`, antes de cumplirse los 3 s pedidos por `brand.md`.
- Enfoque narrativo: pregunta del entierro del Transformer → respuesta corta (no del todo) → dos vías (dispersa por ventanas / subcuadrática SSM) → por qué el clásico sigue mandando (hardware optimizado + recuperación exacta) → híbrido → remate «evolución por tramos».
- Técnica visual: dirección vectorial aprobada en MoE (SVG exactos sobre mundo oscuro, capas de texto controladas; ver [direccion-visual.md](direccion-visual.md)). Sin generación de imágenes (saldo no disponible, ya registrado en MoE).
- Voz: TTS `edge-tts` `es-ES-AlvaroNeural` a `+20%`, sin música; mezcla `loudnorm` TP objetivo `-1,6 dBTP`. La tarjeta es silenciosa (`adelay` de `2000 ms` al componer).
- Subtítulos: fuente común desde `timeline.json` con offset `+2,0 s` por la tarjeta → `templates/subtitles-{reels,tiktok}.ass`.
- Composición: `compose_and_export.py` adaptado: clip de tarjeta (`img/card.png`, 2,0 s, sin fundido de entrada) + clips por escena con fades cortos + barra de progreso sobre la duración total (tarjeta incluida) + ASS por plataforma. Exports con `export-reels` / `export-tiktok`.

## Guion por escenas (guion del usuario; `159` palabras)

> "Si el cuello de botella del Transformer era comparar cada palabra con todas —ese coste al cuadrado—, ¿ya tiene sustituto? La respuesta corta es: no del todo, pero sí alternativas muy serias. Por un lado está la atención dispersa o por ventanas: en vez de mirar todo el texto a la vez, el modelo se fija en vecinos cercanos y en unos pocos anclajes clave. Por otro, las arquitecturas subcuadráticas —como los modelos de espacio de estados o variantes híbridas— intentan resumir la secuencia con un coste mucho más cercano a lo lineal. En contextos larguísimos o en streaming, eso ahorra memoria y latencia. Pero el Transformer clásico sigue teniendo una ventaja brutal: su hardware está hiperoptimizado y su capacidad de recuperar detalles exactos en medio del texto es difícil de igualar. Por eso hoy gana más lo híbrido que el reemplazo total. No es un entierro, es una evolución por tramos. En ByteVsAI la desmontamos paso a paso."

*(Tiempos reales = tarjeta `2,0 s` + `audio/timeline.json` desplazado; se registran al producir.)*

| Escena | Tiempo | Visual o demostración | Voz en off | Texto / subtítulos clave | Hechos y criterios |
| --- | --- | --- | --- | --- | --- |
| **Tarjeta inicial** | `0–2,0 s` | Solo logo original grande + título editorial exacto, centrados. Sin voz ni subtítulos. | — (silencio) | **Título:** `¿El fin del Transformer puro?` | CA-08 |
| **E-01** | `2,0 s–` (gancho < 3 s) | `O(n²)` grande tachado a medias con la pregunta del sustituto. | "Si el cuello de botella del Transformer era comparar cada palabra con todas —ese coste al cuadrado—, ¿ya tiene sustituto? La respuesta corta es: no del todo, pero sí alternativas muy serias." | Titular: `¿ya tiene sustituto?` | `F-01`, CA-02, CA-08 |
| **E-02** | (voz) | Matriz de atención: cuadrícula completa → franjas diagonales + columnas ancla (dispersa). | "Por un lado está la atención dispersa o por ventanas: en vez de mirar todo el texto a la vez, el modelo se fija en vecinos cercanos y en unos pocos anclajes clave." | Etiquetas: `COMPLETA` / `DISPERSA · VECINOS + ANCLAJES` · «esquema ilustrativo» | `F-02`, CA-01, CA-05, CA-07 |
| **E-03** | (voz) | Curvas de coste ilustrativas: cuadrática (roja), híbrida (ámbar) y lineal (cian) frente a longitud de contexto. | "Por otro, las arquitecturas subcuadráticas —como los modelos de espacio de estados o variantes híbridas— intentan resumir la secuencia con un coste mucho más cercano a lo lineal. En contextos larguísimos o en streaming, eso ahorra memoria y latencia." | Etiquetas: `CUADRÁTICA` / `HÍBRIDA` / `LINEAL` · «curvas ilustrativas» | `F-03`, CA-01, CA-05, CA-07 |
| **E-04** | (voz) | Bloques unidos por la etiqueta `HÍBRIDO`: atención + estado/recurrencia (+ detalle exacto/recuperación). | "Pero el Transformer clásico sigue teniendo una ventaja brutal: su hardware está hiperoptimizado y su capacidad de recuperar detalles exactos en medio del texto es difícil de igualar. Por eso hoy gana más lo híbrido que el reemplazo total." | Etiquetas: `ATENCIÓN` / `ESTADO` / `HÍBRIDO` | `F-04`, `F-05`, `F-06`, CA-01, CA-07 |
| **E-05** | (voz, cierre) | Red con pocos nodos encendidos y remate de marca. | "No es un entierro, es una evolución por tramos. En ByteVsAI la desmontamos paso a paso." | **CTA:** `ByteVsAI` · `evolución por tramos` | CA-03, CA-05, CA-07 |

## Dirección visual

- Propuesta y decisión: [direccion-visual.md](direccion-visual.md) — reutiliza la dirección vectorial aprobada por el usuario en `mixture-of-experts` (2026-12-30), sin muestras nuevas por ser la misma técnica y alcance.
- Novedad respecto a MoE: la tarjeta inicial dedicada (logo + título solos) y tres diagramas nuevos (matriz dispersa, curvas de coste, bloques híbridos) con el mismo acabado.
- Tareas que avanzan sin revisión previa: voz, subtítulos, fuentes y montaje (la dirección ya está aprobada).

## Recursos

| Recurso | Ruta o fuente | Disponible / pendiente | Procedencia y permiso de uso | Derivado previsto |
| --- | --- | --- | --- | --- |
| Guion por escenas | Aportado por el usuario (2026-12-30) | Disponible | Texto del usuario para ByteVsAI. | `audio/vo_segments.json` |
| Logo ByteVsAI | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` (`1600×1600`) | Disponible | Recurso de marca del usuario; original inmutable. | Tarjeta inicial (`img/card.png`) en ambos exports |
| Fuentes de hechos `F-01`–`F-06` | URLs en [spec.md](spec.md) | Disponible (200 OK, 2026-12-30) | Papers primarios; las curvas/matrices son esquemas ilustrativos rotulados. | Citas si se muestran cifras |
| Gráficos de escena | SVG exactos (dirección MoE aprobada) | Pendiente de renderizar | Producción propia. | `img/card.png`, `img/e01.png`–`e05.png` |
| Pista de voz en off | TTS `edge-tts` (`es-ES-AlvaroNeural`, `+20%`) | Independiente: en curso | Voz sintética, sin música. | `audio/vo-master.wav` (se desplaza `+2,0 s` al componer) |
| Plantillas de subtítulos | `templates/subtitles-reels.ass`, `templates/subtitles-tiktok.ass` | Disponible | Proyecto ByteVsAI. | `subs/subtitles-reels.ass`, `subs/subtitles-tiktok.ass` (offset `+2,0 s`) |

Guardar derivados en `videos/fin-del-transformer-puro/`; `assets/` es inmutable.

## Producción y adaptación

- **Orden:** voz y timeline → cues con offset → gráficos (tarjeta + escenas) → montaje con tarjeta y audio desplazado → másteres → exports → validación CA-01–CA-08.
- **Composición y másteres:** clip de tarjeta de `2,0 s` sin fundido de entrada (visible en el fotograma 0), clips de escena con fades cortos, barra de progreso sobre la duración total, ASS por plataforma. Audio con `adelay=2000` en el máster.
- **Exports:** `outputs/reels/fin-del-transformer-puro-reels.mp4` y `outputs/tiktok/fin-del-transformer-puro-tiktok.mp4`.

## Validación prevista

- CA-08: fotograma 0 de ambos exports (solo logo + título), duración de la tarjeta (`2,0 s`) e inicio del gancho (< 3 s), apertura en reproducción.
- CA-01 cruzada guion/gráficos/hechos; CA-03 duración total; CA-04 técnica; CA-05 márgenes; CA-06 `loudnorm` + sincronía con offset; CA-07 comparación con el acabado aprobado en MoE.
- Repetir las comprobaciones afectadas si cambia guion, audio, tarjeta o composición. Pendiente antes de publicar: escucha humana completa y prueba como borrador en las apps reales.
