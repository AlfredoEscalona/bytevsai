# Plan de producción — modelos-razonamiento-inferencia

- Revisión de especificación utilizada: [spec.md](spec.md) (`r1`, 2026-12-30)
- Enfoque narrativo y demostración: arco Tech vs IA directo y con evidencia visual propia: (1) el eje cambia de entrenar (`training`) a responder (`inference`); (2) contraste «1 pase directo» vs. «cadena de pasos internos que comprueba y corrige»; (3) la factura: más tokens = más latencia y coste por consulta (comparación cualitativa, sin cifras inventadas); (4) el enrutado como solución de ingeniería (dos carriles); (5) remate de marca «pensar más no es gratis».
- Decisiones visuales específicas del vídeo:
  - Estética **Terminal Nítido** consolidada en `MEMORY.md`: fondo `#0B0F14`, tipografía `SF Compact Display` + `Menlo`, acento previo/clásico `#22D3EE`, acento IA nueva `#F59E0B`, coste/aviso `#EF4444`, mejora/precisión `#22C55E`.
  - `1080×1920`, contenido dentro de la zona segura común (`x: 60–920, y: 250–1440`) y reserva inferior para subtítulos `.ass`; cambio visual por escena con fades cortos de `compose_and_export.py` y barra de progreso.
- Voz e idioma: español. TTS `edge-tts` (`es-ES-AlvaroNeural`, `+12%`) con `WordBoundary` por palabra; sin música. Mezcla con `loudnorm` a `-14 LUFS` y objetivo TP `-1,6 dBTP` (margen para AAC, aprendizaje del vídeo anterior).
- Subtítulos: fuente común desde `audio/timeline.json` (`subs/build_subs.py`, cues curados por rangos de palabra) y volcado a `templates/subtitles-reels.ass` / `templates/subtitles-tiktok.ass` con `ffmpeg-full` (`ass`/`libass`). Márgenes según `.agents/rules/brand.md` (única fuente).
- Método de gráficos: HTML/CSS propios renderizados a PNG `1080×1920` con Chrome headless (`img/render_scenes.py`), igual que `origen-ia-transformer`. No se usan modelos de vídeo generativos para estas escenas: llevan texto y diagramas que se deformarían; la animación es el montaje FFmpeg (fades entre escenas, barra de progreso).

## Guion por escenas (guion del usuario; `131` palabras)

> **Voz completa (lectura seguida):**
> "Durante años, la carrera de la IA fue entrenar modelos más grandes. Ahora el cambio está en gastar cómputo cuando responden. Un modelo clásico escupe la respuesta de golpe, como un reflejo. Un modelo de razonamiento dedica tokens internos a comprobar pasos, descartar rutas y corregir errores antes de hablarte. En problemas de lógica, código o matemáticas, ese pensar más sube mucho la precisión. El problema es la factura: más tokens generados significan más latencia y más coste por consulta. Por eso la ingeniería real ya no es solo pedir el modelo más pesado. Es enrutar: mandar lo simple a un modelo barato y reservar el razonamiento profundo para lo que de verdad lo exige. Pensar más no es gratis: es cómputo en inferencia. En ByteVsAI la desmontamos paso a paso."

*(Los tiempos orientativos de las notas del usuario se ajustarán al audio real de `audio/timeline.json` tras generar la voz.)*

