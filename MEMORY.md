# ByteVsAI — Memoria del Proyecto

> Consultar este archivo **antes** de crear un nuevo vídeo y actualizarlo al cerrar cada producción o resolver un problema técnico.

## Estado del proyecto y entorno

- **Fecha de verificación:** 2026-12-29
- **FFmpeg:**
  - Build base: `ffmpeg 8.1.1` (`/opt/homebrew/bin/ffmpeg`, sin `drawtext`/`subtitles`/`ass`).
  - Build completa (*keg-only*): `ffmpeg-full 9.1_1` (`/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg`, `/opt/homebrew/opt/ffmpeg-full/bin/ffprobe`).
  - Códecs clave verificados: `libx264` (H.264), `aac` y `aac_at` (AAC).
  - Filtros clave verificados en `ffmpeg-full`: `ass`, `subtitles`, `drawtext`, `whisper` (`whisper.cpp 1.9.6`), `ebur128`, `loudnorm`, `scale` y `pad`.
  - Prueba de quemado `.ass` + export (`1080x1920`, H.264 `High`, `yuv420p`, `SAR 1:1`, `30 fps`, AAC `48 kHz`, estéreo) validada con `ffprobe` y decodificación completa (`ffmpeg -f null -`).
- **Fuentes disponibles:**
  - Seleccionadas para marca (verificadas con `fc-match` / `libass`): `SF Compact Display` (`Bold`/`Black`) y `Menlo` (`Regular`/`Bold`). Otras verificadas en `/Library/Fonts`: `Arial Unicode.ttf`.
- **Entorno Python/TTS (2026-12-30):** el Python de sistema (Homebrew, *externally-managed*) no tiene `edge_tts`. Usar el venv del repo `.venv/` (ignorado por Git) con `edge-tts` instalado: `.venv/bin/python videos/<id>/audio/generate_tts.py`. `assemble_audio.py` solo necesita la stdlib + FFmpeg.

## Flujo de producción consolidado

- **2026-12-29 — SDD:** cada nuevo vídeo se define con `spec.md`, se planifica con `plan.md` y se ejecuta/valida mediante `tasks.md` dentro de `videos/<id>/`. Plantillas en `templates/sdd/` y procedimiento en `.agents/skills/video-sdd/SKILL.md`.
- Los criterios de aceptación se enlazan con tareas y evidencias. La planificación terminada no implica un vídeo producido o validado. Los cambios de alcance actualizan primero la especificación y después los documentos y comprobaciones afectados.
- `MEMORY.md` conserva decisiones y aprendizajes reutilizables; los detalles de cada vídeo viven en sus documentos SDD. No se requiere aprobación rutinaria entre fases cuando la petición ya autoriza continuar.

## Decisiones de estilo consolidadas

- **2026-12-30 — Logo y título en apertura:** por petición del usuario, cada nuevo vídeo mostrará desde el fotograma 0 el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el título editorial definido en `spec.md`, integrados en el gancho y dentro de la zona segura común. Mantenerlos durante un tiempo legible definido en el plan. Criterio CA-08: comprobar el primer fotograma de ambos exports y la apertura en reproducción. Recurso localizado en `assets/`; no se modifica ni se reexportan vídeos anteriores con este cambio de configuración.

- **2026-12-30 — Dirección visual antes de producción completa:** el usuario solicita gráficos más elaborados y acepta dedicar más tiempo e iteración. HTML/CSS→PNG fue el método de las dos primeras producciones, no una obligación para vídeos futuros. Conservar paleta y tipografías, elegir técnica por escena y separar ilustraciones de texto/datos exactos.
- Para una dirección nueva o rediseño, preparar 2–3 fotogramas representativos y revisarlos con el usuario antes de extenderlos al resto. Registrar muestras, decisión y comparación final en `videos/<id>/direccion-visual.md` (plantilla en `templates/sdd/`), con criterio CA-07 en nuevas especificaciones. Una dirección ya aprobada puede reutilizarse con su evidencia; no se exige otra aprobación rutinaria.
- **Alcance de esta actualización:** revisados planes y registros de ambas producciones, además de los gráficos `modelos-razonamiento-inferencia/img/e03.png` y `origen-ia-transformer/img/e04.png`. Se añade el flujo de dirección visual; no se rediseñan ni reexportan los vídeos existentes ni se modifica su historial de validación. Sus métodos registrados describen lo que se hizo, no la política futura.

