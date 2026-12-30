# ByteVsAI — Instrucciones del Proyecto

## Objetivo

Producir vídeos verticales **9:16** para **Instagram Reels** y **TikTok** **sin salir en cámara**, centrados en contenido real y verificable de tecnología e IA.

Especificación técnica de exportación por defecto:
- **Resolución / Relación de aspecto:** `1080x1920` (`9:16`)
- **Códec de vídeo:** `H.264` (`libx264`, compatibilidad universal con móvil y plataformas)
- **Códec de audio:** `AAC`

## Estructura de carpetas

```text
bytevsai/
├── AGENTS.md                  # Reglas generales del proyecto (siempre activas)
├── MEMORY.md                  # Estado, decisiones consolidadas, histórico y errores/soluciones
├── .agents/
│   ├── rules/
│   │   └── brand.md           # Identidad, tono, estructura narrativa y zonas seguras de ByteVsAI
│   └── skills/                # video-sdd, export-reels y export-tiktok
├── assets/                    # Recursos fuente originales (grabaciones, audios, fuentes, gráficos) — SOLO LECTURA
├── templates/                 # Plantillas reutilizables (layouts, estilos de subtítulos, presets)
├── scripts/                   # Scripts de automatización (renderizado, subtítulos, validación)
├── videos/                    # Espacio de trabajo por vídeo (guiones, proyectos intermedios, renders de prueba)
└── outputs/
    ├── reels/                 # Exports finales adaptados a zonas seguras de Instagram Reels
    └── tiktok/                # Exports finales adaptados a zonas seguras de TikTok
```

## Reglas de trabajo

1. **Consultar `MEMORY.md` antes de cada vídeo:** leer siempre [MEMORY.md](./MEMORY.md) y [.agents/rules/brand.md](./.agents/rules/brand.md) antes de planificar, guionizar o renderizar un nuevo vídeo para respetar las decisiones de estilo consolidadas, las restricciones del entorno y no repetir errores ya resueltos.
2. **No sobrescribir archivos fuente en `assets/`:** tratar todo el contenido dentro de `assets/` como inmutable. Cualquier archivo recortado, reescalado, mezclado o derivado debe guardarse dentro de `videos/<id-video>/` o en `outputs/`.
3. **Separar salidas por plataforma:** exportar siempre versiones diferenciadas en `outputs/reels/` y `outputs/tiktok/` respetando las zonas seguras descritas en `.agents/rules/brand.md`.
4. **Actualizar `MEMORY.md` al cerrar un vídeo o resolver un problema técnico:** registrar el ID, tema, estado, aprendizajes y cualquier fallo/solución de FFmpeg, subtítulos o audio.

5. **Usar el skill de la plataforma:** consultar `.agents/skills/export-reels/SKILL.md` o `.agents/skills/export-tiktok/SKILL.md` antes de exportar. Las zonas seguras se definen únicamente en `brand.md`; los skills remiten a ellas.
6. **Validar antes de entregar:** comprobar parámetros con `ffprobe`, decodificación, audio y composición visual. Registrar qué comprobaciones se realizaron y cualquier limitación pendiente; no declarar un export validado solo porque FFmpeg terminó correctamente.

## Producción guiada por especificaciones (SDD)

Para crear un vídeo o modificar sustancialmente su objetivo, guion o composición, usar [.agents/skills/video-sdd/SKILL.md](./.agents/skills/video-sdd/SKILL.md). Mantener en `videos/<id>/`:

- `spec.md`: qué se quiere conseguir, alcance, hechos y fuentes, entregables y criterios de aceptación medibles.
- `plan.md`: cómo producirlo, guion por escenas, recursos y decisiones técnicas.
- `direccion-visual.md`: propuesta visual, técnica por escena, fotogramas de prueba y resultado de la revisión de estilo.
- `tasks.md`: tareas vinculadas a criterios, estado y evidencias de validación.

Partir de las plantillas en [templates/sdd/](./templates/sdd/). Completar la especificación antes de producir; hacer explícitos los supuestos y resolver solo las dudas que bloqueen el trabajo. No exigir aprobación entre fases si la petición ya autoriza continuar. Una petición de planificación no autoriza producir ni publicar.

Para una reexportación puntual, usar el skill de exportación y actualizar los documentos SDD existentes sin crear un proceso completo innecesario. Si cambia el alcance, actualizar primero `spec.md`, después el plan y las tareas afectados; repetir las validaciones afectadas. No rebajar criterios para ocultar fallos.

Para un vídeo con dirección visual nueva o un rediseño, preparar 2–3 fotogramas representativos y presentarlos al usuario antes de producir todos los gráficos. Esta revisión concreta de estilo es la excepción a no pedir aprobaciones entre fases; no repetirla si el usuario ya aprobó esa dirección y el vídeo mantiene su alcance. Mientras tanto pueden avanzar fuentes, guion y otras tareas independientes. Elegir la técnica por necesidad narrativa, sin adoptar HTML/CSS por defecto ni reducir calidad por rapidez. Registrar la decisión en `direccion-visual.md` según `brand.md`.

`brand.md` conserva las reglas visuales comunes; `MEMORY.md`, las decisiones y aprendizajes reutilizables; los documentos SDD, la definición y evidencia de cada vídeo. Marcar un vídeo como terminado solo cuando los criterios aplicables tengan evidencia; señalar expresamente cualquier bloqueo o comprobación pendiente.

## Documentación técnica con Context7

Para consultas sobre bibliotecas, frameworks, SDK, API, herramientas CLI o servicios cloud (sintaxis, configuración, instalación, migraciones o depuración específica), consultar documentación actual mediante Context7, incluso si la herramienta es conocida.

1. Ejecutar `resolve-library-id` con el nombre y la consulta, salvo que el usuario proporcione un ID exacto `/org/project`.
2. Elegir la coincidencia más relevante por nombre, descripción, reputación y cobertura; usar la versión solicitada cuando corresponda.
3. Ejecutar `query-docs` con el ID elegido y una consulta concreta por concepto.
4. Basar la respuesta o implementación en la documentación obtenida. Si Context7 no está disponible o no tiene cobertura, indicar la limitación y recurrir a documentación oficial.

No es necesario para refactorizaciones, scripts desde cero, lógica de negocio, revisiones de código o conceptos generales que no requieran consultar APIs específicas.
