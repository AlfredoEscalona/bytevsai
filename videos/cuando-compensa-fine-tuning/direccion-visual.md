# Dirección visual — cuando-compensa-fine-tuning

- Fecha y revisión: 2027-01-01 · v1
- Objetivo visual de [spec.md](spec.md): montar el vídeo con las 4 imágenes aportadas en `tmp/1.jpeg`–`4.jpeg` siguiendo la guía de movimientos y ritmo del usuario, con tarjeta inicial dedicada logo + título antes del gancho.
- Estado: elegida por material aportado y decisiones aprobadas por el usuario el 2027-01-01 (reparto voz↔imagen, ritmo mínimo por plano, título exacto, movimientos «según la guía» y subtítulos `SubtitleBox`) — sin gate de muestras porque el usuario aportó las imágenes finales.
- Verificación de orden (2027-01-01): por contenido, `1` = «Fine-tuning no es para memorizar», `2` = «Fine-tuning vs RAG: ¿cómo vs qué responde?», `3` = «Coste y mantenimiento» (con «Regla de oro: no reentrenes lo que puedes consultar con RAG»), `4` = «El orden correcto» + firma. Reparto aprobado: la imagen 3 lleva «¿Cuándo compensa…?» + «no reentrenes: recupera» y la 4 solo el remate.

## Propuesta artística

- Concepto: mundo oscuro neón de ByteVsAI ya presente en las imágenes aportadas; el montaje no añade arte salvo la tarjeta inicial del pipeline.
- Composición: la de cada imagen aportada, respetada tal cual; copias de trabajo `1080×1920` en `img/` (fuentes `1512×2688`).
- Movimiento por tramo (guía del usuario): E-01 zoom suave `1.00→1.06` hacia el bloque de aviso; E-02 corte seco y paneo que destaca primero la columna fine-tuning y luego la de RAG (zoom fijo `1.06`, desplazamiento izquierda→derecha); E-03 zoom `1.00→1.06` derivando el centro hacia el bloque inferior de reentrenamiento/deriva al final del tramo; E-04 cierre limpio estático a pantalla completa. Ritmo: mínimo ~8 s por plano con pausa sobre la misma imagen si la frase acaba antes.
- Patrones que evitar: no tocar los textos incrustados de las imágenes; sin barra de progreso del pipeline (los frames ocupan la zona superior y la barra cruzaba textos, como se retiró en Prompting vs. RAG).
- Apertura: tarjeta de `2,0 s` solo con el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el título exacto «Cuándo compensa fine-tuning frente a RAG / prompting», ya visibles en el fotograma 0; el plano 01 empieza en `t=2,0 s`.

## Técnica por escena

| Escena | Qué explica la imagen | Técnica y motivo | Capas de texto/datos exactos | Fuente, recurso o instrucciones de generación | Limitaciones |
| --- | --- | --- | --- | --- | --- |
| Tarjeta inicial | Marca + título antes del gancho | Composición con el logo original | Logo + título editorial exacto | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png`; render HTML→PNG | Sin voz ni subtítulos |
| E-01 | Fine-tuning no es una base de datos | Imagen aportada + zoom al aviso | Las de la propia imagen | `tmp/1.jpeg` | Ilustración conceptual, no captura |
| E-02 | Cómo (fine-tuning) vs qué (RAG) responde | Imagen aportada + paneo por columnas | Las de la propia imagen | `tmp/2.jpeg` | El paneo recorta parcialmente los bordes al final del recorrido |
| E-03 | Coste/mantenimiento y regla de oro | Imagen aportada + zoom con deriva al bloque de reentrenamiento | Las de la propia imagen | `tmp/3.jpeg` | Esquema ilustrativo (medidores/barras del propio frame) |
| E-04 | Orden correcto y remate de marca | Imagen aportada estática | Las de la propia imagen | `tmp/4.jpeg` | Incluye CTA «Suscríbete» de la propia imagen |

## Muestras concretas

No hay gate de muestras: el usuario aportó las 4 imágenes finales y aprobó por consulta el reparto, el ritmo mínimo, el título, los movimientos y el estilo de subtítulos antes de producir.

## Decisión sobre el estilo

- Muestras presentadas y fecha: paquete aportado y revisado el 2027-01-01 (4 imágenes vistas a tamaño completo).
- Respuesta del usuario: reparto «3 = compensa + no reentrenes; 4 = remate», ritmo «mínimo por plano con pausas», título completo «Cuándo compensa fine-tuning frente a RAG / prompting», movimientos según su guía (zoom 106 % en gancho, corte seco + destaque de columnas, énfasis en reentrenamiento/deriva, cierre limpio) y subtítulos `SubtitleBox`.
- Versión elegida y ajustes solicitados: montaje por tramos con esas decisiones, sin cambios sobre las imágenes más allá de la copia a `1080×1920`.
- Si delegó expresamente la elección, registrar la delegación y la decisión del agente: no aplica.
- Pendientes que bloquean los gráficos restantes: ninguno.

## Comparación con el resultado

| Escena / export | Fotograma final o instante | Muestra de referencia | Coherencia, legibilidad, exactitud y artefactos | Resultado / corrección |
| --- | --- | --- | --- | --- |
| Tarjeta + E-01 / ambos exports | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` (t=0), gancho `t≈2,5 s` | `img/card.png` + guía (gancho) | Fotograma 0 = solo logo + título exacto completo; zoom suave aplicado en el gancho; subtítulo en caja legible. | Cumple (CA-07/CA-08) |
| E-02 / E-03 | Fotogramas `t≈18 s` y `t≈36 s` (Reels) | Guía (conceptos/coste) | Paneo L→R aplicado (con recorte parcial de bordes inherente, registrado); zoom con deriva al bloque de reentrenamiento visible al final del tramo. | Cumple con limitaciones registradas (CA-07) |
| E-04 | Fotograma `t≈47 s` (Reels), cola de lectura | Guía (cierre) | Plano completo estático y legible durante su mínimo de 8 s; sin barra del pipeline cruzando textos. | Cumple (CA-07) |
