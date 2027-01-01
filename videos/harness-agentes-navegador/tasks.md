# Tareas y validación — harness-agentes-navegador

Estados de tarea: `pendiente`, `en curso`, `bloqueada`, `hecha`. Una tarea hecha debe tener un resultado real; preparar un comando no equivale a ejecutarlo.

| ID | Tarea concreta | Depende de | Criterios | Estado | Resultado y ruta de evidencia |
| --- | --- | --- | --- | --- | --- |
| T-01 | Revisar paquete aportado (guía + 8 imágenes) y verificar hechos `F-01`–`F-05` | — | CA-01, CA-07 | hecha | Guía e imágenes revisadas el 2026-12-31 (`guia-de-montaje.md`, hoja de contacto y plano a tamaño completo); hechos en [spec.md](spec.md) con URLs comprobadas vivas por HTTP directo (200 OK). |
| T-02 | Dirección visual: adoptar el material y la secuencia aportados (sin gate de muestras) | T-01 | CA-02, CA-07, CA-08 | hecha | Registrado en [direccion-visual.md](direccion-visual.md): imágenes del usuario tal cual (v2 limpia, sin franja que cubrir) y zoom lento; tarjeta inicial de `2,0 s` solo logo + título. |
| T-03 | Preparar imágenes de trabajo (copia procesada con franja inferior cubierta) y tarjeta inicial | T-02 | CA-05, CA-07, CA-08 | hecha | `img/prepare_images.py` v2: copia limpia de los frames reentregados por el usuario (verifica `1080×1920`, sin degradado; originales de `tmp/` intactos) e `img/render_card.py` → `img/card.png`, `img/e01.png`–`e08.png`. |
| T-04 | Generar voz TTS por planos, medir duración (tarjeta incluida) y preparar mezcla | T-01 | CA-03, CA-06 | hecha | `audio/vo-master.wav`: `50,59 s` de voz a ritmo `+16%` → `52,59 s` totales con la tarjeta de `2,0 s`; `-14,05 LUFS`, TP máster `-1,60 dBTP`; sin música. |
| T-05 | Generar cues desde `WordBoundary` con offset `+2,0 s` + ASS por plataforma | T-04 | CA-05, CA-06 | hecha | `subs/source-cues.json` (24 cues, estilo `Default` tras la v2 limpia) vía `subs/build_subs.py`. |
| T-06 | Componer con tarjeta, zoom lento `100→108 %` por plano y audio desplazado; exportar con ambos skills | T-03, T-04, T-05 | CA-02, CA-03, CA-04, CA-07, CA-08 | hecha | `compose_and_export.py` (zoompan 2× por plano) → másteres y `outputs/{reels,tiktok}/harness-agentes-navegador-*.mp4`. |
| T-07 | Validar exports (hechos, técnica, tarjeta/gancho, correspondencia con la guía, franja cubierta) y cerrar `MEMORY.md` | T-06 | CA-01 a CA-08 | hecha | Validación local completa el 2026-12-31 (ver evidencia). Pendiente solamente la escucha humana completa y la prueba como borrador en las apps reales, anotadas aparte. `MEMORY.md` actualizado. |

## Evidencia de aceptación

