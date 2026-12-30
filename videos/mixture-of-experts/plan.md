# Plan de producción — mixture-of-experts

- Revisión de especificación utilizada: [spec.md](spec.md) (`r1`, 2026-12-30)
- Título editorial exacto: **MoE: gigante, pero solo enciende una parte** (desde el fotograma 0, junto al logo original)
- Enfoque narrativo y demostración: (1) gancho — un gigante que no enciende todo su «cerebro» al responder; (2) contraste con el modelo denso (todo activo siempre; analogía del hospital para un ibuprofeno); (3) el router como recepcionista que activa 2–3 expertos por token; (4) la factura real: cómputo por token pequeño, pero VRAM completa y riesgo de mal balanceo; (5) remate «menos fuerza bruta, más especialización» con la firma.
- Apertura (CA-08): logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` (sin redibujar ni deformar) arriba a la izquierda dentro de la zona segura común y título editorial exacto a su derecha, ambos desde el fotograma 0 y visibles durante toda `E-01` (≥ 4 s de lectura; la escena dura ~8 s). Sin fundido de entrada. La muestra `visual/e01-muestra-v1.png` reproduce esta composición.
- Dirección visual: ver [direccion-visual.md](direccion-visual.md). Orden: muestras → revisión del usuario → gráficos restantes → montaje. Mientras se revisa el estilo avanzan voz (T-06), subtítulos y verificación de hechos.
- Voz: español, TTS `edge-tts` `es-ES-AlvaroNeural` a `+20%` (ajuste para cumplir `45–55 s` sin cortar el guion; se registra la duración real). Sin música. Mezcla `loudnorm` a `-14 LUFS`, objetivo TP `-1,6 dBTP`.
- Subtítulos: fuente común desde `timeline.json` (cues curados por palabra) → `templates/subtitles-{reels,tiktok}.ass` con `ffmpeg-full`. Márgenes según `brand.md`.
- Composición: clips por escena + barra de progreso + ASS por plataforma con `compose_and_export.py`, y capa de apertura (logo + título) desde el fotograma 0 en ambas plataformas. Exports con los skills `export-reels` / `export-tiktok` a `outputs/{reels,tiktok}/mixture-of-experts-*.mp4`.

## Guion por escenas (guion del usuario; `158` palabras)

> "Un modelo de IA puede ser gigante y, aun así, no encender todo el cerebro cada vez que te responde. Ese truco se llama Mixture of Experts, o MoE. En un modelo denso tradicional, cada palabra que procesa pasa por todos sus parámetros. Es como pedirle a un hospital entero que se reúna en una sala solo para recetarte un ibuprofeno. Con MoE, la red se divide en especialistas. Delante hay un router, una especie de recepcionista, que decide qué dos o tres expertos son los más adecuados para cada token y deja el resto apagado. Así tienes el conocimiento acumulado de un gigante, pero en cada paso solo pagas el cómputo de un modelo mucho más pequeño. El truco no es gratis: todos esos expertos siguen ocupando memoria VRAM, aunque no trabajen, y si el router reparte mal el tráfico, el rendimiento se resiente. Menos fuerza bruta y más especialización. En ByteVsAI la desmontamos paso a paso."

*(Tiempos orientativos de las notas del usuario; los reales serán los de `audio/timeline.json` tras generar la voz.)*

| Escena | Tiempo orientativo | Visual o demostración | Voz en off | Texto / subtítulos clave | Hechos y criterios |
| --- | --- | --- | --- | --- | --- |
| **E-01** | `0–8 s` | Red neuronal física grande con solo unos pocos nodos encendidos en ámbar y el resto en sombra; logo + título editorial desde el fotograma 0. | "Un modelo de IA puede ser gigante y, aun así, no encender todo el cerebro cada vez que te responde. Ese truco se llama Mixture of Experts, o MoE." | **Título:** `MoE: gigante, pero solo enciende una parte` · gancho `apenas enciende nada` | `F-01`, `F-05`, CA-02, CA-08 |
| **E-02** | `8–20 s` | Contraste denso vs. analogía: todos los bloques encendidos a la vez para una tarea mínima («hospital entero para un ibuprofeno»): ilustración con todos los nodos/módulos activos. | "En un modelo denso tradicional, cada palabra que procesa pasa por todos sus parámetros. Es como pedirle a un hospital entero que se reúna en una sala solo para recetarte un ibuprofeno." | Etiquetas: `DENSO · TODO ACTIVO` | `F-05`, CA-01, CA-05, CA-07 |
| **E-03** | `20–32 s` | Token entrando a un router/recepción que enciende 2–3 caminos hacia especialistas; el resto apagado. | "Con MoE, la red se divide en especialistas. Delante hay un router, una especie de recepcionista, que decide qué dos o tres expertos son los más adecuados para cada token y deja el resto apagado." | Etiquetas exactas: `TOKEN → ROUTER` · `2–3 EXPERTOS ENCENDIDOS` | `F-01`, `F-02`, `F-03`, CA-01, CA-07 |
| **E-04** | `32–45 s` | Factura real: memoria/VRAM con todos los expertos presentes (ocupada) frente a cómputo por token bajo (pocos activos). Esquema cualitativo rotulado. | "Así tienes el conocimiento acumulado de un gigante, pero en cada paso solo pagas el cómputo de un modelo mucho más pequeño. El truco no es gratis: todos esos expertos siguen ocupando memoria VRAM, aunque no trabajen, y si el router reparte mal el tráfico, el rendimiento se resiente." | Etiquetas: `VRAM · TODOS LOS EXPERTOS` / `CÓMPUTO/TOKEN · SOLO 2–3` · ejemplo atribuido `DeepSeek-V3: 671B totales · 37B activos` (`F-04`) | `F-03`, `F-04`, `F-06`, CA-01, CA-07 |
| **E-05** | `45 s–cierre` | Remate sobrio con la firma y la idea final. | "Menos fuerza bruta y más especialización. En ByteVsAI la desmontamos paso a paso." | **CTA:** `ByteVsAI` · `menos fuerza bruta, más especialización` | CA-03, CA-05, CA-07 |

## Dirección visual

- Propuesta y decisión: [direccion-visual.md](direccion-visual.md).
- Muestras elegidas: `E-01` (apertura con logo + título), `E-03` (router, escena explicativa central) y `E-04` (VRAM, tipo de escena distinto: coste/hecho concreto).
- Orden: muestras → revisión de estilo del usuario → gráficos restantes (`E-02`, `E-05` y variantes) → montaje → comparación final con las muestras (CA-07).
- Mientras se revisa el estilo avanzan: voz y medida de duración (T-06), cues de subtítulos, exports de prueba si aplica.

## Recursos

| Recurso | Ruta o fuente | Disponible / pendiente | Procedencia y permiso de uso | Derivado previsto |
| --- | --- | --- | --- | --- |
| Guion por escenas | Aportado por el usuario (2026-12-30) | Disponible | Texto del usuario para ByteVsAI. | `audio/vo_segments.json` |
| Logo ByteVsAI | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` (`1600×1600`) | Disponible | Recurso de marca del usuario; original inmutable, sin redibujar. | Capa de apertura en cada export (fotograma 0) |
| Fuentes de hechos `F-01`–`F-06` | URLs en [spec.md](spec.md) | Disponible (200 OK, 2026-12-30) | Papers primarios citados en gráficos cuando se usa una cifra. | Citas en `E-03`/`E-04` |
| Ilustraciones de escena | Generación de imagen (mundo v1) | Muestras en curso | Producción propia con prompts registrados en `visual/generacion-v1.json`; no son evidencias reales. | `visual/e01-art-v1.png`, `e03-art-v1.png`, `e04-art-v1.png` |
| Capas exactas (texto, etiquetas, conexiones) | Composición FFmpeg/drawtext sobre las ilustraciones | Pendiente de componer muestras | Producción propia. | `visual/*-muestra-v1.png` |
| Pista de voz en off | TTS `edge-tts` (`es-ES-AlvaroNeural`, `+20%`) | Independiente de la revisión visual: en curso | Voz sintética, sin música (mismo criterio del proyecto). | `audio/vo-master.wav` |
| Plantillas de subtítulos | `templates/subtitles-reels.ass`, `templates/subtitles-tiktok.ass` | Disponible | Proyecto ByteVsAI. | `subs/subtitles-reels.ass`, `subs/subtitles-tiktok.ass` |

