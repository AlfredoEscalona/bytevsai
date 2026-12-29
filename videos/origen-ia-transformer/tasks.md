# Tareas y validación — origen-ia-transformer

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Verificar fechas, cifras y fuentes primarias (`F-01` a `F-09`) | — | CA-01 | hecha | Tabla de hechos verificada el 2026-12-29 (incluido `tensorflow/tensor2tensor` Apache 2.0) en [spec.md](spec.md). |
| T-02 | Redactar guion por escenas, visuales, subtítulos y plan de producción (`r2`) | T-01 | CA-01, CA-02, CA-03 | hecha | Guion aprobado de `253` palabras (`~94,9 s @ 160 ppm` / `~101,2 s @ 150 ppm`) en [plan.md](plan.md). |
| T-03 | Aprobar guion final y decidir voz (humana/TTS) y herramienta de gráficos | T-02 | CA-01, CA-03 | en curso | Guion `r2` aprobado por el usuario el 2026-12-29; pendiente elegir voz y herramienta de gráficos. |
| T-04 | Capturar encabezado de `arXiv:1706.03762`, referencia `tensor2tensor` y producir diagramas/clips (`E-01`–`E-09`) | T-03 | CA-02, CA-05 | pendiente | — |
| T-05 | Grabar/generar voz en off y preparar mezcla (`-14 LUFS ±1 LU`, `<= -1 dBTP`) | T-03 | CA-03, CA-06 | pendiente | — |
| T-06 | Extraer timestamps y generar fuente común + `subtitles-reels.ass` y `subtitles-tiktok.ass` | T-05 | CA-01, CA-05, CA-06 | pendiente | — |
| T-07 | Componer montaje base y renderizar `master-reels.mp4` y `master-tiktok.mp4` con `ffmpeg-full` | T-04, T-06 | CA-02, CA-03, CA-05 | pendiente | — |
| T-08 | Exportar con `export-reels` y `export-tiktok` hacia `outputs/` | T-07 | CA-04 | pendiente | — |
| T-09 | Validar exports (`ffprobe`, decodificación, `loudnorm`, revisión visual de escenas y márgenes) | T-08 | CA-01 a CA-06 | pendiente | — |
| T-10 | Probar borrador/vista previa en las apps reales de Reels y TikTok y cerrar `MEMORY.md` | T-09 | CA-05 | pendiente | — |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion (`plan.md`, `r2`) | cumple | Revisión cruzada 2026-12-29 | Cifras, fechas, código abierto (`F-09`) y `single-model` (`41.8 BLEU`) coinciden con `F-01`–`F-09`. | [spec.md](spec.md), [plan.md](plan.md) |
| CA-01 | Vídeo final (`.ass` / gráficos) | pendiente | — | Falta producir gráficos y subtítulos finales. | Producción aún no iniciada. |
| CA-02 | Reels / TikTok | pendiente | — | Gancho diseñado en `E-01`; falta comprobar en export. | [plan.md](plan.md) |
| CA-03 | Reels / TikTok | pendiente | — | Guion `r2` aprobado con `253` palabras (`~94,9 s @ 160 ppm` / `~101,2 s @ 150 ppm`); falta medir audio real. | [plan.md](plan.md) |
| CA-04 | Reels / TikTok | pendiente | — | Falta exportar. | — |
| CA-05 | Reels / TikTok | pendiente | — | Falta renderizar y revisar en export y apps reales. | — |
| CA-06 | Reels / TikTok | pendiente | — | Falta grabar voz, sincronizar subtítulos y medir sonoridad. | — |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2026-12-29 | Revisión `r2`: guion ampliado y aprobado (`253` palabras, `~95–101 s`). | Ajuste de duración objetivo (`90–105 s`), añadido `F-09` (`tensorflow/tensor2tensor`). | Actualizados `spec.md`, `plan.md`, `tasks.md` y `MEMORY.md`. |

## Cierre

- Estado real del vídeo: **planificado (guion `r2` aprobado)** — no producido ni publicado.
- Documentos entregados: `videos/origen-ia-transformer/{spec.md,plan.md,tasks.md}`.
- Criterios incumplidos y comprobaciones pendientes: `CA-01` (gráficos/subtítulos finales) y `CA-02` a `CA-06` pendientes de producción.
- Previsualización en las plataformas: pendiente.
- Aprendizajes incorporados a `MEMORY.md`: fila actualizada en *Vídeos producidos*.
- Próximo paso: decidir origen de la voz en off y herramienta de gráficos (`T-03`) para arrancar producción.