| Criterio | Plataforma / alcance | Estado | Método y fecha | Resultado observado | Ruta de evidencia o motivo |
| --- | --- | --- | --- | --- | --- |
| CA-01 | Guion e imágenes | cumple | Revisión cruzada guion ↔ guía ↔ `F-01`–`F-05`, 2026-12-31 | Afirmaciones conceptuales respaldadas por Anthropic/OpenAI (agentes y herramientas), *Lost in the Middle* y *specification gaming* de DeepMind, siempre cualitativas. Las imágenes se tratan como ilustraciones aportadas, no como capturas ni mediciones. | [spec.md](spec.md), [guia-de-montaje.md](guia-de-montaje.md) |
| CA-02 | Reels / TikTok | cumple | Fotogramas del inicio del gancho en ambos exports, 2026-12-31 | El plano 01 (gancho) empieza en `t=2,0 s` (< 3 s) con «EL PROBLEMA NO ES EL MODELO» y primer subtítulo legible en caja opaca. | Export Reels `t≈2,5 s` inspeccionado |
| CA-03 | Reels / TikTok | cumple | `ffprobe` + `audio/timeline.json`, 2026-12-31 | Duración total `52,594 s` (tarjeta `2,0 s` + voz `50,59 s`, rango `45–55 s`); los 8 planos de la guía en orden con su frase asociada. | Ambos exports |
| CA-04 | Reels / TikTok | cumple | `ffprobe` y decodificación `ffmpeg -f null -`, 2026-12-31 | MP4 H.264 High `1080×1920` `yuv420p` SAR `1:1` BT.709 (`tv`) `30 fps`, AAC `48 kHz` estéreo; decodificación completa sin errores en ambos; `faststart` del comando del skill. | `outputs/reels/`, `outputs/tiktok/` |
| CA-05 | Reels / TikTok | cumple | Revisión visual de tarjeta + 8 planos, 2026-12-31 | Contenidos y subtítulos (`Default`) dentro de las cajas seguras de cada plataforma; la franja inferior ya viene limpia en la fuente v2 (verificado en el plano 01: banda de subtítulos libre y sin contador) y los subtítulos no tapan elementos del frame (p. ej. el botón ENVIAR queda por encima de la banda). Previsualización en apps reales: pendiente. | Ambos exports, `img/e01.png` |
| CA-06 | Reels / TikTok | cumple | `loudnorm` JSON en ambos exports + alineación por `WordBoundary` con offset `+2,0 s`, 2026-12-31 | Audio `-14,05 LUFS ±1` y `-1,56 dBTP <= -1` en ambos exports. Sincronización verificada estructuralmente (24 cues + offset); escucha humana completa pendiente antes de publicar. | `audio/timeline.json`, `subs/source-cues.json` |
| CA-07 | Secuencia y zoom por plano | cumple | Comparación con `guia-de-montaje.md` y fotogramas inicial/final de planos, 2026-12-31 | Orden y textos de los 8 planos según la guía; zoom lento `100→108 %` aplicado por plano (`zoompan` 2×, visible al comparar inicio/fin de plano); cortes por frase. | [guia-de-montaje.md](guia-de-montaje.md), exports |
| CA-08 | Tarjeta inicial y gancho en Reels / TikTok | cumple | Extracción e inspección del fotograma 0 de ambos exports + inicio del gancho, 2026-12-31 | Fotograma 0 = solo logo original + título editorial exacto, sin gancho ni subtítulos; tarjeta de `2,0 s` y plano 01 desde `t=2,0 s` (< 3 s) en ambos exports. | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` |

## Bloqueos y cambios

| Fecha | Problema o cambio | Impacto | Acción y tareas afectadas |
| --- | --- | --- | --- |
| 2026-12-31 | Creación `r1` desde el guion y el paquete de imágenes del usuario en `tmp/byte-vs-ai-harness-imagenes/`. Las imágenes traen contador/tiempos incrustados que no coinciden con el montaje final (tarjeta + voz real). | La franja inferior se cubre con degradado a negro opaco antes de su posición; los tiempos de la guía mandan solo como orden de planos. | `spec.md`, `plan.md`, `direccion-visual.md`, `tasks.md` (T-03). |
| 2026-12-31 | Revisión visual: con el estilo `Default`, el subtítulo del plano 01 quedaba sobre el botón ENVIAR de la ilustración y perdía legibilidad. | CA-05/CA-06 en riesgo sobre frames ocupados. | Estilo `SubtitleBox` (caja opaca de la plantilla) para los cues de este vídeo; recompuesto y revalidado. T-05, T-06. |
| 2026-12-31 | Primera cobertura de la franja inferior dejaba el contador fantasma visible (~12 % de alfa). | CA-05 habría fallado en la v1. | Degradado endurecido (opaco desde `y≈1751`) en la v1; **sustituido en la v2 por los frames limpios reentregados por el usuario**, sin degradado. T-03. |
| 2026-12-31 | Re-producción v2 con las imágenes limpias reentregadas (sin contador/tiempos, banda de subtítulos libre). | El degradado y el estilo `SubtitleBox` ya no son necesarios. | Copias limpias en `img/`, subtítulos de vuelta a `Default`, recomposición y revalidación completas (sonoridad idéntica: la voz no cambió). T-03, T-05, T-06, T-07. |

## Cierre

- Estado real del vídeo: **producido** (tarjeta, montaje por planos con zoom y exports generados y validados el 2026-12-31); **no publicado**.
- Documentos o exports entregados y rutas: `videos/harness-agentes-navegador/{spec.md,plan.md,direccion-visual.md,tasks.md,guia-de-montaje.md}` + producción en `audio/`, `img/`, `subs/`, `clips/`, `evidencias/frame0-*.png` y exports en `outputs/{reels,tiktok}/harness-agentes-navegador-*.mp4` (`52,594 s`).
- Criterios incumplidos y comprobaciones pendientes: ninguno de CA-01–CA-08 en la validación local. Pendientes antes de publicar: escucha humana completa y prueba como borrador en Instagram Reels y TikTok.
- Previsualización en las plataformas: pendiente.
- Aprendizajes incorporados a `MEMORY.md`: fila del vídeo (flujo con material aportado: frames limpios v2 sin degradado, zoompan 100→108 %, subtítulos `Default` con banda libre).
- Próximo paso: escucha completa y prueba como borrador en las apps reales; no publicar sin esa revisión. Si se quiere, puede valorarse una variante sin la caja de subtítulos o con los frames reencuadrados.
