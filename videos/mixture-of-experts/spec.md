# Especificación — mixture-of-experts

- Estado del vídeo: producido (dirección visual vectorial aprobada por el usuario; exports generados y validados el 2026-12-30, incluido el fotograma 0 de ambos; pendiente solo escucha humana y prueba en apps reales antes de publicar)
- Fecha y revisión: 2026-12-30 · r1
- Petición y alcance autorizado: producir el vídeo «MoE (Mixture of Experts)» a partir del guion aportado por el usuario, con el proceso SDD del proyecto (incluida la revisión de dirección visual con 2–3 muestras antes de producir todos los gráficos). Publicación no autorizada.
- **Título editorial exacto (fotograma 0): MoE: gigante, pero solo enciende una parte**
- Tema y objetivo observable: explicar cómo un modelo puede tener cientos de miles de millones de parámetros y activar solo una pequeña fracción por token, reduciendo el cómputo por respuesta sin perder la capacidad acumulada, a cambio de toda la memoria (VRAM) que ocupan los expertos inactivos y de un router bien equilibrado.
- Audiencia y conocimiento previo: público tech curioso o general interesado en IA, sin conocimientos previos de arquitecturas de modelos.
- Mensaje principal: menos fuerza bruta y más especialización: conocimiento de gigante, cómputo de modelo pequeño por token — pero la memoria se paga entera.
- Duración objetivo y tolerancia: `45–55 s`. Guion de `158` palabras; a `+12%` de ritmo TTS excedería el rango (estimación desde el vídeo anterior), por lo que la velocidad se ajusta a `+20%` sin cortar frases y se verifica con el audio real.
- Idioma, voz y tratamiento del audio: español, voz en off clara y ágil sin silencios muertos (TTS `edge-tts` `es-ES-AlvaroNeural`); referencia interna de los skills (`-14 LUFS ±1 LU`, `<= -1 dBTP`, objetivo de mezcla TP `-1,6 dBTP`); sin música de fondo.
- Incluido: guion del usuario en 5 escenas `E-01`–`E-05`, hechos `F-01`–`F-06` verificados, dirección visual con muestras aprobables, logo original y título editorial desde el fotograma 0 (CA-08), voz, subtítulos desde fuente común para Reels y TikTok, másteres y exports validados.
- Fuera de alcance: publicación en redes, cifras de proveedores no verificadas, presentar ilustraciones generadas como capturas o evidencias reales, y dibujar/generar el logo de marca (se usa el archivo original).

## Hechos y fuentes

Consultadas el 2026-12-30 (URLs comprobadas vivas por HTTP directo, 200 OK).

| ID | Afirmación concreta | Fuente (URL o ruta) y fecha de consulta | Evidencia y límites | Estado de verificación |
| --- | --- | --- | --- | --- |
| F-01 | Mixture of Experts (MoE) es una capa *sparsely-gated*: una red grande con muchas subredes «expertas» de las que solo se activa una fracción por entrada, lo que permite modelos enormes con coste de cómputo por ejemplo muy inferior a un modelo denso equivalente. | https://arxiv.org/abs/1706.05509 (Shazeer et al., 2017) | Origen del enfoque. El guion lo resume cualitativamente («no encender todo el cerebro»). | Verificado |
| F-02 | Switch Transformer simplifica el router a un único experto por token y escala a modelos de billones de parámetros manteniendo la activación escasa. | https://arxiv.org/abs/2101.03961 (Fedus et al., 2021) | El número de expertos «dos o tres» del guion es una descripción genérica; Switch usa 1, Mixtral 2 (F-03). La muestra lo rotula como esquema ilustrativo. | Verificado |
| F-03 | Mixtral 8×7B tiene `47B` de parámetros en total pero solo activa `~13B` por token (top-2 de sus 8 expertos). | https://arxiv.org/abs/2401.04088 (Mistral AI, 2023) | Ejemplo concreto de «gigante por fuera, pequeño por token». Citable en gráficos como ejemplo, no como cifra universal. | Verificado |
| F-04 | DeepSeek-V3 suma `671B` de parámetros totales activando `37B` por token. | https://arxiv.org/abs/2412.19437 (DeepSeek-AI, 2024) | Respalda «cientos de miles de millones con una fracción pequeña activada». ~5,5 % activo en este modelo concreto; no generalizar el porcentaje. | Verificado |
| F-05 | En un modelo denso, cada token pasa por todos los parámetros de la red; en MoE, solo por los expertos seleccionados. | Contraste definido en https://arxiv.org/abs/1706.05509 y https://arxiv.org/abs/2401.04088 | Definición de ambos diseños; la analogía del hospital es retórica del guion, no una medición. | Verificado |
| F-06 | El ahorro es de cómputo, no de memoria: los pesos de todos los expertos deben residir en memoria (VRAM) aunque estén inactivos; además el router necesita equilibrar la carga entre expertos o el rendimiento se resiente. | https://arxiv.org/abs/2101.03961 (pérdida de balance de carga) y https://arxiv.org/abs/2401.04088 (balanceo en Mixtral) | Consecuencia de almacenar el modelo completo. La magnitud de VRAM depende del modelo y la precisión; el vídeo la muestra cualitativamente. | Verificado |

