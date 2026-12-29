# Plan de producción — origen-ia-transformer

- Revisión de especificación utilizada: [spec.md](spec.md) (`r3`, 2026-12-29 — producción ejecutada)
- Enfoque narrativo y demostración: arco **Tech vs IA** didáctico y directo, con evidencia documental real (`arXiv:1706.03762` + `tensorflow/tensor2tensor`), explicación clara de **RNN** y **Transformer** (*self-attention* con ejemplo visual `"banco"`), comparativa técnica real en GPU, honestidad ante el límite (`O(n²)`) y línea temporal verificable hasta ChatGPT.
- Decisiones visuales específicas del vídeo:
  - Estética **Terminal Nítido** (paleta y tipografía consolidadas en `MEMORY.md`): `SF Compact Display` + `Menlo`, fondo `#0B0F14`, acento **Tech / previo** `#22D3EE` (RNN, datos base), acento **IA / Transformer** `#F59E0B` (Self-Attention, hitos GPT/ChatGPT), límite/coste `#EF4444` (`O(n²)`), mejora/récord `#22C55E` (`41.8 BLEU`).
  - Mantener `1080×1920` con cambio visual cada `2–4 s` para evitar planos estáticos.
- Entorno y método de subtítulos: `ffmpeg-full` + `.ass` (`templates/subtitles-reels.ass` y `templates/subtitles-tiktok.ass`), según `MEMORY.md`.
- Zonas seguras: consultar `.agents/rules/brand.md` (única fuente de márgenes). `Hook` usa siempre la zona segura común.

## Guion aprobado por escenas (`253` palabras · `~94,9 s @ 160 ppm` / `~101,2 s @ 150 ppm`)

> **Voz completa aprobada (lectura seguida):**
> "La IA actual nació en 2017… gracias a un paper para traducir frases. Era un artículo científico de ocho investigadores de Google llamado 'Attention Is All You Need'. Querían traducir idiomas mejor y más rápido, y publicaron el estudio y su código para que cualquiera pudiera usarlo. Antes se usaban RNN: redes neuronales recurrentes. Leían una frase palabra por palabra, pasando un pequeño resumen a la siguiente. Como un teléfono escacharrado: en frases largas se perdía el principio, y no dejaban trabajar a la GPU en paralelo. El Transformer es un tipo de red neuronal diseñado para leer la frase entera de golpe, en vez de hacer fila. Usa self-attention: calcula qué palabras importan para entender a cada otra. Así distingue si 'banco' es de dinero… o del parque. Al poder paralelizar, entrenaron con ocho GPUs P100 en tres días y medio y batieron el récord inglés-francés. Pero no es magia: comparar cada palabra con todas escala al cuadrado, O de n cuadrado. Duplicar el texto multiplica el coste por cuatro. Al ser de código abierto, la industria lo adaptó: BERT para entender texto y GPT para generarlo. En dos años, GPT pasó de 117 millones de parámetros a 175 mil millones. Faltaba hacerlo útil para conversar: InstructGPT añadió feedback humano para seguir órdenes, y el 30 de noviembre de 2022 salió ChatGPT. Misma arquitectura de 2017, mucha más escala y alineación. La próxima vez que uses un chat de IA, ya sabes qué hay debajo. En ByteVsAI la desmontamos paso a paso."

*(Nota de tiempos: la columna `Tiempo (@150 ppm)` sirve como guía de montaje inicial; se ajustará al audio real una vez grabado/generado.)*