| Escena | Tiempo real (`timeline.json`) | Visual o demostración | Voz en off | Texto / subtítulos clave (ASS) | Hechos y criterios |
| **E-01** | `0,10–8,07 s` | Dos carriles `TRAINING` (apagado/atenuado) vs. `INFERENCE` (ámbar, activo) con el titular gancho desde el fotograma 0. | "Durante años, la carrera de la IA fue entrenar modelos más grandes. Ahora el cambio está en gastar cómputo cuando responden." | **Hook:** `GASTAR CÓMPUTO AL RESPONDER` · **Sub:** `training → inference` | `F-01`, `CA-01`, `CA-02` |
| **E-02** | `8,07–19,50 s` | Fila superior: `1 pase directo → respuesta` (reflejo). Fila inferior: cadena de pasos internos `comprueba → descarta → corrige → responde`. | "Un modelo clásico escupe la respuesta de golpe, como un reflejo. Un modelo de razonamiento dedica tokens internos a comprobar pasos, descartar rutas y corregir errores antes de hablarte." | Etiquetas: `CLÁSICO · 1 PASE` / `RAZONAMIENTO · TOKENS INTERNOS` | `F-01`, `F-03`, `F-04`, `CA-01`, `CA-05` |
| **E-03** | `19,50–30,69 s` | Barras comparativas cualitativas (precisión ↑ en verde; latencia ↑ y coste ↑ en rojo) respuesta directa vs. razonamiento. Sin cantidades inventadas. | "En problemas de lógica, código o matemáticas, ese pensar más sube mucho la precisión. El problema es la factura: más tokens generados significan más latencia y más coste por consulta." | Etiquetas: `PRECISIÓN`, `LATENCIA`, `COSTE / CONSULTA` · nota «comparación ilustrativa» | `F-02`, `F-04`, `F-05`, `CA-01`, `CA-05` |
| **E-04** | `30,69–41,35 s` | Esquema de router: consulta entrante → carril simple (modelo barato/rápido) y carril difícil (razonamiento profundo). | "Por eso la ingeniería real ya no es solo pedir el modelo más pesado. Es enrutar: mandar lo simple a un modelo barato y reservar el razonamiento profundo para lo que de verdad lo exige." | Etiquetas: `CONSULTA` → `SIMPLE → BARATO` / `DIFÍCIL → RAZONAR` | `F-06`, `CA-01`, `CA-03`, `CA-05` |
| **E-05** | `41,35–48,37 s` | Tarjeta de remate con la firma ByteVsAI y las dos ideas (`pensar = tokens`, `tokens = coste`). | "Pensar más no es gratis: es cómputo en inferencia. En ByteVsAI la desmontamos paso a paso." | **CTA:** `ByteVsAI` · línea `pensar ≠ gratis` | `F-05`, `F-06`, `CA-03`, `CA-05` |

## Recursos

| Recurso | Ruta o fuente | Disponible / pendiente | Procedencia y permiso de uso | Derivado previsto |
| --- | --- | --- | --- | --- |
| Guion por escenas | Aportado por el usuario (2026-12-30) | Disponible | Texto del usuario para ByteVsAI. | `audio/vo_segments.json` |
| Fuentes de hechos `F-01`–`F-06` | URLs en [spec.md](spec.md) | Disponible (200 OK el 2026-12-30) | Papers/publicaciones primarias citadas en pantalla cuando aplica. | Citas en gráficos (`arXiv:2408.03314`, etc.) |
| Gráficos de escena `E-01`–`E-05` | HTML/CSS propios → PNG | Pendiente de renderizar | Producción propia ByteVsAI. | `img/e01.png`–`e05.png` |
| Pista de voz en off | TTS `edge-tts` (`es-ES-AlvaroNeural +12%`) | Pendiente de generar | Voz sintética (mismo criterio que el vídeo anterior); sin música. | `audio/vo-master.wav` |
| Plantillas de subtítulos | `templates/subtitles-reels.ass`, `templates/subtitles-tiktok.ass` | Disponible | Proyecto ByteVsAI. | `subs/subtitles-reels.ass`, `subs/subtitles-tiktok.ass` |

Guardar derivados en `videos/modelos-razonamiento-inferencia/`; los originales de `assets/` son inmutables.

## Producción y adaptación

- **Orden:** generar voz y timeline → cues de subtítulos → gráficos y montaje base → másters por plataforma → exports con `export-reels` / `export-tiktok` → validación `CA-01`–`CA-06`.
- **Composición:** `compose_and_export.py` con `ffmpeg-full`: clips por escena desde PNG, concat, barra de progreso (máscara con franja del propio fotograma, aprendizaje anterior), ASS por plataforma y export final con el comando exacto de los skills.
- **Rutas finales:** `outputs/reels/modelos-razonamiento-inferencia-reels.mp4` y `outputs/tiktok/modelos-razonamiento-inferencia-tiktok.mp4`.

## Validación prevista

- Revisión cruzada guion/gráficos/`F-01`–`F-06` (CA-01), fotogramas `0–3 s` (CA-02), duración con `ffprobe` (CA-03), inspección técnica + decodificación (CA-04), revisión visual por escena y plataforma (CA-05) y `loudnorm` JSON sobre el export final (CA-06).
- **Comprobaciones a repetir si cambia guion, audio o composición:** CA-01 (texto/datos), CA-03 (duración), CA-04 (reexportación), CA-05 (subtítulos/gráficos), CA-06 (voz/mezcla).
- Pendiente tras la validación local: escucha humana completa y prueba como borrador en las apps reales de Reels y TikTok (T-08); no publicar sin esa revisión.
