# Especificación — datos-sinteticos-colapso

- Estado del vídeo: producido (tarjeta, montaje por planos y exports generados y validados el 2027-01-01, con fotograma 0 y gancho < 3 s verificados en ambos; pendiente solo escucha humana y prueba en apps reales antes de publicar)
- Fecha y revisión: 2027-01-01 · r1
- Petición y alcance autorizado: producir «Datos sintéticos y colapso de modelos» con el guion del usuario y sus imágenes `tmp/1.jpeg`–`3.jpeg`, con el proceso SDD vigente (tarjeta inicial dedicada). El usuario autorizó mejorar la guía de montaje si era mejor opción («sobre la guía de montaje si tienes algo mejor pues eres libre de hacerlo») y ubicar los subtítulos en la zona inferior segura. Publicación no autorizada.
- **Título editorial exacto (tarjeta inicial, fotograma 0): Datos sintéticos y colapso de modelos**
- Tema y objetivo observable: explicar por qué entrenar modelos en bucle con datos generados por IA degrada la diversidad y provoca *model collapse*, y cómo usar datos sintéticos sin perder el ancla real (filtro humano/de verificación, cero bucles ciegos).
- Audiencia y conocimiento previo: público que entrena o consume modelos y oye hablar de datos sintéticos; continuación de la serie de fundamentos (Transformer, prompting/RAG/fine-tuning).
- Mensaje principal: si el dataset es todo eco, la respuesta acaba siendo un eco; ancla real, filtro estricto y cero bucles ciegos.
- Duración objetivo y tolerancia: `45–55 s` incluida la tarjeta inicial de `2,0 s`. Ritmo natural `+0%` por tramos de la guía (0:00–0:14 / 0:14–0:34 / 0:34–cierre desplazados +2,0 s por la tarjeta), sin rellenos de mínimo: la versión con mínimo de 14 s/plano estiraba los cues sobre los silencios y se oía desincronizado (corregido en r2; total real 53,1 s).
- Idioma, voz y audio: español, TTS `edge-tts` `es-ES-AlvaroNeural` `+0%`, sin música; `-14 LUFS ±1`, `<= -1 dBTP` en el export (mezcla TP `-1,6`). Tarjeta silenciosa; voz desplazada `+2,0 s`.
- Incluido: tarjeta inicial (CA-08), los 3 planos aportados en orden `1→2→3` verificados por contenido, reparto de voz por plano (1: atajo en bucle; 2: efecto fotocopia/colapso; 3: usos buenos con ancla + eco + remate), transiciones de la guía mejoradas (fundido rápido solo 1→2, cortes secos en el resto), subtítulos `SubtitleBox` en la zona inferior segura con offset de tarjeta, másteres y exports validados.
- Fuera de alcance: publicación, regenerar las ilustraciones aportadas, presentarlas como capturas o mediciones de un dataset concreto, y benchmarks propios de colapso.

## Hechos y fuentes

Consultadas el 2027-01-01 (URL comprobada viva por HTTP directo, 200 OK; abstract leído).

| ID | Afirmación concreta | Fuente (URL o ruta) y fecha de consulta | Evidencia y límites | Estado de verificación |
| --- | --- | --- | --- | --- |
| F-01 | Entrenar recursivamente con datos generados por modelos causa defectos irreversibles: las colas de la distribución original desaparecen (*model collapse*), observado en VAE, GMM y LLM. | https://arxiv.org/abs/2305.17493 (Shumailov et al., 2023; *The Curse of Recursion*) | Abstract del paper: «use of model-generated content in training causes irreversible defects… tails of the original content distribution disappear». El guion lo resume como «se empobrece / olvida la cola larga». | Verificado |
| F-02 | El patrón de degradación es progresivo: primero se pierden los casos raros/matices (colas), luego el estilo se homogeneiza y el modelo se degrada hacia el ruido/eco de sí mismo. | https://arxiv.org/abs/2305.17493 (misma fuente, F-01) | La desaparición de colas es el mecanismo central del paper; «fotocopia de una fotocopia» es la analogía del guion. | Verificado |
| F-03 | Los datos sintéticos sí sirven (formatear, simular casos difíciles, ampliar ejemplos) siempre que haya datos reales como ancla y un filtro humano o de verificación; el paper subraya el valor creciente de los datos de interacciones humanas genuinas frente al contenido generado en la web. | https://arxiv.org/abs/2305.17493 (abstract: «the value of data collected about genuine human interactions… will be increasingly valuable») | Criterio de ingeniería derivado del paper + práctica del guion; sin cifras concretas. | Verificado (cualitativo) |
| F-04 | Cerrar el bucle sin datos frescos reales es la condición que dispara el colapso; acumular/mantener datos reales originales junto a los sintéticos es la prevención que estudia la literatura. | https://arxiv.org/abs/2305.17493 (misma fuente) | El abstract lo formula como riesgo al entrenar con contenido generado sin ancla humana. El guion: «ancla real, filtro estricto y cero bucles ciegos». | Verificado (cualitativo) |

## Entregables

