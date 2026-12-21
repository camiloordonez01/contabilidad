<!--
Sync Impact Report — material temporal de revisión; retirar antes del commit.
Versión: plantilla sin versión ratificada → 1.0.0 (adopción inicial).
Principios: los cinco espacios de plantilla se concretan en I. Límites arquitectónicos,
II. Compatibilidad de APIs, III. Autorización efectiva, IV. Exactitud contable y
V. Pruebas según comportamiento y riesgo.
Secciones añadidas: Fuentes y alcance; Verificación y entrega; gobernanza concretada.
Secciones eliminadas: ninguna; se retiran ejemplos e instrucciones de plantilla.
TODOs o valores diferidos: ninguno en esta constitución. Las decisiones contables aún
no acordadas permanecen pendientes en la documentación de dominio.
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

## Fuentes y alcance

Esta constitución resume las reglas vigentes; el detalle operativo permanece en:

- [Frontend](../../frontend/AGENTS.md), su [arquitectura](../../frontend/docs/architecture.md),
  [ADR](../../frontend/docs/decisions/) y
  [fundamentos contables](../../frontend/docs/domain/accounting-foundations.md).
- [Backend](../../backend/AGENTS.md), su [arquitectura](../../backend/docs/architecture.md),
  [ADR](../../backend/docs/adr/), [HTTP](../../backend/docs/http.md),
  [seguridad](../../backend/docs/security.md) y [persistencia](../../backend/docs/persistence.md).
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

## Governance

Cada enmienda documenta motivo, reglas afectadas y fuentes, actualiza versión y fecha y se
revisa junto con su impacto en contratos y consumidores. Un cambio de política arquitectónica
requiere ADR y controles coherentes. El versionado es semántico: MAJOR para redefiniciones
incompatibles, MINOR para principios o exigencias añadidos y PATCH para aclaraciones.
La revisión de cada cambio comprueba estos principios y las guías aplicables; si un control
no automatiza una regla, se aporta evidencia manual concreta sin equipararla a una prueba.

**Version**: 1.0.0 | **Ratified**: 2026-12-18 | **Last Amended**: 2026-12-18
