# Dirección visual — datos-sinteticos-colapso

- Fecha y revisión: 2027-01-01 · v1
- Objetivo visual de [spec.md](spec.md): montar el vídeo con las 3 imágenes aportadas en `tmp/1.jpeg`–`3.jpeg` siguiendo la guía del usuario mejorada solo donde aporta (ritmo reflexivo y transiciones selectivas), con tarjeta inicial dedicada logo + título antes del gancho.
- Estado: elegida por material aportado por el usuario (sin gate de muestras); la mejora de la guía quedó autorizada expresamente («si tienes algo mejor pues eres libre de hacerlo») y se registra abajo.
- Verificación de orden (2027-01-01): por contenido, `1` = bucle del colapso (atajo infinito / sin datos frescos), `2` = comparativa reales vs sintéticos (fotocopia: matices raros, homogeneización, cola larga), `3` = regla clave/checklist con ancla + filtro (usos buenos y remate). El reparto de voz sigue ese contenido.

## Propuesta artística

- Concepto: bucle que se degrada (plano 1) → contraste real/sintético (plano 2) → checklist de control (plano 3), con el mundo oscuro neón ya presente en las imágenes aportadas.
- Composición: la de cada imagen aportada, respetada tal cual; copias de trabajo `1080×1920` en `img/` (fuentes `1512×2688`), sin contador/tiempos quemados que cubrir.
- Movimiento por tramo (guía del usuario, con la mejora registrada): E-01 zoom centrado suave `1.00→1.05`; transición E-01→E-02 con **fundido rápido de 0,25 s** (única con fundido, como pide la guía); E-02 zoom centrado `1.00→1.05` y salida en **corte seco** hacia E-03; E-03 estático a pantalla completa para leer el checklist. Sin barra de progreso del pipeline (los frames ocupan la zona superior y ya cruzaba textos en el vídeo anterior con el mismo tipo de material).
- Ritmo (r2, guía del usuario tal cual): sin mínimos ni rellenos; la voz natural marca los tramos (0:00–0:14 / 0:14–0:34 / 0:34–cierre de la guía, desplazados +2 s por la tarjeta). La versión con mínimo de 14 s/plano estiraba los cues sobre silencios y se oía desincronizado; corregido retirando los rellenos y capando cada cue a +0,35 s.
- Patrones que evitar: no tocar los textos incrustados de las imágenes; subtítulos en la zona inferior segura con caja opaca (`SubtitleBox`), porque los frames llegan abajo hasta esa banda.
- Apertura: tarjeta de `2,0 s` solo con el logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y el título exacto «Datos sintéticos y colapso de modelos», ya visibles en el fotograma 0; el plano 01 empieza en `t=2,0 s`.

## Técnica por escena

| Escena | Qué explica la imagen | Técnica y motivo | Capas de texto/datos exactos | Fuente, recurso o instrucciones de generación | Limitaciones |
| --- | --- | --- | --- | --- | --- |
| Tarjeta inicial | Marca + título antes del gancho | Composición con el logo original | Logo + título editorial exacto | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png`; render HTML→PNG | Sin voz ni subtítulos |
| E-01 | Bucle de autofagia y efectos del colapso | Imagen aportada + zoom centrado suave | Las de la propia imagen | `tmp/1.jpeg` | Ilustración conceptual, no un diagrama de un dataset real |
| E-02 | Reales (diversos) vs sintéticos (bucle/degradación) | Imagen aportada + zoom centrado suave | Las de la propia imagen | `tmp/2.jpeg` | Comparativa ilustrativa |
| E-03 | Regla clave: ancla real + filtro humano y checklist | Imagen aportada estática | Las de la propia imagen | `tmp/3.jpeg` | Incluye CTA «Suscríbete» de la propia imagen |

## Muestras concretas

No hay gate de muestras: el usuario aportó las 3 imágenes finales; se revisaron a tamaño completo el 2027-01-01 (orden, franja inferior limpia y correspondencia con cada tramo de voz).

## Decisión sobre el estilo

- Muestras presentadas y fecha: paquete aportado y revisado el 2027-01-01 (3 imágenes vistas a tamaño completo y guía de 3 tramos con transiciones).
- Respuesta del usuario: producir con esas imágenes «en orden» y libertad expresa para mejorar la guía («si tienes algo mejor pues eres libre de hacerlo»), con los subtítulos ubicados en la zona inferior segura.
- Versión elegida y ajustes solicitados: orden 1→2→3 verificado por contenido; ritmo mínimo de 14 s/plano (mejora registrada sobre los tiempos de la guía); fundido rápido solo entre 1→2 y corte seco en el resto; subtítulos `SubtitleBox` abajo en zona segura.
- Si delegó expresamente la elección, registrar la delegación y la decisión del agente: sí, delegación acotada a la guía de montaje; la decisión aplicada es la mejora de ritmo/transiciones descrita arriba.
- Pendientes que bloquean los gráficos restantes: ninguno.

## Comparación con el resultado

| Escena / export | Fotograma final o instante | Muestra de referencia | Coherencia, legibilidad, exactitud y artefactos | Resultado / corrección |
| --- | --- | --- | --- | --- |
| Tarjeta + E-01 / ambos exports | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` (t=0), gancho `t≈2,5 s` | `img/card.png` + guía (tramo 1) | Fotograma 0 = solo logo + título exacto; zoom centrado suave aplicado; subtítulo en caja sincronizado con el inicio de la voz. | Cumple (CA-07/CA-08) |
| E-02 / E-03 | Fotogramas `t≈16 s` y `t≈40 s` (Reels) | Guía (tramos 2 y 3) | Fundido rápido aplicado solo al entrar en E-02 y corte seco a E-03; E-03 estático para leer el checklist, con la caja del subtítulo tapando parcialmente su arte inferior en su instante. | Cumple con limitaciones registradas (CA-07) |