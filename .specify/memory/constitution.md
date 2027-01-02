<!--
Sync Impact Report — material temporal de revisión; retirar antes del commit.
Versión: 1.1.0 → 1.2.0 (nuevo principio de historial y documentos transaccionales).
Principios añadidos: VII. Historial y trazabilidad de las operaciones.
Principios anteriores: I–VI conservados.
Secciones actualizadas: Fuentes y alcance; Verificación y entrega.
Secciones eliminadas: ninguna.
Motivo: que toda feature nazca con historial y que ventas y compras compartan las reglas de
persistencia, idempotencia, relación entre documentos y consumo de cantidades.
TODOs o valores diferidos: pendientes por módulo en backend/docs/transactional-documents.md.
Plantillas y comandos dependientes: sin cambios; consultan esta constitución en ejecución.
-->
# Contabilidad Constitution

## Core Principles

### I. Límites arquitectónicos

El frontend conserva `app` para composición, `pages` para pantallas, `modules` para capacidades
y `shared` para piezas transversales. Los módulos se consumen por su API pública;
`shared` no depende de capas superiores ni los módulos de páginas o `app`.
En backend, domain protege invariantes, application coordina casos de uso e infrastructure
implementa adaptadores. Domain/application y contratos puros no importan librerías externas.
Se respeta la tabla de dependencias vigente, incluida la excepción acotada de
`platform/storage/contracts`. Los contextos exponen contratos puros y capacidades públicas
declaradas; sus implementaciones son privadas y su composición permanece acíclica.
`platform` conserva mecanismos técnicos y `shared-kernel` conceptos de dominio acordados.
El directorio `infrastructure/` conserva despliegue y operación; cada aplicación conserva
sus verificaciones y el backend sus migraciones.
En los contextos que agrupan capacidades por módulo, el código funcional vive bajo
`contexts/<context>/modules/<module>/`; `domain`, `application` e `infrastructure` no se
duplican en la raíz del contexto. Los contratos públicos y la persistencia compartida
pueden permanecer en la raíz cuando la convención existente del contexto así lo establece.
Cada entidad, modelo de persistencia y mapper tiene un archivo propio. Los modelos ORM son
clases decoradas, los mappers exponen métodos estáticos y los errores de operación se ubican
en `application/errors`; solo las violaciones de invariantes puras pertenecen al dominio.

### II. Compatibilidad de APIs

Los cambios conservan los contratos públicos existentes, salvo cambio solicitado explícitamente.
Se mantienen rutas, DTOs, estados HTTP, códigos, envolturas y contratos de acceso consumidos
por el frontend. Un cambio explícito actualiza documentación y pruebas de sus consumidores.
HTTP y ORM se traducen en adaptadores: no se exponen modelos de persistencia como DTOs.

### III. Autorización efectiva

Cada operación protegida comprueba en servidor actor confiable, permisos vigentes y alcance
del recurso y empresa; se deniega por defecto. Un identificador del navegador, el nombre
de un rol o un control visual no acreditan permiso. La política protege también el caso
de uso fuera de HTTP. Respuestas y logs no exponen secretos ni datos sensibles prohibidos
por la guía de seguridad.

### IV. Exactitud contable y persistencia

Antes de cálculos monetarios se documentan moneda, rango, escala, redondeo, conversiones
y representación HTTP/DB. Se usan cálculos exactos, sin punto flotante binario; los contratos
monetarios siguen las cadenas decimales de los fundamentos contables. El servidor recalcula
y confirma totales; la previsualización y el redondeo demo no definen la política contable.
Se distinguen fecha contable, instante UTC y zona de negocio.
Cada escritura define atomicidad y protección de concurrencia; se reutilizan los mecanismos
transaccionales existentes cuando cubren su semántica. Las migraciones son explícitas y
se ejecutan por CLI antes del arranque: sin `synchronize` ni edición de migraciones aplicadas.

### V. Pruebas según comportamiento y riesgo

Todo cambio de dominio prueba invariantes, resultados observables y fallos relevantes.
Los cálculos contables prueban precisión, redondeo y límites de la política acordada.
Autorización cubre acceso permitido, denegado y recursos ajenos, incluidos identificadores
manipulados. Persistencia verifica reconstrucción y precisión con PostgreSQL real, además
de rollback, constraints y carreras cuando apliquen. Las migraciones comprueban instalación
y evolución o recuperación según el cambio. Los contratos HTTP afectados tienen pruebas
de integración/e2e pertinentes. Los checks de arquitectura no sustituyen estas garantías.
Las bases de pruebas son aisladas, terminan en `_test` y las suites que comparten base
se ejecutan secuencialmente.

### VI. UI y UX como parte de la entrega

Todo cambio que cree o modifique una interfaz incluye diseño visual y experiencia de uso,
aunque la solicitud inicial solo describa negocio. Esta obligación rige con o sin Spec Kit.
Se aplica la referencia visual vigente del proyecto y se reutilizan sus composiciones,
componentes y tokens; las capacidades compartidas que falten se amplían en su propietario.
Los recorridos definen navegación, jerarquía de acciones, validación y respuesta al usuario,
incluidos carga, vacío, error, éxito, permisos y conflictos cuando correspondan.
Las etiquetas visibles están en español y no exponen códigos internos como texto de producto.
La implementación sigue los patrones vigentes de listados y formularios, incluido el uso
en móvil, teclado y foco. La UI se verifica renderizada con datos representativos.
Esta regla asegura que completar la lógica también entregue una interfaz usable y coherente.