Guardar derivados en `videos/mixture-of-experts/`; `assets/` es inmutable.

## Producción y adaptación

- **Capturas o pruebas:** muestras `visual/*-muestra-v1.png` (1080×1920 con logo/título y subtítulo de muestra) revisadas a tamaño móvil antes de producir el resto.
- **Voz y mezcla:** TTS + `assemble_audio.py` (loudnorm dos pasadas, TP objetivo `-1,6`); verificar duración `45–55 s` y, si no cabe, ajustar el ritmo (registrar el cambio) sin cortar frases.
- **Fuente común de subtítulos:** `build_subs.py` desde `timeline.json` con cues curados por rangos de palabra.
- **Composición y másteres:** clips por escena desde el arte aprobado + capas exactas (logo/título en `E-01`, etiquetas y conexiones) + barra de progreso + ASS por plataforma; reencuadres/movimiento suave sobre las ilustraciones cuando aporte (sin deformar textos).
- **Exports:** skills `export-reels` / `export-tiktok` → `outputs/reels/mixture-of-experts-reels.mp4`, `outputs/tiktok/mixture-of-experts-tiktok.mp4`.

## Validación prevista

- CA-01 revisión cruzada; CA-02/CA-08 fotograma 0 y apertura en reproducción de ambos exports; CA-03 duración real; CA-04 `ffprobe` + decodificación; CA-05 márgenes por plataforma; CA-06 `loudnorm` sobre el export final; CA-07 comparación escenas finales vs. muestras aprobadas.
- Repetir las comprobaciones afectadas si cambia guion, audio, dirección visual o composición.
- Pendiente tras la validación local: escucha humana completa y prueba como borrador en las apps reales (no publicar sin esa revisión). Si una herramienta de generación no está disponible, registrar la limitación y proponer alternativa concreta sin rebajar el acabado.
