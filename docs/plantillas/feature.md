# [Nombre de la feature]

<!--
Cómo usar esta plantilla:
- Las secciones 1 a 9 son obligatorias. Si falta información, escribir «Pendiente de definición» y enlazar la pregunta.
- De las secciones opcionales, conservar solo las que apliquen, sin numerarlas. Eliminar las demás.
- Describir qué debe ocurrir y por qué. No incluir tablas de base de datos, endpoints, componentes, librerías ni tareas.
- Toda regla es Acordada salvo que lleve la marca «Propuesta por validar» o «Pendiente de definición».
- Eliminar los comentarios y los textos entre corchetes al completar el documento.
-->

## 1. Estado y fuentes

- **Estado:** Borrador <!-- Borrador | Listo para ingeniería | Reemplazado -->
- **Actualización:** [AAAA-MM-DD]
- **Aprobación:** Pendiente <!-- Al aprobar: persona y fecha -->
- **Módulo:** [Nombre y enlace al documento del módulo, si existe]
- **Prefijo de identificadores:** [MÓDULO-FEATURE, por ejemplo INV-BOD]
- **Fuentes:** [Solicitud, sección del borrador MVP y documentos relacionados]
- **Especificación de ingeniería:** Pendiente

## 2. Problema y objetivo

[Quién tiene el problema, qué ocurre hoy, qué cambia con la feature y cómo se reconocerá que funcionó.]

## 3. Alcance

### Incluye

| ID | Capacidad | Resultado esperado |
| --- | --- | --- |
| [PREFIJO]-C01 | [Acción que se podrá realizar] | [Resultado observable] |

### No incluye

- [Capacidad excluida y motivo. Indicar si queda para después o si corresponde a otra feature.]

## 4. Actores y permisos

| Actor | Puede | No puede o límite |
| --- | --- | --- |
| [Actor] | [Acciones o IDs de capacidades] | [Restricción; alcance por empresa o sede] |

## 5. Flujos

### [PREFIJO]-F01 — [Nombre del flujo]

- **Capacidades:** [IDs]
- **Condición inicial:** [Quién actúa y qué debe existir antes]
- **Pasos:**
  1. [Acción del actor o respuesta del sistema]
- **Resultado:** [Qué cambió y qué puede ver el actor]
- **Excepciones:** [Qué ocurre cuando algo falla, falta o no está permitido]

## 6. Reglas de negocio

| ID | Regla | Estado |
| --- | --- | --- |
| [PREFIJO]-R01 | [Una sola regla, comprobable y sin ambigüedad] | [Acordado, Propuesta por validar o Pendiente de definición] |

## 7. Información requerida

| Dato | Obligatorio | Condiciones o validaciones de negocio |
| --- | --- | --- |
| [Dato, con el nombre que usa el negocio] | [Sí, no o cuándo] | [Unicidad, valores permitidos, quién lo define, si puede cambiar] |

## 8. Criterios de aceptación

| ID | Relacionado con | Dado | Cuando | Entonces |
| --- | --- | --- | --- | --- |
| [PREFIJO]-CA01 | [IDs de capacidades o reglas] | [Situación inicial] | [Acción] | [Resultado observable] |

## 9. Decisiones y preguntas

### Decisiones

| ID | Decisión | Motivo | Fecha |
| --- | --- | --- | --- |
| [PREFIJO]-D01 | [Qué se decidió] | [Por qué; alternativa descartada si es relevante] | [AAAA-MM-DD] |

### Preguntas abiertas

| ID | Pregunta | Afecta a | ¿Bloquea? | Quién responde |
| --- | --- | --- | --- | --- |
| [PREFIJO]-P01 | [Pregunta concreta] | [IDs] | [Sí o no] | [Persona o rol] |

<!-- ===== SECCIONES OPCIONALES: conservar solo las que apliquen ===== -->

## Impacto contable o fiscal

<!-- Aplica si la feature genera, modifica o condiciona cuentas, comprobantes, impuestos, costos o periodos. -->

[Qué hecho económico se produce, en qué momento, qué efecto tiene y cómo se corrige. Dejar pendiente toda política no acordada.]

## Estados y transiciones

<!-- Aplica si algo pasa por estados, como borrador, abierto, anulado o deshabilitado. -->

| Desde | Acción | Hacia | Quién y condiciones | Efectos |
| --- | --- | --- | --- | --- |
| [Estado] | [Acción] | [Estado] | [Actor y condición] | [Qué cambia] |

## Importación y exportación

<!-- Aplica si entran o salen archivos. -->

[Formato, contenido, duplicados, tratamiento de errores y si se admiten resultados parciales.]

## Efecto en otros módulos

<!-- Aplica si la feature usa o cambia información de otro módulo. -->

| Módulo o feature | Qué necesita o qué cambia | ¿Existe hoy? |
| --- | --- | --- |
| [Módulo] | [Relación funcional] | [Sí, no o parcialmente] |

## Datos existentes

<!-- Aplica si ya hay información registrada que quedará afectada. -->

[Qué debe ocurrir con la información anterior a la feature.]

## Informes y cálculos

<!-- Aplica si hay totales, saldos, costos, porcentajes o reportes. -->

[Fórmula en términos de negocio, filtros, redondeo y al menos un ejemplo numérico completo, validado por el solicitante.]

## Notificaciones

<!-- Aplica si alguien debe enterarse de algo fuera del flujo. -->

[Evento, destinatario, medio y contenido esencial.]

## Expectativas de experiencia de uso

<!-- Aplica si el solicitante tiene expectativas concretas. Su ausencia no exime a ingeniería de cumplir el principio VI de la constitución. -->

[Ubicación esperada en el menú, frecuencia, contexto y dispositivo de uso, información que debe verse primero y referencias aportadas.]

## Volumen y tiempos esperados

<!-- Aplica si la cantidad de información o la rapidez condicionan la utilidad. -->

[Cantidades aproximadas y tiempos aceptables para el negocio.]

## Restricciones del solicitante

<!-- Aplica si hay condiciones explícitas que ingeniería debe respetar, incluidas las técnicas. -->

- [Restricción y motivo.]