### VII. Historial y trazabilidad de las operaciones

Toda acción efectiva que modifique información de la empresa deja un registro inmutable con
responsable, instante y cambios directos, confirmado en la misma transacción. Al eliminar una
línea o un registro se conserva completa la fila previa. La interfaz muestra ese historial en
la ficha. Terceros mantiene su historial actual hasta que se trabajen los cambios de ese módulo.
Los documentos transaccionales comparten un contrato de identidad, líneas, reintentos, origen,
consumo de cantidades, cierre y anulación. Una repetición no duplica documentos ni consumos.
Una relación entre documentos sin política aprobada permanece deshabilitada.

## Fuentes y alcance

Esta constitución resume las reglas vigentes; el detalle operativo permanece en:

- [Frontend](../../frontend/AGENTS.md), su [arquitectura](../../frontend/docs/architecture.md),
  [ADR](../../frontend/docs/decisions/) y
  [fundamentos contables](../../frontend/docs/domain/accounting-foundations.md).
- UI/UX: [política visual](../../frontend/docs/design-system/shadcnuikit.md),
  [referencia vigente](../../frontend/docs/design-system/kivo.md),
  [listados](../../frontend/docs/patterns/list-page.md) y
  [formularios](../../frontend/docs/patterns/form-page.md).
- [Backend](../../backend/AGENTS.md), su [arquitectura](../../backend/docs/architecture.md),
  [ADR](../../backend/docs/adr/), [HTTP](../../backend/docs/http.md),
  [seguridad](../../backend/docs/security.md) y [persistencia](../../backend/docs/persistence.md).
- Historial y documentos: [historial de cambios](../../backend/docs/change-history.md) y
  [documentos transaccionales](../../backend/docs/transactional-documents.md).
- [Infraestructura](../../infrastructure/README.md).

Los ADR sustituidos conservan valor histórico; se aplica su decisión vigente.
No se deducen país fiscal, impuestos, facturación electrónica, cierres ni plan de cuentas.
Balance, cierre, inmutabilidad o reversión requieren acuerdo del contexto antes de implementarse.

## Verificación y entrega

Se ejecutan los checks del área afectada: frontend `pnpm check` y builds/e2e según
su [guía de verificación](../../frontend/docs/engineering/verification.md); backend
`npm run verify` para código y suites pertinentes de integración/e2e para persistencia/HTTP
según [testing](../../backend/docs/testing.md); infraestructura, sus verificaciones documentadas.
Un cambio exclusivamente documental se valida como tal, sin reconstruir bases.
La entrega informa qué se ejecutó, resultados y pendientes; no oculta fallos ni presenta
comprobaciones no ejecutadas como exitosas.

Para features con interfaz, los artefactos de Spec Kit recogen esta obligación explícitamente:

- `spec.md` define recorridos y criterios de aceptación de uso, incluidos estados alternativos.
- `plan.md` incluye un contrato UI/UX o referencia un `ui-ux.md` de la feature. El contrato
  identifica pantallas y estados, composición, componentes existentes, adaptación móvil,
  interacciones y criterios observables de conformidad con la referencia vigente.
- `tasks.md` incluye implementación y verificación visual por recorrido, con referencias
  al contrato y a los requisitos. Crear una pantalla sin esos criterios no acredita cierre.
- El análisis comprueba esa trazabilidad antes de implementar. La convergencia comprueba
  también el principio VI y su evidencia, aunque las tareas estén marcadas como completadas.

Si la feature modifica información de la empresa, `plan.md` declara los registros auditables,
sus acciones, la política de campos y dónde se muestra el historial, o justifica su ausencia.
Si crea documentos transaccionales, `spec.md` resuelve los pendientes aplicables y `tasks.md`
incluye los casos de prueba exigidos por su guía.

Si no hay impacto en interfaz, el plan registra el motivo y no exige un contrato UI/UX.
Fuera de Spec Kit se documentan las mismas decisiones y evidencias en el cambio.
Para cerrar trabajo de UI/UX se registran recorridos y estados revisados, capturas,
viewport y tema, resultado y diferencias justificadas respecto a la referencia.
Se revisan escritorio, tablet y móvil, claro y oscuro, teclado, foco y contenido largo,
según la política visual y la guía de verificación. Un build, un e2e funcional o una captura
sin comparación no demuestran conformidad visual. Si no se puede ejecutar una revisión,
se informa como pendiente y el alcance de UI/UX afectado no se declara completado.
Las correcciones de features existentes añaden tareas trazables sin borrar las completadas.

## Governance

Cada enmienda documenta motivo, reglas afectadas y fuentes, actualiza versión y fecha y se
revisa junto con su impacto en contratos y consumidores. Un cambio de política arquitectónica
requiere ADR y controles coherentes. El versionado es semántico: MAJOR para redefiniciones
incompatibles, MINOR para principios o exigencias añadidos y PATCH para aclaraciones.
La revisión de cada cambio comprueba estos principios y las guías aplicables; si un control
no automatiza una regla, se aporta evidencia manual concreta sin equipararla a una prueba.

**Version**: 1.2.0 | **Ratified**: 2026-12-18 | **Last Amended**: 2027-01-01