| Escena | Tiempo (@150 ppm) | Visual o demostración | Voz en off (aprobada) | Texto / subtítulos clave (ASS) | Hechos y criterios |
| --- | --- | --- | --- | --- | --- |
| **E-01** | `0.0–5.2 s` (`13` pal.) | Encabezado real de `arXiv:1706.03762` sobre `#0B0F14` con zoom rápido y resalte ámbar desde el fotograma 0. | "La IA actual nació en 2017… gracias a un paper para traducir frases." | **`Hook`:** `2017 → LA IA ACTUAL` · **Sub:** `Un paper para traducir frases` | `F-01`, `CA-01`, `CA-02` |
| **E-02** | `5.2–18.8 s` (`34` pal.) | Tarjeta del paper (`Attention Is All You Need` / *"La atención es todo lo que necesitas"*), `8 autores · Google`, tareas `EN → DE` y `EN → FR`, y referencia de código abierto en GitHub. | "Era un artículo científico de ocho investigadores de Google llamado 'Attention Is All You Need'. Querían traducir idiomas mejor y más rápido, y publicaron el estudio y su código para que cualquiera pudiera usarlo." | **`Code`:** `arXiv:1706.03762` · `tensorflow/tensor2tensor · Apache 2.0` | `F-01`, `F-09`, `CA-01`, `CA-05` |
| **E-03** | `18.8–34.8 s` (`40` pal.) | Diagrama cian paso a paso (`El → perro → cruzó → ... → él`) donde el resumen/memoria inicial se desvanece visualmente y la GPU aparece con solo 1 carril activo. | "Antes se usaban RNN: redes neuronales recurrentes. Leían una frase palabra por palabra, pasando un pequeño resumen a la siguiente. Como un teléfono escacharrado: en frases largas se perdía el principio, y no dejaban trabajar a la GPU en paralelo." | **`TechTag`:** `RNN` · **Métrica:** `Paso a paso: O(n)` | `F-02`, `CA-01`, `CA-05` |
| **E-04** | `34.8–51.6 s` (`42` pal.) | Bloque ámbar paralelo (toda la frase entra a la vez). Dos frases cortas con líneas de atención: `«El banco cerró sin dinero»` (`banco ↔ dinero`) y `«Me senté en el banco del parque»` (`banco ↔ parque`). | "El Transformer es un tipo de red neuronal diseñado para leer la frase entera de golpe, en vez de hacer fila. Usa self-attention: calcula qué palabras importan para entender a cada otra. Así distingue si 'banco' es de dinero… o del parque." | **`AITag`:** `TRANSFORMER` · **Métrica:** `Self-Attention · O(1) secuencial` | `F-01`, `F-02`, `CA-01`, `CA-05` |
| **E-05** | `51.6–58.8 s` (`18` pal.) | Ficha de resultados reales del paper sobre `#0B0F14` con acento verde `#22C55E` para el récord *single-model*. | "Al poder paralelizar, entrenaron con ocho GPUs P100 en tres días y medio y batieron el récord inglés-francés." | **`Code`:** `8× NVIDIA P100 · 3,5 días` · `EN-FR: 41.8 BLEU (single-model)` · `EN-DE: 28.4 BLEU` | `F-04`, `CA-01`, `CA-05` |
| **E-06** | `58.8–68.4 s` (`24` pal.) | Matriz cuadrada `n×n` de conexiones de atención llenándose rápido en rojo `#EF4444` para mostrar el crecimiento cuadrático. | "Pero no es magia: comparar cada palabra con todas escala al cuadrado, O de n cuadrado. Duplicar el texto multiplica el coste por cuatro." | **`Code`:** `Self-Attention: O(n²·d)` · `2× texto → ~4× coste` | `F-03`, `CA-01`, `CA-05` |
| **E-07** | `68.4–80.8 s` (`31` pal.) | Línea temporal `2018–2020`: `BERT (Oct 2018)` (entender) y barras de escala `GPT-1 (Jun 2018 · 117M)` → `GPT-2 (Feb 2019 · 1,5B)` → `GPT-3 (May 2020 · 175B)`. | "Al ser de código abierto, la industria lo adaptó: BERT para entender texto y GPT para generarlo. En dos años, GPT pasó de 117 millones de parámetros a 175 mil millones." | **Etiquetas:** `BERT · 2018` · `GPT-1: 117M` · `GPT-2: 1,5B` · `GPT-3: 175B` | `F-05`, `F-06`, `F-09`, `CA-01`, `CA-05` |
| **E-08** | `80.8–89.2 s` (`21` pal.) | Cierre de línea temporal `2022`: `InstructGPT (Mar 2022 · RLHF)` desembocando en `ChatGPT (30 Nov 2022)`. | "Faltaba hacerlo útil para conversar: InstructGPT añadió feedback humano para seguir órdenes, y el 30 de noviembre de 2022 salió ChatGPT." | **Etiquetas:** `Mar 2022 · InstructGPT (RLHF)` → `30 Nov 2022 · ChatGPT` | `F-07`, `F-08`, `CA-01`, `CA-05` |
| **E-09** | `89.2–101.2 s` (`30` pal.) | Tarjeta resumen final sobria con 3 líneas limpias (`Menlo` + acentos `#22D3EE` / `#F59E0B` / `#22C55E`) y cierre *ByteVsAI*. | "Misma arquitectura de 2017, mucha más escala y alineación. La próxima vez que uses un chat de IA, ya sabes qué hay debajo. En ByteVsAI la desmontamos paso a paso." | **`Code`:** `1. Paralelizar (Transformer, 2017)` / `2. Escalar (2018–20)` / `3. Alinear (2022)` · **CTA:** `ByteVsAI` | `CA-03`, `CA-05` |

## Recursos

