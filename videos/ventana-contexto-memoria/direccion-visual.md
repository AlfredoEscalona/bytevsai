# Dirección visual — ventana-contexto-memoria

- Fecha: 2026-12-30 · v1.
- Estado: elegida por el usuario.
- Concepto: **Lo que está sobre la mesa / lo que permanece en el archivo**.
- Técnica: ilustraciones originales generadas con acabado tridimensional editorial, composición tipográfica y logo originales como capas de vídeo.
- Identidad: fondo nocturno, cristal cian para contexto, metal cálido ámbar para persistencia, SF Compact Display para títulos y Menlo para etiquetas. No usar tarjetas de interfaz como estructura dominante.
- Referencia de continuidad: E-04 usa el arte E-01 como referencia de materiales e iluminación.
- Exactitud: puerta de selección es metáfora del recuperador, no hardware real; los papeles no representan cantidades medidas.

## Muestras

| Muestra | Arte fuente | Fotograma compuesto previsto | Propósito |
| --- | --- | --- | --- |
| Apertura E-01 v1 | `visual/e01-art-v1.png` | `visual/e01-muestra-v1.png` | Logo real, título exacto y analogía física como gancho. |
| Recuperación E-04 v1 | `visual/e04-art-v1.png` | `visual/e04-muestra-v1.png` | Relación entre archivo, recuperación y contexto, con subtítulo de muestra. |

Prompts y procedencia se guardan en `visual/generacion-v1.json`. Las imágenes son ilustraciones generadas, no capturas ni resultados de una prueba.

## Decisión

- Muestras preparadas e inspeccionadas: `visual/e01-muestra-v1.png` y `visual/e04-muestra-v1.png`, 2026-12-30.
- Respuesta del usuario: «procede», en respuesta a la solicitud de aprobación de estilo y autorización del servicio TTS, 2026-12-30.
- Aprobación: concedida para las muestras v1 presentadas.
- Dependencias: desbloqueadas; completar escenas y montaje siguiendo las muestras v1.
- Logo y título se mantienen desde fotograma 0 durante al menos 4 s en la apertura prevista.

## Revisión local

Fotogramas compuestos inspeccionados con logo y subtítulos; resultados en `evidencias/revision-muestras-v1.md`. Las muestras no acreditan todavía CA-04, CA-06 ni CA-08 de exports finales.


## Resultado de producción

- Dirección v1 aplicada a cuatro ilustraciones generadas, con 12 planos/reencuadres suaves. Fuentes adicionales E-02 (mesa limpia) y E-03 (mesa saturada) en `visual/`; prompts en `generacion-v2.json`.
- La apertura final conserva logo original y título exacto durante 4,8 s. Se verificaron ambos fotogramas 0 extraídos de exports.
- Comparación visual del montaje: mismo mundo de cristal cian y metal ámbar; rótulos y subtítulos separados de las ilustraciones; sin deformación de textos generados. Evidencia: `evidencias/shot-manifest.json` y capturas finales.
- La revisión visual y técnica no sustituye la escucha humana ni prueba de recortes de las apps, pendientes en T-09.
