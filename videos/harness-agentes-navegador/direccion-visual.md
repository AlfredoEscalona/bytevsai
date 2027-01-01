# Dirección visual — harness-agentes-navegador

- Fecha y revisión: 2026-12-31 · v1
- Objetivo visual de [spec.md](spec.md): montar el vídeo con las 8 imágenes aportadas por el usuario siguiendo su guía (`guia-de-montaje.md`), con tarjeta inicial dedicada logo + título antes del gancho.
- Estado: elegida por material aportado por el usuario (sin generación nueva ni gate de muestras: la dirección ya viene definida por el paquete entregado).
- Dirección: ilustraciones verticales del paquete del usuario (mundo oscuro con neón cian/magenta/ámbar, logo incrustado arriba y textos como parte de la imagen). No se reutiliza la dirección vectorial de MoE/fin-del-transformer porque el usuario aportó el arte cerrado de este vídeo.

## Propuesta artística

- Concepto que conecta las escenas: el arnés como capas alrededor del LLM (permisos/contexto/herramientas), el fallo sin filtrar y el atajo del efecto trampa, hasta el checklist y el cierre de marca.
- Composición y jerarquía: la de cada imagen aportada (contenido central, inferior libre para subtítulos). Se respeta tal cual (v2 limpia: sin franja que cubrir).
- Movimiento previsto: zoom lento `100→108 %` por plano con corte seco entre planos, según la sugerencia de edición de la guía. La tarjeta inicial (`2,0 s`, estática) precede al primer plano.
- Patrones que evitar: los textos incrustados de las imágenes no se tocan y la v2 ya no trae franja de contador/tiempos que cubrir; se mantiene la barra de progreso del pipeline en `y=236`, fina y en la zona superior.
- Zonas seguras y subtítulos: `brand.md`; los subtítulos ASS ocupan la banda inferior libre prevista por la guía.
- Apertura: tarjeta de `2,0 s` solo con logo original `assets/byte-vs-ai-logo/byte-vs-ai-logo.png` y título editorial exacto «El harness es el cuello de botella», ya visibles en el fotograma 0; el plano 01 (gancho) empieza en `t=2,0 s`.

## Técnica por escena

| Escena | Qué explica la imagen | Técnica y motivo | Capas de texto/datos exactos | Fuente, recurso o instrucciones de generación | Limitaciones |
| --- | --- | --- | --- | --- | --- |
| Tarjeta inicial | Marca + título antes del gancho | Composición con el logo original | Logo + título editorial exacto | `assets/byte-vs-ai-logo/byte-vs-ai-logo.png`; render HTML→PNG | Sin voz ni subtítulos |
| E-01 (`e01`) | El problema no es el modelo (web con error) | Imagen aportada, zoom lento | Las de la propia imagen (intactas) | `tmp/.../01-el-problema-no-es-el-modelo.png` | Ilustración conceptual, no captura real |
| E-02 (`e02`) | El harness rodea al LLM (permisos/contexto/herramientas) | Imagen aportada, zoom lento | Las de la propia imagen | `tmp/.../02-es-el-harness.png` | Esquema ilustrativo |
| E-03 (`e03`) | El modelo propone; el harness decide y devuelve el resultado | Imagen aportada, zoom lento | Las de la propia imagen | `tmp/.../03-modelo-propone-harness-decide.png` | Flujo simplificado |
| E-04 (`e04`) | Qué controla el harness (lista) | Imagen aportada, zoom lento | Las de la propia imagen | `tmp/.../04-que-controla-el-harness.png` | Continuación de la frase de E-03 |
| E-05 (`e05`) | Cuando el harness falla (DOM/permisos/meta) | Imagen aportada, zoom lento | Las de la propia imagen | `tmp/.../05-cuando-el-harness-falla.png` | — |
| E-06 (`e06`) | Efecto trampa: cumple la letra, rompe el sistema | Imagen aportada, zoom lento | Las de la propia imagen | `tmp/.../06-efecto-trampa.png` | Analogía, no un caso real documentado |
| E-07 (`e07`) | Checklist de diseño de agentes | Imagen aportada, zoom lento | Las de la propia imagen | `tmp/.../07-checklist-harness.png` | — |
| E-08 (`e08`) | Cierre: el arnés manda | Imagen aportada, zoom lento | Las de la propia imagen + firma | `tmp/.../08-cierre-arnes-manda.png` | — |

## Muestras concretas

No hay gate de muestras: el usuario aportó las 8 imágenes finales y su guía de montaje, que actúan como dirección aprobada de facto. La hoja de contacto `00-hoja-de-contacto.png` se revisó el 2026-12-31 junto con una imagen a tamaño completo.

## Decisión sobre el estilo

- Muestras presentadas y fecha: paquete aportado por el usuario el 2026-12-31 (guía + hoja de contacto revisadas en esta sesión).
- Respuesta del usuario o enlace a aprobación previa: petición expresa de producir el vídeo con ese material y esa secuencia.
- Versión elegida y ajustes solicitados: imágenes tal cual con zoom lento `100→108 %` y la tarjeta inicial vigente. La v1 llevó cobertura de la franja inferior incrustada; la v2 (2026-12-31) usa los frames limpios reentregados por el usuario, sin degradado.
- Si delegó expresamente la elección, registrar la delegación y la decisión del agente: no aplica.
- Pendientes que bloquean los gráficos restantes: ninguno.

## Comparación con el resultado

| Escena / export | Fotograma final o instante | Muestra de referencia | Coherencia, legibilidad, exactitud y artefactos | Resultado / corrección |
| --- | --- | --- | --- | --- |
| Tarjeta + E-01 / ambos exports | `evidencias/frame0-reels.png`, `evidencias/frame0-tiktok.png` (t=0), gancho `t≈2,5 s` | `img/card.png` + guía (plano 01) | Fotograma 0 = solo logo + título; gancho desde `t=2,0 s` con subtítulo en caja legible sobre la ilustración. | Cumple (CA-07/CA-08) |
| E-05 / E-08 | Fotogramas finales `t≈30 s` y `t≈48 s` (Reels) | Guía (planos 05 y 08) | Orden y textos según la guía; zoom 100→108 % aplicado por plano; franja inferior ya limpia en la fuente v2 (sin contador que cubrir). | Cumple (CA-07) |
