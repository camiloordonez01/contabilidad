# Implementation Plan: Gestión de terceros con documento único

**Branch**: 001-gestionar-terceros | **Date**: 2026-12-26 | **Spec**: spec.md | **UI/UX**: ui-ux.md

## Summary

Actualizar la funcionalidad de terceros para que cada ficha tenga exactamente un documento de identidad vigente. Cliente, Proveedor, Empleado y Socio serán clasificaciones acumulables que comparten ese documento. Se retirarán los documentos adicionales y la asociación de un documento diferente por clasificación, se migrarán las fichas heredadas con una resolución explícita y se conservarán historial, unicidad, importación asíncrona y autorización.

La solución reutiliza el contexto NestJS/TypeScript, PostgreSQL/TypeORM, React/Vite y el worker existente. El contrato HTTP, el parser y writer de Excel, el formulario, el detalle, el historial y las pruebas se alinean con una propiedad singular identification.

## Technical Context

### Ampliación: permisos explícitos — 2026-12-27

La [matriz de permisos](permissions.md) reemplaza las autorizaciones basadas en nombres de roles. Se amplían catálogo, validaciones de identidad y constraint ORM/SQL mediante una migración adicional; ambos roles reciben las siete concesiones. Cada caso de uso exige lectura y su operación. El importador utiliza un preparador interno sin escrituras y conserva autorización por fila sin requerir alta manual. El frontend consume capacidades explícitas y conserva consultas autorizadas después de un rechazo de escritura. Pruebas y evidencia se registran en [validación de permisos](validation-permissions.md).

**Language/Version**: TypeScript; backend Node >=24.11 <25 con NestJS; frontend React 19.3.1 y Vite

**Primary Dependencies**: TypeORM, pg, class-validator, Swagger, exceljs, TanStack Query/Router, Jest, Vitest y Playwright

**Storage**: PostgreSQL para terceros, identidad, historial e importaciones; almacenamiento de objetos existente para libros y reportes

**Testing**: Jest para backend unitario, arquitectura, integración y e2e; Vitest para frontend; Playwright para recorridos de navegador; PostgreSQL real para persistencia

**Target Platform**: Aplicación web con monolito Nest, SPA Vite y worker de trabajos reutilizable

**Project Type**: Aplicación web con API HTTP, interfaz SPA y procesamiento asíncrono

**Performance Goals**: Búsqueda paginada p95 menor de 500 ms en un directorio de 1.000 contactos en pruebas locales; validar y procesar 5.000 filas sin bloquear una petición HTTP; una sola ejecución concurrente por importación

**Constraints**: Autorización por actor, rol, empresa y recurso en cada acción; escrituras atómicas; migraciones explícitas sin synchronize; unicidad por empresa, país, tipo y número normalizado, incluidos deshabilitados; exactamente un documento vigente por ficha; máximo 5.000 filas; hasta tres reintentos automáticos; sin bytes de libros ni credenciales en mensajes de trabajo

**Scale/Scope**: Primera etapa del directorio de terceros, con cuatro clasificaciones fijas, categorías, etiquetas, importación/exportación y migración de fichas heredadas. No incluye operaciones contables, impuestos, nómina ni eliminación definitiva.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

- **I. Límites arquitectónicos — PASS**. El dominio permanece en backend/src/contexts/third-parties y la interfaz en frontend/src/modules/third-parties. Los contratos públicos siguen en la raíz del contexto; el scheduler y almacenamiento quedan en sus adaptadores de plataforma.
- **II. Compatibilidad de APIs — PASS CON CAMBIO EXPLÍCITO**. POST y PATCH pasan de identifications[] y classificationIdentifications a identification singular. contracts/http.md documenta el cambio y 422 para payloads antiguos; no hay conversión silenciosa.
- **III. Autorización efectiva — PASS**. Las consultas, reemplazos, importación, reanudación y descargas vuelven a comprobar actor, permisos explícitos, empresa y recurso según la [matriz de permisos](permissions.md). El worker autoriza cada fila pendiente; el nombre del rol no concede acceso.
- **IV. Exactitud y persistencia — PASS**. La migración es forward-only, la selección canónica es auditable, el reemplazo es atómico y la unicidad se aplica también a fichas deshabilitadas. No hay cálculos monetarios.
- **V. Pruebas según comportamiento y riesgo — PASS**. Se planifican invariantes de una identidad, migración con ambigüedad, carreras, conflictos de versión, API, Excel, idempotencia, permisos y e2e.
- **VI. UI y UX — PASS CON EVIDENCIA PENDIENTE**. Se conserva Kivo y los componentes compartidos, se elimina el selector por clasificación y se exige Documento de identidad singular. La evidencia renderizada en los seis pares de viewport/tema, teclado y foco se registra durante implementación; la evidencia histórica no acredita este cambio.

Todos los gates pasan; no se requiere Complexity Tracking.

## Phase 0: Research

Investigación consolidada en research.md:

