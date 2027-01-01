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

- **2026-12-30 — Tarjeta inicial de logo y título:** por petición del usuario, cada nuevo vídeo abre con una tarjeta inicial dedicada **solo** al logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y al título editorial definido en `spec.md` (sin gancho ni subtítulos sobre ella), dentro de la zona segura común y ya visible en el fotograma 0. Duración breve definida en el plan (orientativo `1,5–2,5 s`, suficiente para leer ambos); tras la tarjeta, el gancho empieza de inmediato y antes de los 3 s. Criterio CA-08: comprobar el fotograma 0, la duración de la tarjeta y el inicio del gancho (< 3 s) en ambos exports y la apertura en reproducción. Esta decisión sustituye a la integración logo+título dentro de la escena del gancho; se aplica a vídeos nuevos sin reexportar los anteriores (MoE y ventana conservan su historial). Recurso localizado en `assets/`; no se modifica.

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

| `fin-del-transformer-puro` | ¿El fin del Transformer puro? Atención dispersa, subcuadráticas e híbridos | producido (exports validados 2026-12-30; sin publicar, pendientes escucha humana y prueba en apps) | SDD en `videos/fin-del-transformer-puro/` incl. `direccion-visual.md` (reutiliza la dirección vectorial aprobada en MoE, sin muestras nuevas). Hechos `F-01`–`F-06` (Longformer/BigBird, Mamba, Jamba, FlashAttention, retrieval heads). **Primer vídeo con tarjeta inicial dedicada** de `2,0 s` solo logo + título (CA-08 verificado en ambos exports: fotograma 0 = tarjeta, gancho en `t=2,0 s`); voz/subtítulos desplazados `+2,0 s` al componer (`adelay` + `CARD_OFFSET` en `subs/build_subs.py`). Voz TTS `+20%`: `50,80 s` de voz → `52,798 s` totales, `-14,04 LUFS`, TP export `-1,57 dBTP`; 26 cues. Exports `outputs/{reels,tiktok}/fin-del-transformer-puro-*.mp4` validados. Corregidos en revisión: bloque de `E-04` fuera del lienzo SVG y nota de `E-03` más ancha que el margen TikTok. |

| `harness-agentes-navegador` | Agentes con navegador y herramientas: el harness es el cuello de botella | producido (exports validados 2026-12-31; sin publicar, pendientes escucha humana y prueba en apps) | SDD en `videos/harness-agentes-navegador/` incl. `direccion-visual.md` (material aportado por el usuario en `tmp/byte-vs-ai-harness-imagenes/`, guía copiada a `guia-de-montaje.md`). Hechos `F-01`–`F-05` (Anthropic/OpenAI agents, *Lost in the Middle*, *specification gaming*). Montaje según la guía: 8 planos con zoom lento `100→108 %` (`zoompan` desde imagen 2× en `compose_and_export.py`), tarjeta inicial de `2,0 s` solo logo+título (CA-08 en ambos exports), voz TTS `+16%` segmentada por plano (`52,594 s` totales, `-14,05 LUFS`, TP export `-1,56 dBTP`), 24 cues con offset. Re-producido en v2 con los frames limpios reentregados por el usuario (sin contador/tiempos quemados ni franja que cubrir; `img/prepare_images.py` solo copia/verifica), subtítulos `Default` de vuelta tras la banda libre verificada. Exports `outputs/{reels,tiktok}/harness-agentes-navegador-*.mp4` validados. |

| `prompting-vs-rag` | Prompting vs. RAG: cuándo basta el prompt y cuándo toca recuperar | producido (exports validados 2026-12-31; sin publicar, pendientes escucha humana y prueba en apps) | SDD en `videos/prompting-vs-rag/` incl. `direccion-visual.md`. Material aportado en `tmp/prompting_vs_rag/` (el `.zip` homónimo traía contenidos rotados y se descartó por instrucción del usuario; orden verificado por títulos: 01 portada → 02 comparativa → 03 matriz → 04 orden correcto). Hechos `F-01`–`F-05` (guías OpenAI de prompting/fine-tuning, Lewis et al. RAG). Montaje con movimientos de la guía aprobados por el usuario (`zoompan` por tramo: zoom al bloque rojo, paneo L→R, zoom con deriva por columna, cierre estático con cola de `1,5 s`), tarjeta inicial de `2,0 s` solo logo+título (CA-08 en ambos exports), voz TTS `+16%` (`50,600 s` totales, `-14,01 LUFS`, TP export `-1,55 dBTP`), 22 cues `SubtitleBox` con offset. Sin barra de progreso del pipeline en este vídeo (los frames ocupan la zona superior y cruzaba textos). Exports `outputs/{reels,tiktok}/prompting-vs-rag-*.mp4` validados. |

| `cuando-compensa-fine-tuning` | Cuándo compensa fine-tuning frente a RAG / prompting | producido (exports validados 2027-01-01; sin publicar, pendientes escucha humana y prueba en apps) | SDD en `videos/cuando-compensa-fine-tuning/` incl. `direccion-visual.md`. Imágenes aportadas `tmp/1.jpeg`–`4.jpeg` en orden verificado por contenido; decisiones (reparto voz↔imagen, título exacto, movimientos de la guía del usuario y `SubtitleBox`) consultadas y aprobadas antes de producir. Ritmo: **mínimo ~8 s por plano** implementado en la mezcla (`MIN_SCENE_DUR=8.0` con relleno de silencio en `assemble_audio.py`, plan reproducible) + TTS `+10%` → `48,167 s` totales (tarjeta `2,0 s` solo logo+título, CA-08 en ambos exports; planos de 10,7/12,9/14,0/8,5 s). Movimientos por tramo con `zoompan`: zoom centrado, corte seco + paneo por columnas, zoom con deriva al bloque de reentrenamiento, cierre estático. Audio `-14,04 LUFS`, TP export `-1,53 dBTP`; 19 cues con offset. Sin barra de progreso (frames ocupan la zona superior). Exports `outputs/{reels,tiktok}/cuando-compensa-fine-tuning-*.mp4` validados. |

| `datos-sinteticos-colapso` | Datos sintéticos y colapso de modelos (*model collapse*) | producido v3 según guía original del usuario (exports validados 2027-01-01; sin publicar, pendientes escucha humana y prueba en apps) | SDD en `videos/datos-sinteticos-colapso/` incl. `direccion-visual.md`. Imágenes aportadas `tmp/1.jpeg`–`3.jpeg` en orden verificado por contenido (bucle → comparativa reales/sintéticos → regla/checklist); hechos `F-01`–`F-04` (Shumailov et al., arXiv:2305.17493). **Re-producido por desincronización de subtítulos:** la versión con mínimo de 14 s/plano estiraba los cues sobre los silencios; la v3 sigue la guía original del usuario (3 tramos, fundido rápido solo al entrar en el tramo 2, cortes secos en el resto), ritmo natural `+10%`→`+0%` sin rellenos y cues capados a +0,35 s tras su última palabra. Tarjeta de `2,0 s` solo logo+título (CA-08 en ambos exports), voz `51,05 s` → `53,033 s` totales, `-14,06 LUFS`, TP export `-1,59 dBTP`; 20 cues `SubtitleBox` con offset. Sin barra de progreso (frames ocupan la zona superior). Exports `outputs/{reels,tiktok}/datos-sinteticos-colapso-*.mp4` validados. |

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
