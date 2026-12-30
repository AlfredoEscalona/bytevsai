# Tareas y validación — ventana-contexto-memoria

Actualización: 2026-12-30. Vídeo producido y exports comprobados; pendiente escucha humana y previsualización en apps antes del cierre completo.

| ID | Tarea | Criterios | Estado | Evidencia |
| --- | --- | --- | --- | --- |
| T-01 | Verificar fuentes y preservar guion | CA-01 | hecha | `spec.md`, `guion-original.md`. |
| T-02 | Planificar escenas y dirección visual | CA-02, CA-07 | hecha | `plan.md`, `direccion-visual.md`. |
| T-03 | Crear muestras con logo/textos | CA-07, CA-08 | hecha | `visual/e01-muestra-v1.png`, `visual/e04-muestra-v1.png`. |
| T-04 | Revisar muestras con el usuario | CA-07 | hecha | «procede» tras solicitud explícita de revisión, 2026-12-30. |
| T-05 | Generar voz y medir mezcla | CA-03, CA-06 | hecha | `audio/timeline.json`: 50,390 s, -14,04 LUFS, -1,60 dBTP. Envío TTS expresamente autorizado por el usuario. |
| T-06 | Producir gráficos y montaje de 12 planos | CA-02, CA-05, CA-07 | hecha | Cuatro ilustraciones en `visual/`, prompts en `generacion-v*.json`, `evidencias/shot-manifest.json`. |
| T-07 | Preparar subtítulos y másters por plataforma | CA-05, CA-06, CA-08 | hecha | 26 cues compartidos; `subs/subtitles-{reels,tiktok}.ass`, `master-{reels,tiktok}.mp4`. |
| T-08 | Exportar y comprobar especificaciones técnicas | CA-03, CA-04, CA-06 | hecha | `evidencias/validation-summary.json`, ffprobe, loudnorm y decodificación completa de ambos MP4. |
| T-09 | Escucha humana completa y prueba como borrador en apps | CA-03, CA-05, CA-06 | pendiente | La sesión no permite percibir el audio retornado; no se ha publicado ni subido como borrador. |

## Evidencia de aceptación

| Criterio | Alcance | Estado | Evidencia / límite |
| --- | --- | --- | --- |
| CA-01 | Texto y matices | cumple | Fidelidad de los 26 cues al guion comprobada; rótulos explicitan historial/resumen, memoria externa y dependencia de modelo/tarea. Fuentes F-01–F-05 y `shot-manifest.json`. No se atribuye verificación auditiva. |
| CA-02 | Apertura | cumple | Fotograma 0 con gancho, título y logo; voz comienza en 0,2 s según TTS, sin intro añadida. |
| CA-03 | Duración | cumple | Ambos MP4 duran 50,400 s. Voz +12%, sin aceleración posterior ni recortes de frases. Inteligibilidad auditiva pendiente de T-09. |
| CA-04 | Exports | cumple | H.264 High, 1080×1920, 30 fps, yuv420p/SAR 1:1, BT.709 tv, AAC 48 kHz/2 canales; moov antes de mdat; decodificación completa sin errores. |
| CA-05 | Márgenes locales | cumple | Inspección de fotogramas del máster a 0/5/10/15/20/25/30/34/38/42/46/50 s, y finales de ambos exports. Subtítulos diferenciados por plataforma. Prueba en apps pendiente. |
| CA-06 | Sonoridad y sincronía | pendiente | Sonoridad final cumple: -14,04 LUFS, -1,56 dBTP en ambos. 148 palabras TTS cubiertas sin solapamiento (ByteVsAI se pronuncia como 4 palabras), subtítulos fieles al texto. Falta escucha para certificar sincronía e inteligibilidad completas; no marcar todo el criterio como cumplido. |
| CA-07 | Dirección visual | cumple | Usuario aprobó v1. Mesa/archivo/selección y luz cian/ámbar mantenidos; comparación visual con muestras. Arte generado con imagegen, logo y texto como capas controladas. |
| CA-08 | Primer fotograma | cumple | `evidencias/reels-frame0.png` y `tiktok-frame0.png` extraídos de finales e inspeccionados; logo y título completos en área común, visibles 4,8 s. |

## Incidencias y soluciones

- Servicio TTS: el sandbox no resolvía DNS; revisión automática rechazó el envío inicial por falta de autorización específica. Tras el «procede» del usuario a la solicitud concreta de envío a speech.platform.bing.com, se ejecutó el script con acceso autorizado. Voz producida correctamente.
- Revisión audiovisual: Video Understanding devolvió fotogramas y audio; el modelo activo no admite percepción del audio. Se revisó imagen, metadatos, sonoridad y alineación estructural; escucha humana registrada en T-09.
- Validador textual: se corrigió el orden de normalización de `\N` antes de convertir a minúsculas. Era un fallo del comprobador, no del subtítulo; segunda ejecución pasó. No se alteró el guion.

## Entrega

- `outputs/reels/ventana-contexto-memoria-reels.mp4` — 50,4 s, aproximadamente 8,6 MB.
- `outputs/tiktok/ventana-contexto-memoria-tiktok.mp4` — 50,4 s, aproximadamente 8,7 MB.
- Másters, voz, subtítulos, arte, fuentes y evidencias en esta carpeta.
- Sin música. Sin publicación. Pendiente T-09; el vídeo no se declara completamente validado hasta realizar esas comprobaciones.