- **Subtítulos y textos:** flujo `ffmpeg-full` (`/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg`) + archivos `.ass` (ASS/SSA) con `libass`, manteniendo una única fuente de texto/timestamps y estilos/márgenes diferenciados para Instagram Reels y TikTok según `.agents/rules/brand.md`.
- **Identidad visual — Terminal Nítido:**
  - **Tipografía:** `SF Compact Display` (titulares/subtítulos en Bold) + `Menlo` (código, comandos y métricas). Nota de portabilidad: si en el futuro se versionan fuentes en el repo o se renderiza fuera de macOS, valorar fuentes abiertas equivalentes (p. ej. `Inter` + `JetBrains Mono`).
  - **Paleta (`Hex` → `ASS` `&H00BBGGRR`):**
    - Base / caja: `#0B0F14` → `&H00140F0B` (opaca en estilos `BorderStyle=3` para evitar costuras en `libass`)
    - Texto principal: `#F5F7FA` → `&H00FAF7F5`
    - Acento **Tech**: `#22D3EE` → `&H00EED322`
    - Acento **IA**: `#F59E0B` → `&H000B9EF5`
    - Error / fallo real: `#EF4444` → `&H004444EF`
    - Éxito / ganador: `#22C55E` → `&H005EC522`
  - **Plantillas base:** `templates/subtitles-reels.ass` y `templates/subtitles-tiktok.ass` (compensando `Outline`/`Shadow` en los márgenes para que la caja completa respete `brand.md`; `Hook` usa la zona segura común `x: 60–920, y: 250–1440`).
<!-- Pendiente: ritmo, música/LUFS por género, estilo de transiciones, etc. -->

## Vídeos producidos

| ID | Tema | Estado | Aprendizajes |
| :--- | :--- | :--- | :--- |
| `origen-ia-transformer` | Origen de la IA actual desde el algoritmo Transformer (2017–2022) | producido (exports validados 2026-12-29; sin publicar, pendiente T-10) | SDD en `videos/origen-ia-transformer/`; 9 hechos verificados (`F-01`–`F-09`). Producción: TTS `edge-tts` (`es-ES-AlvaroNeural +12%`, `96,17 s`, `-14,03 LUFS`, TP máster `-1,60` / export `-1,57 dBTP`), gráficos HTML/CSS→PNG (`img/e01–e09.png`), subtítulos por `WordBoundary` (`subs/`), composición con `compose_and_export.py`. Exports: `outputs/reels/origen-ia-transformer-reels.mp4` y `outputs/tiktok/origen-ia-transformer-tiktok.mp4` (`96,167 s`, H.264 High/BT.709/30 fps/AAC 48 kHz, decodificación OK). Pendiente: escucha humana completa y prueba como borrador en las apps reales; la cabecera del paper es reconstrucción propia, no captura. |

| `modelos-razonamiento-inferencia` | Modelos de razonamiento: gastar cómputo en inferencia y enrutado (Short/Reel/TikTok) | producido (exports validados 2026-12-30; sin publicar, pendiente prueba en apps reales) | SDD en `videos/modelos-razonamiento-inferencia/`; guion del usuario (`131` palabras, `E-01`–`E-05`), hechos `F-01`–`F-06` verificados (OpenAI o1, Snell et al. arXiv:2408.03314, DeepSeek-R1 arXiv:2501.12948, Wei et al. arXiv:2201.11903, Anthropic *routing*). Sin cifras de precio/latencia inventadas: barras cualitativas ilustrativas. Voz TTS `48,37 s` (`-14,04 LUFS`, TP export `-1,55 dBTP`), gráficos HTML→PNG, subtítulos por `WordBoundary` (24 cues). Exports `outputs/{reels,tiktok}/modelos-razonamiento-inferencia-*.mp4` validados (`ffprobe`/decodificación/`loudnorm`/revisión visual). Método: pipeline determinista HTML+FFmpeg (no vídeo generativo) para no deformar texto/diagramas. |

| `ventana-contexto-memoria` | Ventana de contexto, memoria externa y recuperación | producido (2026-12-30), validación técnica completa; escucha/prueba en apps pendientes | 50,4 s; dirección visual tridimensional aprobada, 4 ilustraciones, 12 planos, 26 cues; logo/título desde frame 0. Audio -14,04 LUFS / -1,56 dBTP. SDD y evidencias en `videos/ventana-contexto-memoria/`; ver T-09. |

| `mixture-of-experts` | MoE: gigante que solo enciende una parte (Short/Reel/TikTok) | producido (exports validados 2026-12-30; sin publicar, pendientes escucha humana y prueba en apps) | SDD en `videos/mixture-of-experts/` incl. `direccion-visual.md` (aprobada por el usuario). Hechos `F-01`–`F-06` (Shazeer 2017, Switch, Mixtral 47B/13B, DeepSeek-V3 671B/37B). Dirección **vectorial SVG exacta** aprobada: la generación de imágenes falló por saldo vacío en los 3 modelos; logotipo real + título editorial desde el fotograma 0 (CA-08 verificado en ambos exports, `evidencias/frame0-*.png`). Voz TTS a `+20%` (guion de 158 palabras → `50,89 s` sin cortar frases; `-14,05 LUFS`, TP export `-1,59 dBTP`), subtítulos por `WordBoundary` (26 cues). Exports `outputs/{reels,tiktok}/mixture-of-experts-*.mp4` validados (`ffprobe`/decodificación/`loudnorm`/revisión visual y comparativa con muestras CA-07). |

