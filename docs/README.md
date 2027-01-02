# Documentación funcional del software contable

Este proyecto es un **software contable**. Su alcance previsto reúne la gestión de terceros, inventario, ventas, compras, cartera, tesorería y contabilidad, de acuerdo con el [borrador de funcionalidades MVP](../borrador%20funcionalidades%20MVP.md).

Esta carpeta organiza la definición funcional del producto: qué necesidades atiende cada módulo, qué acciones permite, qué reglas requieren acuerdo y cómo reconocer un resultado correcto. Las funcionalidades aquí descritas son previstas; su inclusión no acredita que estén implementadas.

La documentación está dirigida a responsables del producto, personas que conocen el negocio y al equipo que convertirá estas definiciones en especificaciones con spec-kit.

## Índice

| Documento | Propósito | Estado |
| --- | --- | --- |
| [Módulo de terceros](modulos/terceros.md) | Definir la primera etapa de contactos, categorías jerárquicas, etiquetas e intercambio de archivos, con acuerdos y alcance futuro separados. | Preliminar con acuerdos funcionales |
| [Plantilla de feature](plantillas/feature.md) | Definir una funcionalidad concreta para entregarla a ingeniería. | Disponible |
| [Plantilla de módulo funcional](plantillas/modulo-funcional.md) | Mantener una estructura común para documentar los siguientes módulos. | Disponible |

Los demás módulos mencionados en el borrador todavía no tienen documento funcional en esta carpeta.

### Features

| Feature | Módulo | Estado | Especificación |
| --- | --- | --- | --- |
| [Bodegas](features/inventario/bodegas.md) | Inventario | Listo para ingeniería | Pendiente |
| [Rediseño de listas de precios](features/inventario/listas-de-precios.md) | Inventario | Listo para ingeniería | Pendiente |
| [Historial de cambios](features/transversal/historial-de-cambios.md) | Transversal | Listo para ingeniería | Pendiente |

Las features anteriores a este flujo tienen su especificación en spec-kit: [terceros](../specs/001-gestionar-terceros/spec.md), [perfil de empresa](../specs/002-editar-perfil-empresa/spec.md), [sedes](../specs/003-gestionar-sedes/spec.md) y [productos](../specs/004-gestionar-productos/spec.md).

## Definir una nueva feature

1. Iniciar una conversación con `/definir-feature` en Claude Code o `$definir-feature` en Codex, seguido de lo que se quiere lograr.
2. Responder las rondas de preguntas. El avance se guarda en `features/<modulo>/<feature>.md`; para retomarlo, invocar la skill con esa ruta.
3. Aprobar el documento. Solo entonces pasa de **Borrador** a **Listo para ingeniería**.
4. Ingeniería lo usa como entrada de `$speckit-specify` y decide cómo implementarlo.

El documento de la feature es la fuente del **qué**. Si durante la especificación o implementación cambia algo funcional, se actualiza primero ese documento y después los artefactos de spec-kit. Las instrucciones completas están en la [skill `definir-feature`](../.agents/skills/definir-feature/SKILL.md).

## Organización

- `features/<modulo>/`: un documento por funcionalidad, con el detalle que necesita ingeniería.
- `modulos/`: un documento funcional por módulo, con nombre en minúsculas y palabras separadas por guiones. Reúne conceptos y reglas compartidas y enlaza sus features sin repetir el detalle.
- `plantillas/`: estructuras reutilizables para crear nuevos documentos.
- Este README: contexto del producto, índice y convenciones de documentación.

Para agregar un módulo, copiar la plantilla, completar sus secciones y añadirlo al índice. Conservar los títulos para facilitar la lectura y comparación entre módulos. Si una sección aún no tiene información, escribir «Pendiente de definición»; si no aplica, explicar brevemente el motivo.

## Cómo interpretar los documentos

Cada afirmación funcional debe distinguir su origen o grado de definición:

| Marca | Significado |
| --- | --- |
| **En borrador** | La intención aparece en la fuente MVP. Sus detalles aún pueden requerir aclaración; no equivale a una regla aprobada. |
| **Acordado** | Una decisión fue confirmada por la persona responsable del producto. Debe quedar registrada con su fecha y fuente de validación. No acredita implementación. |
| **Propuesta por validar** | Desarrollo funcional sugerido para facilitar la discusión, como un flujo o escenario de aceptación. |
| **Pendiente de definición** | Falta información o una decisión de negocio. No se debe completar por inferencia. |

Usar identificadores estables con un prefijo por módulo: por ejemplo, `TER-C01` para capacidades, `TER-F01` para flujos, `TER-CA01` para escenarios de aceptación, `TER-P01` para preguntas y `TER-D01` para decisiones. En las features, añadir al prefijo del módulo el de la feature: por ejemplo, `INV-BOD-R01` para una regla de Bodegas. Mantenerlos cuando cambie el texto y no reutilizar los retirados para otro significado. Cada documento declara su prefijo al inicio.

Los documentos deben enlazar las fuentes y señalar la sección o las líneas que sustentan las capacidades. Las propuestas deben identificarse como tales. Cuando se resuelva una pregunta, registrar la decisión, su fecha y la referencia que la respalda. Distinguir el alcance de la etapa actual de las funcionalidades futuras: una funcionalidad diferida no es una pregunta pendiente que deba resolverse para empezar la etapa actual.

## Uso como entrada para spec-kit

Para una feature con documento propio, usarlo directamente como entrada de `$speckit-specify`. Los pasos siguientes aplican cuando se parte de un documento de módulo.

1. Elegir un módulo y las capacidades que se van a especificar. El documento completo no obliga a tratarlas como una única funcionalidad.
2. Proporcionar el documento funcional, sus fuentes y los identificadores seleccionados como entrada de `$speckit-specify`. Pedir historias, requisitos y criterios de éxito trazables a esas capacidades.
3. Resolver las preguntas que afecten a esa funcionalidad con `$speckit-clarify` y con las personas responsables del negocio. Respetar los acuerdos registrados y las exclusiones de la etapa; mantener visibles las decisiones todavía pendientes.
4. Revisar la especificación antes de continuar con `$speckit-plan` y `$speckit-tasks`, siguiendo el [flujo de spec-kit del proyecto](../flujo%20spec%20kit.md).
5. Registrar en el documento del módulo los enlaces a los artefactos generados y las decisiones acordadas. Los artefactos de spec-kit conservan el detalle de la funcionalidad especificada; este documento conserva el contexto funcional del módulo.

Ejemplo de entrada para la etapa de especificación:

> Usa `docs/modulos/terceros.md` como contexto funcional. Especifica las capacidades [identificadores seleccionados]. Distingue lo presente en el borrador de las propuestas por validar y resuelve las preguntas pendientes que condicionen el alcance. No asumas reglas contables o fiscales ausentes.

Estos documentos no sustituyen las especificaciones de spec-kit ni describen APIs, esquemas de base de datos, pantallas definitivas o tareas de implementación.

## Límites y referencias

El módulo de terceros toma Colombia como país inicial e incluye terceros extranjeros, con identificación básica. Este acuerdo no establece impuestos, facturación electrónica, plan de cuentas, políticas monetarias ni reglas de contabilización. Cada módulo debe declarar sus acuerdos y los límites de su etapa antes de especificar comportamientos que dependan de ellos.

Consultar también la [constitución del proyecto](../.specify/memory/constitution.md) y los [fundamentos contables existentes](../frontend/docs/domain/accounting-foundations.md). Estos documentos funcionales no reemplazan las políticas transversales vigentes del proyecto.