- Documentos SDD: `videos/datos-sinteticos-colapso/{spec.md,plan.md,direccion-visual.md,tasks.md}`.
- Imágenes fuente en `tmp/1.jpeg`–`3.jpeg` (intactas) y copias de trabajo verticales en `img/e01.png`–`e03.png`; tarjeta en `img/card.png`.
- Producción: `audio/vo-master.wav` + `timeline.json`, `subs/source-cues.json` y ASS por plataforma, másteres y `compose_and_export.py` adaptado (transiciones y movimientos por tramo + tarjeta + audio desplazado).
- Exports finales: `outputs/reels/datos-sinteticos-colapso-reels.mp4` y `outputs/tiktok/datos-sinteticos-colapso-tiktok.mp4`.
- Publicación: fuera del alcance salvo petición explícita.

## Criterios de aceptación

| ID | Resultado exigido | Método de comprobación |
| --- | --- | --- |
| CA-01 | Guion y planos coinciden con `F-01`–`F-04` descritos cualitativamente; las imágenes aportadas se tratan como ilustraciones conceptuales, no como capturas ni mediciones. | Revisión cruzada guion ↔ planos ↔ tabla de hechos. |
| CA-02 | Tras la tarjeta, el gancho (plano 01: bucle de colapso) empieza en `t=2,0 s` (< 3 s) con subtítulo legible en la zona inferior segura. | Fotogramas del inicio del gancho en ambos exports. |
| CA-03 | Los 3 planos explican el arco completo (bucle → fotocopia/colapso → usos con ancla + remate) en `45–55 s` incluida la tarjeta, con cada plano ≥ ~14 s para reflexionar. | Duración real con `ffprobe` + duraciones por plano del timeline/clips. |
| CA-04 | Cada export cumple el skill de su plataforma (MP4, H.264 High, `1080×1920`, SAR `1:1`, `yuv420p`, BT.709, `30 fps`, AAC `48 kHz` estéreo). | `ffprobe` + decodificación completa. |
| CA-05 | Contenidos y subtítulos-box respetan `brand.md` y la zona inferior segura en cada plataforma y son legibles sobre los frames aportados. | Revisión visual de tarjeta + 3 planos en ambos exports. |
| CA-06 | Voz y subtítulos sincronizados (offset de tarjeta y pausas de mínimo por plano aplicados en la mezcla) y audio `-14 LUFS ±1` / `<= -1 dBTP` en el export final. | `loudnorm` JSON en ambos exports + alineación por `WordBoundary` con offsets. |
| CA-07 | El montaje sigue la guía mejorada y aprobada en alcance: orden 1→2→3 verificado, fundido rápido solo entre 1→2 y cortes secos en el resto, zoom suave por plano. | Comparación plano a plano con lo planificado (inicio/fin de cada plano). |
| CA-08 | Tarjeta inicial de `2,0 s`: solo logo original y título editorial exacto desde el fotograma 0 de **ambos** exports, sin gancho ni subtítulos; el gancho empieza antes de los 3 s. | Extraer e inspeccionar el fotograma 0 de ambos exports, medir tarjeta e inicio del gancho, revisar apertura en reproducción. |

## Supuestos y decisiones pendientes

| Asunto | Supuesto o dato pendiente | Impacto | ¿Bloquea? | Resolución |
| --- | --- | --- | --- | --- |
| Reparto voz↔imagen | Propuesta registrada (autorizada a mejorar la guía): plano 1 = atajo en bucle sin datos frescos; plano 2 = efecto fotocopia/colapso; plano 3 = usos buenos con ancla + eco + remate. Coincide con el contenido verificado de cada imagen. | Afecta a segmentación TTS y CA-07. | No | Documentado en `plan.md`/`direccion-visual.md`; el usuario puede pedir otro reparto antes de publicar. |
| Ritmo por plano | Corregido en r2 según la guía del usuario: sin mínimos ni rellenos; manda la voz natural por tramos y los cues terminan a +0,35 s de su última palabra. | Afecta a CA-03/CA-06/CA-07. | No | Total real 53,1 s verificado (tarjeta + voz `+0%`). |
| Transiciones y subtítulos | Fundido rápido (`0,25 s`) solo entre planos 1→2 y cortes secos en el resto (guía del usuario); subtítulos `SubtitleBox` en la zona inferior segura (márgenes de plantilla), porque los frames llegan abajo hasta esa banda. | Afecta a composición y CA-05/CA-07. | No | Aplicado en `compose_and_export.py` y `subs/build_subs.py`. |

## Cambios de alcance

| Fecha | Cambio y motivo | Criterios, plan y tareas afectados |
| --- | --- | --- |
| 2027-01-01 | Creación `r1` desde el guion del usuario y sus imágenes `tmp/1.jpeg`–`3.jpeg`, con mejora de la guía autorizada (reparto por contenido, mínimo de 14 s/plano, transiciones selectivas). | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md` |
| 2027-01-01 | Re-producción `r2` según la guía original del usuario: segmentación por contenido (1 bucle, 2 fotocopia, 3 usos/remate), ritmo natural sin rellenos y cues capados a +0,35 s tras detectar desincronización por los rellenos de la versión anterior. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md`, `MEMORY.md` |