| Recurso | Ruta o fuente | Disponible / pendiente | Procedencia y permiso de uso | Derivado previsto |
| --- | --- | --- | --- | --- |
| Encabezado `arXiv:1706.03762` | https://arxiv.org/abs/1706.03762 | Disponible (reconstrucción propia con atribución visible, no captura) | Paper público en arXiv (cita informativa). | `videos/origen-ia-transformer/img/e01.png` |
| Referencia `tensorflow/tensor2tensor` | https://github.com/tensorflow/tensor2tensor | Disponible (ficha en `E-02`) | Repositorio público Apache 2.0. | `videos/origen-ia-transformer/img/e02.png` |
| Diagrama RNN + GPU (`E-03`) | Gráfico propio HTML/CSS → PNG | Disponible | Producción propia ByteVsAI. | `videos/origen-ia-transformer/img/e03.png`, clip en `clips/e03.mp4` |
| Ejemplo *self-attention* `"banco"` (`E-04`) | Gráfico propio HTML/CSS → PNG | Disponible | Producción propia ByteVsAI. | `videos/origen-ia-transformer/img/e04.png`, clip en `clips/e04.mp4` |
| Ficha benchmarks + matriz `O(n²)` (`E-05`, `E-06`) | Reconstrucción propia desde `arXiv:1706.03762` | Disponible | Datos públicos del paper; gráfico propio. | `img/e05.png`, `img/e06.png` |
| Gráfica de escala GPT-1/2/3 y línea temporal `2018–2022` (`E-07`, `E-08`) | Gráfico propio desde `F-05`–`F-08` | Disponible | Producción propia ByteVsAI. | `img/e07.png`, `img/e08.png` |
| Pista de voz en off | TTS `edge-tts` (`es-ES-AlvaroNeural`, `+12%`), sin música | Disponible | Voz sintética generada con `audio/generate_tts.py`; mezcla en `audio/assemble_audio.py`. | `videos/origen-ia-transformer/audio/vo-master.wav` |
| Plantillas de subtítulos | `templates/subtitles-reels.ass`, `templates/subtitles-tiktok.ass` | Disponible | Proyecto ByteVsAI. | `subs/subtitles-reels.ass`, `subs/subtitles-tiktok.ass` (desde `subs/source-cues.json`) |

Guardar derivados en `videos/origen-ia-transformer/`; los originales de `assets/` son inmutables.

## Producción y adaptación

- **Capturas y gráficos:** generar en `1080×1920` (o recortables sin pérdida) respetando la zona segura común de `brand.md` para los diagramas centrales y evitar que texto/ejes caigan bajo la interfaz de Reels o TikTok.
- **Voz y mezcla:** grabar/generar la locución limpia (objetivo `~95 s` a ritmo ágil de `~160 ppm`), ajustar pausas y normalizar/verificar a `-14 LUFS ±1 LU` y `<= -1 dBTP`.
- **Fuente común de subtítulos:** crear un archivo base (guion aprobado + timestamps alineados al audio real, p. ej. con apoyo de `whisper` integrado en `ffmpeg-full` + revisión manual) y volcar el mismo texto/tiempos sobre las plantillas `templates/subtitles-reels.ass` y `templates/subtitles-tiktok.ass`.
- **Composición y másters:** quemar cada `.ass` con `/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg` sobre el montaje base para producir `master-reels.mp4` y `master-tiktok.mp4` (respetando `BorderStyle=3` opaco `&H00140F0B` según `MEMORY.md`).
- **Portadas:** generar una portada limpia opcional centrada en la zona segura común (`2017 → IA ACTUAL`), comprobando el recorte de cuadrícula/feed en la app antes de publicar.
- **Exportación y rutas finales:** aplicar `.agents/skills/export-reels/SKILL.md` → `outputs/reels/origen-ia-transformer-reels.mp4` y `.agents/skills/export-tiktok/SKILL.md` → `outputs/tiktok/origen-ia-transformer-tiktok.mp4`.

## Validación prevista

- **Dependencias y bloqueos:** ninguno para la producción (ejecutada el 2026-12-29). Pendiente solo la prueba en las apps reales (T-10) y la escucha humana completa antes de publicar.
- **Orden de ejecución (ejecutado):** voz TTS + gráficos HTML→PNG → audio y timestamps → subtítulos → másteres → exports con ambos skills → validación `CA-01`–`CA-06` (ver [tasks.md](tasks.md)). Correcciones aplicadas en la primera validación: objetivo TP `-1,6 dBTP` en la mezcla (el AAC subía el pico a `-0,97 dBTP`) y máscara de la barra de progreso con una franja del propio fotograma.
- **Comprobaciones a repetir si cambia guion, audio o composición:** `CA-01` (si cambia texto/datos), `CA-03` (si cambia duración), `CA-04` (si se reexporta), `CA-05` (si cambian subtítulos o gráficos), `CA-06` (si cambia voz o mezcla).