## Errores conocidos y soluciones aplicadas

- **2026-12-30 — Voz de `ventana-contexto-memoria`:** ejecución en sandbox sin resolución DNS; petición de acceso de red rechazada por revisión automática porque enviaría el guion a `speech.platform.bing.com` sin consentimiento específico. Tras el «procede» del usuario a la solicitud concreta de autorización, se reintentó con acceso de red autorizado y se generó la voz. Incidencia resuelta sin sustituir el destino.

## Producciones en curso

- **`ventana-contexto-memoria` (2026-12-30):** producido, exports validados técnicamente; pendiente escucha humana y prueba en apps (T-09). Usuario aprobó dirección v1 y envío TTS mediante «procede». Duración 50,4 s; audio final -14,04 LUFS / -1,56 dBTP; 4 ilustraciones generadas con imagegen, 12 planos/reencuadres, 26 cues ASS y logo/título originales desde frame 0 durante 4,8 s. Exports `outputs/reels/ventana-contexto-memoria-reels.mp4` y `outputs/tiktok/ventana-contexto-memoria-tiktok.mp4`. Evidencias y SDD en `videos/ventana-contexto-memoria/`. La sesión pudo inspeccionar imágenes, no percibir el audio retornado por Video Understanding; CA-06 queda pendiente de escucha. Sin publicar.

## Incidencias históricas resueltas

- **`libass` `BorderStyle=3` con alpha + cambios de color inline:** genera franjas verticales más oscuras por solapamiento entre spans. **Solución:** usar `OutlineColour` opaco (`&H00140F0B`) en los estilos con caja (`SubtitleBox`, `Hook`, `TechTag`, `AITag`, `Code`) y `Default` con `BorderStyle=1` (`Outline=5, Shadow=2`) cuando se quiera estética limpia sin caja.
- **Metadatos `BT.709` en `libx264` desde entrada sin etiquetar:** pasar solo `-color_primaries`/`-color_trc`/`-colorspace` deja `color_transfer=unknown` y `color_primaries=unknown`. **Solución:** añadir `out_color_matrix=bt709:out_range=tv` en `scale` y `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv` en `-vf` junto a los flags de codificación (solo para fuentes SDR; aplicar *tone mapping* previo en HDR).
- **Pico verdadero tras AAC (`origen-ia-transformer`, 2026-12-29):** un WAV a `TP=-1,0 dBTP` produjo un export con `input_tp=-0,97 dBTP` (incumple `<= -1`). **Solución:** objetivo de mezcla `loudnorm … TP=-1.6` en `assemble_audio.py`; el export quedó en `-1,57 dBTP` con `-14,03 LUFS`. Medir siempre el export final, no solo el máster WAV.
- **Barra de progreso animada en `compose_and_export.py`:** `drawbox` con `w='…min(t/T,1)'` no evalúa el ancho por fotograma (barra estática), y enmascarar el desbordamiento con un `drawbox` sólido dejaba una costura oscura sobre el degradado. **Solución que funciona:** barra emisora por `overlay` desplazada y máscara con una franja recortada del propio fotograma (`crop=60:6:0:236` + `overlay=0:236`), sin costura.

## Mantenimiento de configuración — 2026-12-29

- Corregida la cabecera YAML de `export-tiktok` y cerrados los bloques Markdown de ambos skills.
- Activada la regla de marca con `trigger: always_on`; `AGENTS.md` exige leerla junto a esta memoria e incluye las instrucciones de Context7.
- Centralizados los márgenes en `brand.md`, con valores conservadores tomados de las referencias previas. Son convenciones internas pendientes de validación en las interfaces reales.
- Los skills distinguen composición del máster y codificación final; fijan perfil, FPS y canales, evitan sobrescrituras e incluyen validación y registro de resultados.
- La referencia de audio de Reels se aplica a ambos exports como objetivo interno: `-14 LUFS ±1 LU`, pico verdadero máximo `-1 dBTP`.
- Eliminada la equivalencia entre duración y elegibilidad para monetización; verificar requisitos vigentes cuando una producción tenga ese objetivo.
- Actualizados `export-reels` y `export-tiktok` para usar `ffmpeg-full`, etiquetado explícito SDR `BT.709` (`tv`) y medición de sonoridad con `loudnorm=I=-14:TP=-1:LRA=11:print_format=json`.
- Inicializado repositorio Git (`main`) con `.gitignore` para excluir artefactos multimedia pesados y archivos temporales.
- Pendiente: validar visualmente los márgenes reales en las apps de Instagram Reels y TikTok (primera prueba con un vídeo real). Esta corrección no produce un vídeo final.
