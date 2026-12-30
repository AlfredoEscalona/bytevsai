# Plan — ventana-contexto-memoria

- Spec: [r1](spec.md), 2026-12-30.
- Guion: [original](guion-original.md), dividido en cinco párrafos/escenas en `audio/vo_segments.json`.
- Dirección: [propuesta v1](direccion-visual.md).
- Tiempos medidos en `audio/timeline.json`: duración total 50,390 s. Montaje de 12 planos, cortes alineados a palabras y reencuadre suave del arte; texto estable.

| Escena | Tiempo orientativo | Imagen / acción | Rótulos exactos y matices | Hechos / criterios |
| --- | --- | --- | --- | --- |
| E-01 | 0–12,176 s | Mesa de cristal cian y archivador metálico ámbar. Abrir con logo original y título; después cortar a la mesa y explicar que la aplicación aporta historial o resumen. | «Ventana de contexto vs. memoria» / «Recordar ≠ guardar» / «La app reenvía historial o resumen» | F-01, CA-02, CA-08 |
| E-02 | 12,176–23,988 s | Acercamientos alternos a la mesa y al archivo, con hojas seleccionadas. Imagen física como analogía, no arquitectura literal. | «CONTEXTO · ahora» / «MEMORIA EXTERNA · persiste» / «Analogía · contexto limitado por tokens» | F-02, F-03, CA-05 |
| E-03 | 23,988–35,944 s | Mesa cargada de papeles, una hoja relevante en el centro queda difícil de localizar; destacada por un foco ámbar en la ilustración. Sin porcentajes ni barras de rendimiento inventadas. | «Más contexto ≠ mejor respuesta» / «Puede fallar · depende del modelo y la tarea» / «Liu et al., 2023» | F-04, F-05, CA-01 |
| E-04 | 35,944–43,052 s | Archivo → selección → mesa. Pocos documentos atraviesan una puerta de selección y el resto permanece guardado. | «Recupera solo lo relevante» / «ARCHIVO → RECUPERA → CONTEXTO» / «Esquema ilustrativo» | F-03, CA-07 |
| E-05 | 43,052–50,390 s | Volver a mesa despejada y archivo persistente; remate tipográfico con firma. | «Contexto no es memoria» / «ByteVsAI» | CA-03, CA-07 |

## Recursos y método

- Arte base: generación de imágenes mediante herramienta integrada imagegen. Muestras E-01 y E-04 aprobadas; añadidas mesa limpia E-02 y saturada E-03. El cierre reutiliza el arte aprobado con composición propia.
- Textos, logo, conectores y subtítulos: capas deterministas en la composición de vídeo, no texto dibujado por el generador.
- Logo: `assets/bytevsai_logo.jpeg`, original inmutable. Escala proporcional; muestra a 150×150 dentro del área común.
- Narración: scripts reutilizados del vídeo previo, copia local; voz y cronología independientes de la elección artística.
- Subtítulos: ASS desde palabras alineadas, plantillas del proyecto. Reservar la zona inferior del área segura; muestras incluyen un ejemplo, no representan todavía cues finales.
- Animación prevista: reencuadres suaves del arte y 12 cambios de plano/rótulo sincronizados con voz. Las hojas y la puerta son ilustración estática; no se simula una animación física de los documentos. Evitar sostener todo el párrafo como diapositiva inmóvil. Las muestras solo demuestran composición estática.
- Másters y exports: skills `export-reels` y `export-tiktok` antes de codificar finales.

## Orden

Fuentes y guion → voz/timeline y muestras visuales → revisión del usuario → gráficos restantes y subtítulos → montaje por plataforma → validación de CA-01–CA-08. Avanzar audio y fuentes mientras se revisa el estilo.

## Validación

Revisar texto/cifras, primer fotograma y apertura, duración, legibilidad móvil, sincronía, sonoridad, perfil/color y decodificación. Repetir pruebas afectadas por cambios. La prueba en las apps reales se registra aparte; no publicar.


## Resultado

Montaje y exports producidos: 50,4 s, 12 planos, 26 cues. Voz de 50,390 s sin modificar el guion. Archivos y resultados medidos en `evidencias/validation-summary.json`; pendientes manuales en `tasks.md`.