- se mantiene la arquitectura actual;
- la identidad vigente es singular y el historial queda separado;
- la migración nueva detecta múltiples documentos y bloquea casos sin elección explícita;
- el contrato HTTP y Excel rechaza representaciones múltiples;
- la idempotencia y el worker existentes se conservan;
- la UI presenta una única sección de documento y mantiene navegación, estados y accesibilidad.

No quedan NEEDS CLARIFICATION.

## Phase 1: Design

- data-model.md define ThirdParty, IdentityDocument singular, IdentificationChange, clasificaciones, importaciones y la migración de casos heredados.
- contracts/http.md define entradas y respuestas con identification singular, errores 409/422, plantilla Contactos única y exportación de una fila por contacto.
- contracts/background-jobs.md conserva estados, reintentos, autorización e idempotencia del worker.
- quickstart.md contiene validación automatizada, escenarios de ficha, Excel, migración y revisión visual.
- ui-ux.md actualiza el bloque de Documento de identidad, detalle, edición, historial, importación y estados de migración para eliminar referencias a documentos adicionales y clasificación por documento.

### Decisiones de implementación

1. **Persistencia y migración**
   - Añadir una migración posterior a 1800000000003-ClassificationDocuments.ts; no editar migraciones históricas.
   - Detectar terceros con más de un documento vigente.
   - Resolver cada caso mediante selección explícita del documento canónico, registrar action migrated y retirar los demás de la vigencia.
   - Bloquear edición o activación de casos no resueltos.
   - Aplicar la restricción de un documento vigente por tercero y conservar la unicidad por empresa.

2. **Dominio y aplicación**
   - Sustituir colecciones, isPrimary y classificationIdentificationIds por identification singular.
   - Retirar o dejar sin uso classification-documents.ts y sus casos de uso.
   - Mantener reemplazo atómico, historial append-only, liberación de documentos retirados e idempotencia de importación.

3. **HTTP y Excel**
   - Actualizar DTOs, controladores, Swagger y adaptadores para identification singular.
   - Hacer que el parser de entrada, la plantilla y la exportación trabajen solo con Contactos. El informe de errores añade la hoja diagnóstica Errores exigida por FR-022.
   - Rechazar hojas, columnas o payloads de documentos adicionales con mensajes localizables y 422.
   - Mantener las rutas, estados de importación, reanudación y exportación existentes.

4. **Frontend**
   - Actualizar third-party-form.schema.ts, third-parties-api.ts, create/edit/detail e identification-history.
   - Presentar una sola sección Documento de identidad y clasificaciones independientes.
   - Mostrar un estado de resolución para fichas heredadas ambiguas.
   - Reutilizar PageHeader, ListFilters, CollectionPanel, DataTable, Sheet y controles compartidos.
   - Mantener URL, borrador, permisos, validación, conflicto, éxito, responsive, claro/oscuro, teclado y foco.

5. **Verificación**
   - Backend: unitarias de invariantes, integración PostgreSQL de migración/unicidad/rollback, contratos HTTP, parser/writer, worker y carreras.
   - Frontend: Vitest para esquema/API/vistas y Playwright para alta, edición, migración, importación, exportación y errores.
   - Ejecutar la revisión visual exigida por la constitución en escritorio, tablet y móvil, ambos temas y teclado/foco; registrar capturas, viewport y resultado.

## Project Structure

### Documentation (this feature)

    specs/001-gestionar-terceros/
    ├── plan.md
    ├── research.md
    ├── data-model.md
    ├── quickstart.md
    ├── contracts/http.md
    ├── contracts/background-jobs.md
    ├── ui-ux.md
    └── tasks.md

### Source Code

    backend/src/contexts/third-parties/
    ├── modules/third-parties/domain/
    ├── modules/third-parties/application/
    ├── modules/third-parties/infrastructure/parsers/
    ├── modules/third-parties/infrastructure/adapters/
    └── infrastructure/persistence/migrations/

    frontend/src/modules/third-parties/
    ├── api/
    ├── schemas/
    ├── components/
    ├── hooks/
    └── views/

**Structure Decision**: mantener el contexto backend y el módulo frontend existentes. Las reglas de identidad permanecen dentro del módulo de terceros; los componentes visuales se reutilizan desde shared sin trasladar reglas de negocio.

## Re-evaluación de Constitution Check después del diseño

- **I — PASS**: el diseño no mueve responsabilidades fuera del contexto ni introduce una capa arquitectónica nueva.
- **II — PASS CON CAMBIO EXPLÍCITO**: el contrato singular, los errores para clientes antiguos y la actualización de consumidores están documentados.
- **III — PASS**: migración, lectura de ambigüedad, importación, reanudación y descarga mantienen autorización por operación.
- **IV — PASS**: la migración conserva auditoría, el reemplazo es atómico y las restricciones impiden múltiples documentos vigentes.
- **V — PASS**: quickstart.md y el plan de pruebas cubren comportamiento, integridad, concurrencia, permisos y recuperación.
- **VI — PASS CON EVIDENCIA PENDIENTE**: la composición y los estados están definidos en spec.md y ui-ux.md; la conformidad renderizada se cerrará durante implementación con evidencia nueva.

El diseño queda listo para generar tareas con speckit-tasks.
