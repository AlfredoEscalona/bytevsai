---
name: video-sdd
description: Define, planifica y produce vídeos de ByteVsAI mediante especificaciones verificables. Usar al iniciar un vídeo, preparar su especificación o cambiar su objetivo, guion o composición. Para una reexportación puntual, usar export-reels o export-tiktok.
---

# Producción de vídeo con SDD

## Contexto y alcance

Trabajar desde la raíz del proyecto. Leer `AGENTS.md`, `MEMORY.md` y `.agents/rules/brand.md`. Respetar el alcance de la petición: especificar, planificar o producir son entregables distintos; publicar requiere una petición explícita.

Usar `videos/<id>/` para los documentos y derivados del vídeo. Reutilizar el ID existente; para uno nuevo, elegir un nombre descriptivo en minúsculas con guiones y comprobar que no colisiona. No sobrescribir documentos existentes ni modificar `assets/`.

## 1. Especificar

Crear `spec.md` a partir de [la plantilla](../../../templates/sdd/spec.md), o actualizar el existente. Completar objetivo, audiencia, alcance, duración, hechos y fuentes, entregables y criterios de aceptación antes de producir.

Asignar IDs estables a hechos (`F-01`) y criterios (`CA-01`). Separar evidencia verificada de hipótesis. Registrar URL o ruta, fecha y límites de cada fuente; verificar afirmaciones cambiantes antes de incorporarlas al guion. Aplicar las instrucciones de Context7 del proyecto cuando corresponda.

Documentar supuestos razonables y continuar el trabajo independiente. Preguntar solo por información imprescindible que no pueda inferirse, como el tema si no existe contexto. No presentar una suposición como decisión aprobada ni inventar resultados de una demo.

## 2. Planificar

Crear `plan.md` desde [la plantilla](../../../templates/sdd/plan.md). Relacionar las escenas con hechos y criterios; definir gancho, demostración y cierre. Especificar tiempos, visuales, voz, texto y recursos necesarios.

Consultar el entorno y el método de subtítulos vigentes en `MEMORY.md`; referenciar los márgenes de `brand.md` sin duplicarlos. Mantener el texto y los tiempos de subtítulos como fuente común y adaptar la composición a cada plataforma. Registrar recursos disponibles y los que aún deben conseguirse, con su procedencia y permiso de uso cuando corresponda.

## 3. Ejecutar por tareas

Crear `tasks.md` desde [la plantilla](../../../templates/sdd/tasks.md). Convertir el plan en tareas concretas con IDs, dependencias, criterios cubiertos y evidencia esperada. Ajustar el detalle a la duración y complejidad del vídeo.

Si la petición autoriza producir, ejecutar las tareas y actualizar su estado con resultados reales. No detenerse entre fases para pedir confirmaciones rutinarias. Si solo se solicita planificar, entregar los documentos y dejar producción pendiente.

Antes de exportar, leer el skill correspondiente: [export-reels](../export-reels/SKILL.md) y/o [export-tiktok](../export-tiktok/SKILL.md). Aplicar ambos por defecto según `AGENTS.md`, salvo alcance distinto indicado por el usuario. Estos skills definen codificación y comprobaciones técnicas; SDD añade trazabilidad a la intención del vídeo.

## 4. Validar y cerrar

Registrar en `tasks.md` el resultado y la evidencia de cada criterio de `spec.md`: ruta de informe, archivo, captura o anotación concreta de revisión con fecha. Un comando exitoso no demuestra por sí solo legibilidad, veracidad o sincronización.

Usar estados de validación `pendiente`, `cumple`, `no cumple` o `no aplica` (con motivo). La falta de herramientas o acceso deja una comprobación pendiente, no cumplida. Corregir fallos y repetir solo las comprobaciones afectadas.

Si cambia el objetivo o un requisito, actualizar la especificación, plan y tareas afectados y registrar el motivo. No reducir los criterios únicamente para dar por válido un resultado fallido.

Actualizar `MEMORY.md` con el ID, tema, estado, ubicación de los documentos y aprendizajes reutilizables. Entregar las rutas y el estado real: especificado, planificado, en producción, bloqueado o terminado. Reservar `terminado` para un vídeo producido con todos sus criterios aplicables cumplidos; no confundirlo con haber terminado la planificación.
