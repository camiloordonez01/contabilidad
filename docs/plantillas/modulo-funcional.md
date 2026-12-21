# Módulo de [nombre]

## 1. Estado y fuentes

- **Estado del documento:** Preliminar.
- **Etapa documentada:** [Nombre o número de etapa y fecha de actualización].
- **Prefijo de identificadores:** [PREFIJO único del módulo].
- **Fuente funcional:** [Enlace al documento de origen y sección o líneas relevantes].
- **Referencias relacionadas:** [Enlaces a otros módulos o criterios vigentes].
- **Artefactos de spec-kit:** Pendientes de generación.

Aplicar las marcas **En borrador**, **Acordado**, **Propuesta por validar** y **Pendiente de definición**, según las [convenciones de documentación](../README.md#cómo-interpretar-los-documentos). No presentar una propuesta como decisión acordada. Una exclusión de etapa no equivale a una pregunta pendiente para esa etapa.

## 2. Objetivo y necesidades

[Explicar para qué existe el módulo, qué necesidad del negocio atiende y qué resultado se espera. Diferenciar la intención explícita de la interpretación propuesta.]

## 3. Alcance funcional

### Incluido en la etapa actual

- [Capacidades incluidas y fuente o acuerdo que las respalda. Distinguir las presentes en el borrador de las acordadas posteriormente.]

### Límites de esta definición

- [Responsabilidades cubiertas por otros módulos o definiciones que este documento no establece. Señalar si el límite es una propuesta.]

### Fuera de la etapa actual

- [Capacidades diferidas y decisiones reservadas a etapas posteriores. Conservar sus identificadores sin tratarlas como requisitos de la etapa actual.]

## 4. Actores y acceso

| Actor funcional | Necesidad o acciones previstas | Estado y preguntas relacionadas |
| --- | --- | --- |
| [Actor] | [Necesidad] | [Origen o propuesta; pregunta pendiente sobre acceso] |

[No inventar roles ni permisos. Referenciar las políticas transversales existentes cuando apliquen.]

## 5. Conceptos del negocio

| Concepto | Significado en este módulo | Estado o fuente |
| --- | --- | --- |
| [Concepto] | [Definición comprensible para negocio] | [Origen o pendiente] |

## 6. Capacidades y trazabilidad

| ID | Capacidad | Resultado funcional esperado | Estado | Fuente |
| --- | --- | --- | --- | --- |
| [PREFIJO-C01] | [Acción] | [Resultado observable; marcar interpretaciones] | [Marca de estado] | [Sección o líneas] |

[No asignar prioridad ni obligatoriedad sin una fuente o acuerdo. La numeración identifica, no prioriza.]

## 7. Flujos funcionales

### [PREFIJO-F01] — [Nombre]

- **Estado:** [Origen o propuesta por validar].
- **Capacidades relacionadas:** [IDs].
- **Actor y condición inicial:** [Quién actúa y qué necesita previamente].
- **Secuencia:** [Pasos numerados desde la intención del actor hasta el resultado].
- **Resultado:** [Cambio o información observable].
- **Alternativas y fallos:** [Comportamientos conocidos y preguntas sobre los desconocidos].

## 8. Reglas de negocio y decisiones

| Tema | Regla, límite o decisión pendiente | Estado | Referencia |
| --- | --- | --- | --- |
| [Tema] | [Regla sustentada o pregunta; no asumir una política ausente] | [Marca de estado] | [Fuente o ID de pregunta] |

### Acuerdos registrados

| ID | Decisión acordada | Fecha | Fuente de validación |
| --- | --- | --- | --- |
| [PREFIJO-D01] | [Decisión explícita] | [AAAA-MM-DD] | [Persona responsable, sesión o documento de validación] |

[Si no hay acuerdos, indicarlo. Al resolver una pregunta, actualizar las secciones afectadas y conservar su ID con el estado resuelto.]

## 9. Información requerida

| Información | Uso funcional | Definición disponible y pendientes |
| --- | --- | --- |
| [Dato o agrupación] | [Para qué se necesita] | [Fuente; obligatoriedad y validaciones solo si están acordadas] |

[Describir información del negocio, no tablas ni contratos técnicos.]

## 10. Dependencias y límites con otros módulos

| Módulo o capacidad relacionada | Relación funcional | Estado o pendiente |
| --- | --- | --- |
| [Módulo] | [Qué información aporta o necesita] | [Fuente o propuesta] |

## 11. Escenarios de aceptación preliminares

### [PREFIJO-CA01] — [Resultado a comprobar]

- **Estado:** [Propuesta por validar, derivado de un acuerdo o fuera de la etapa actual].
- **Capacidades relacionadas:** [IDs].
- **Dado:** [Situación inicial].
- **Cuando:** [Acción del actor].
- **Entonces:** [Resultado observable].
- **Decisiones necesarias:** [IDs pendientes o «Ninguna identificada»].

[Incluir recorridos principales y alternativas relevantes, como información incompleta, ausencia de resultados o relaciones existentes. No fijar resultados para reglas aún no acordadas.]

## 12. Preguntas pendientes y preparación para spec-kit

| ID | Pregunta de negocio | Capacidades afectadas | Estado y resolución o siguiente paso |
| --- | --- | --- | --- |
| [PREFIJO-P01] | [Decisión concreta] | [IDs] | [Pendiente para la etapa, resuelta mediante una decisión o diferida junto con la capacidad] |

[Proponer agrupaciones de capacidades para especificar, sin convertirlas automáticamente en funcionalidades aprobadas. Enlazar los artefactos de spec-kit cuando existan.]