## Entregables

- Documentos SDD: `videos/mixture-of-experts/{spec.md,plan.md,direccion-visual.md,tasks.md}`.
- Muestras de dirección visual en `visual/` (versionadas, con prompts/fuentes) y fotogramas aprobados.
- Producción: `audio/vo-master.wav` + `timeline.json`, gráficos por escena en `img/` o `visual/` según la dirección elegida, `subs/source-cues.json` y ASS por plataforma, másteres y `compose_and_export.py`.
- Exports finales: `outputs/reels/mixture-of-experts-reels.mp4` y `outputs/tiktok/mixture-of-experts-tiktok.mp4`, con el logo original y el título editorial desde el fotograma 0.
- Publicación: fuera del alcance salvo petición explícita.

## Criterios de aceptación

| ID | Resultado exigido | Método de comprobación |
| --- | --- | --- |
| CA-01 | Guion y gráficos coinciden con `F-01`–`F-06`; los ejemplos con cifra (Mixtral, DeepSeek-V3) se atribuyen a su modelo y no se generalizan; ninguna ilustración se presenta como captura/evidencia real. | Revisión cruzada guion ↔ gráficos ↔ tabla de hechos. |
| CA-02 | Los primeros 3 s muestran el contraste concreto («gigante, pero solo enciende una parte») con estímulo visual inmediato y titular legible en la zona segura común. | Fotogramas `0,0–3,0 s` de ambos exports. |
| CA-03 | Arco completo (denso → MoE/router → cómputo pequeño por token → coste en VRAM y balanceo → remate) en `45–55 s`. | Duración real con `ffprobe` y lectura del guion. |
| CA-04 | Cada export cumple el skill de su plataforma (MP4, H.264 High, `1080×1920`, SAR `1:1`, `yuv420p`, BT.709, `30 fps`, AAC `48 kHz` estéreo). | `ffprobe` + decodificación completa. |
| CA-05 | Textos y elementos clave respetan `brand.md` y la identidad vigente en cada plataforma. | Revisión visual por escena y plataforma; prueba en apps reales anotada aparte. |
| CA-06 | Voz y subtítulos sincronizados; audio `-14 LUFS ±1` y `<= -1 dBTP` en el export final. | `loudnorm` JSON sobre ambos exports + alineación por `WordBoundary`. |
| CA-07 | Las escenas finales conservan la dirección visual aprobada (comparación con las muestras): coherencia, legibilidad móvil, ausencia de artefactos y etiquetas exactas. | Revisión comparada muestra ↔ fotogramas finales, registrada en `tasks.md` por separado de la validación técnica. |
| CA-08 | Logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y título editorial exacto completos, reconocibles y legibles desde el fotograma 0 de **ambos** exports, durante un tiempo de lectura suficiente (registrado en el plan). | Extraer e inspeccionar el fotograma 0 de ambos exports y revisar la apertura en reproducción. |

## Supuestos y decisiones pendientes

| Asunto | Supuesto o dato pendiente | Impacto | ¿Bloquea? | Resolución |
| --- | --- | --- | --- | --- |
| Dirección visual | Propuesta nueva a aprobar con 2–3 muestras (ver `direccion-visual.md`): mundo de red neuronal física — nodos «encendidos» ámbar y «apagados» en sombra — con capas de texto/datos exactas. | Afecta a todos los gráficos. | Sí, solo para los gráficos dependientes (T-04). | Muestras presentadas al usuario; no producir el resto hasta su respuesta. La voz y los subtítulos avanzan en paralelo. |
| Duración | Ritmo TTS `+20%` para caber en `45–55 s` sin cortar el guion; se verifica con el audio real y se registra el resultado. | Afecta a CA-03. | No | Medir tras generar la voz; si excede, ajustar ritmo y repetir la medición. |
| Apertura | Logo original (cuadrado `2048×2048`) + título editorial exacto desde el fotograma 0, integrados en `E-01` durante toda la escena (≥ 4 s de lectura). | Afecta a composición y CA-08. | No | Composición en capas con FFmpeg, como en el vídeo anterior aprobado. |

## Cambios de alcance

| Fecha | Cambio y motivo | Criterios, plan y tareas afectados |
| --- | --- | --- |
| 2026-12-30 | Creación `r1` desde el guion del usuario; se incorpora la revisión de dirección visual y el criterio de fotograma 0 (CA-07/CA-08) vigentes en `brand.md`. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md` |
