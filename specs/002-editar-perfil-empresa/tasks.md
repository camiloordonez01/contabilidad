---
description: "Ejecución y verificación de Configuraciones → Perfil empresa"
---

# Tasks: Editar el perfil de la empresa

[Especificación](spec.md) · [Plan](plan.md) · [Investigación](research.md) · [Modelo](data-model.md) · [Contrato HTTP](contracts/company-profile.md) · [UI/UX](ui-ux.md) · [Guía de validación](quickstart.md)

**Reconciliación del 28 de diciembre de 2026.** Se recuperaron el alcance y los identificadores T001–T074 del diseño inicial. Los textos se ajustaron al código encontrado. El [historial de 56 tareas](evidence/tasks-legacy-056.md) conserva íntegramente las marcas anteriores. Consultar la [correspondencia y las diferencias verificadas](evidence/reconciliation.md) antes de usar rangos de otros chats.

- `[X]` indica alcance comprobado en el código o mediante la evidencia indicada. `[ ]` incluye trabajo parcial, verificaciones sin evidencia suficiente y tareas aún sin iniciar. Conservar los avances existentes y completar solo lo que falte.
- Rutas desde la raíz del proyecto. Los enlaces de campos remiten a la fila homónima de «Empresa y perfil único» en el modelo. El nombre antes del punto identifica el agregado. Los nombres de archivo nuevos indican destinos previstos.
- `[P]` señala trabajo en archivos independientes una vez satisfechas las dependencias del grupo. Ejecutar las suites con servicios compartidos en serie. Registrar los resultados en la evidencia de cada recorrido.
- **Prioridad de corrección.** Antes de habilitar escrituras, completar T012, T036–T038 y T050 con las pruebas de autorización y consistencia. Evitar que una reconsulta cambie la versión base de un borrador en T039 y T060. Ver el orden de reanudación al final.

## Phase 1: Setup

**Objetivo.** Conservar las decisiones y completar la referencia de partida sin reconstruir evidencia inexistente.

- [x] T001 [P] Documentar el propietario de la ficha y la composición acíclica con IdentityAccessModule y OrganizationsQueryModule en `backend/docs/adr/0009-company-profile.md`.
- [x] T002 [P] Completar en `backend/src/contexts/organizations/docs/README.md` el acuerdo de cálculo del NIT ya documentado en `backend/src/contexts/third-parties/docs/README.md` y `backend/src/shared-kernel/README.md`. Identificar responsables, consumidores y vectores comunes.
- [x] T003 [P] Completar la matriz A–G en `specs/002-editar-perfil-empresa/evidence/ui-ux.md` según [UI/UX](ui-ux.md). Corregir F y G, separar estados históricos y vigentes, identificar referencias Kivo por tamaño y tema y registrar lagunas de capturas previas.
- [x] T004 Actualizar `specs/002-editar-perfil-empresa/evidence/verification.md` con la disponibilidad de servicios aislados, versiones, estado de los checks y alcance del inventario de permisos y HTTP de partida. Conservar los resultados históricos, fechar las verificaciones actuales e identificar lo que ya no se puede medir retrospectivamente.

## Phase 2: Foundational

**Objetivo.** Validar permisos, migraciones e invariantes compartidas de las cuatro historias.

- [x] T005 [P] Cubrir respuesta previa, permisos mixtos, solo lectura, renovación y revocación en `frontend/src/modules/identity/session/model/contracts.test.ts` y `frontend/src/modules/identity/session/state/session-controller.test.ts`.
- [x] T006 [P] Extender `backend/tests/integration/company-profile-migrations.integration-spec.ts` para ejecutar ambas migraciones sobre PostgreSQL aislado además de inspeccionar SQL. Probar instalación, evolución con datos, concesiones y revisiones, restricciones, reversión y reaplicación sin duplicados.
- [x] T007 [P] Compartir la regla de [`OrganizationEntity.nit`](data-model.md) y [`OrganizationEntity.verificationDigit`](data-model.md) en `backend/src/shared-kernel/tax-identification/nit-check-digit.ts` y su prueba, con delegación desde `backend/src/contexts/third-parties/modules/third-parties/domain/value-objects/identification.vo.ts` (FR-005).
- [x] T008 Admitir en `frontend/src/modules/identity/session/model/contracts.ts` las dos concesiones de perfil empresarial conservando las nueve anteriores. Verificar T005 antes de activar el cambio (FR-002).
- [x] T009 Ampliar `backend/src/contexts/identity/contracts/permissions.ts`, conservar PROFILE_PERMISSIONS personal, verificar la salida de `backend/src/contexts/identity/modules/access/infrastructure/adapters/in/http/dtos/effective-access.dto.ts` y la política en `backend/src/contexts/identity/modules/access/application/access-policy.spec.ts`.
- [x] T010 [P] Registrar `backend/src/contexts/identity/infrastructure/persistence/migrations/1798416000000-AddCompanyProfilePermissions.ts` en `backend/src/contexts/identity/infrastructure/persistence/identity.database.ts` con concesiones iniciales, revisión de roles y reversión según el [modelo](data-model.md).
- [x] T011 [P] Contrastar `backend/src/contexts/organizations/infrastructure/persistence/migrations/1798416000001-AddCompanyProfile.ts` y `backend/src/contexts/organizations/infrastructure/persistence/organizations.database.ts` con [`OrganizationEntity.id`](data-model.md), [`OrganizationEntity.name`](data-model.md), [`OrganizationEntity.nit`](data-model.md), [`OrganizationEntity.verificationDigit`](data-model.md), [`OrganizationEntity.address`](data-model.md), [`OrganizationEntity.city`](data-model.md), [`OrganizationEntity.phone`](data-model.md), [`OrganizationEntity.email`](data-model.md), [`OrganizationEntity.logo_key`](data-model.md), [`OrganizationEntity.version`](data-model.md), [`OrganizationEntity.last_change_id`](data-model.md), [`OrganizationEntity.created_at`](data-model.md) y [`OrganizationEntity.updated_at`](data-model.md). Corregir con migración posterior registrada el dígito persistido y el índice sin unicidad. Verificar datos previos y referencias duplicadas antes de aplicar. No reescribir migraciones aplicadas.
- [x] T012 [P] Completar `backend/src/contexts/organizations/modules/organizations/application/ports/out/company-profile-access.port.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/identity/company-profile-access.adapter.ts`. Comprobar empresa y lectura en toda operación y exigir también edición para guardar en la misma resolución de permisos. Denegar edición aislada incluso fuera de HTTP (FR-002).
- [x] T013 [P] Definir en `backend/tests/setup/identity-browser-harness.ts` y `frontend/e2e/fixtures/real-identity.ts` las funciones de empresas A/B, dos editores de A, consulta, revocación y restauración de permisos. Dejar la inicialización efectiva de datos y logo a T029.
- [x] T014 Completar creación y restauración en `backend/src/contexts/organizations/modules/organizations/domain/entities/organization.entity.ts`, `backend/src/contexts/organizations/modules/organizations/domain/entities/organization.entity.spec.ts` y `backend/src/contexts/organizations/modules/organizations/domain/value-objects/company-profile.vo.ts` para [`OrganizationEntity.id`](data-model.md), [`OrganizationEntity.name`](data-model.md), [`OrganizationEntity.nit`](data-model.md), [`OrganizationEntity.verificationDigit`](data-model.md), [`OrganizationEntity.address`](data-model.md), [`OrganizationEntity.city`](data-model.md), [`OrganizationEntity.phone`](data-model.md), [`OrganizationEntity.email`](data-model.md), [`OrganizationEntity.logo_key`](data-model.md), [`OrganizationEntity.version`](data-model.md), [`OrganizationEntity.last_change_id`](data-model.md), [`OrganizationEntity.created_at`](data-model.md) y [`OrganizationEntity.updated_at`](data-model.md). Derivar el dígito también al reconstruir y rechazar estados incoherentes con errores propios.
- [x] T015 Alinear `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/typeorm/models/organization.model.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/typeorm/mappers/organization.mapper.ts` con T011 y T014. Ejecutar `backend/src/contexts/organizations/tests/integration/persistence.integration-spec.ts` con fichas antiguas, completas y lectores mínimos simple y por lote.
- [x] T016 Mantener el guard reutilizable de contexto en `backend/src/contexts/organizations/infrastructure/http/organizations-identity.guard.ts` y la composición en `backend/src/contexts/organizations/organizations.module.ts`. Probar la independencia real de consultas en `backend/tests/architecture/company-profile.spec.ts`, comprobar el mapper de acceso y ejecutar T006 y T015 en serie. Registrar el resultado en `specs/002-editar-perfil-empresa/evidence/verification.md`.

**Control de salida.** Los datos previos se conservan, la concesión de edición por sí sola no autoriza y las dos migraciones se validan en una base aislada.

## Phase 3: User Story 1 — Encontrar y consultar la ficha de mi empresa (P1)

**Objetivo.** Consultar la ficha y la imagen privada por los [recorridos A y B](ui-ux.md). FR-001, FR-002, FR-003, FR-011, FR-012 · SC-001, SC-004, SC-005.

**Prueba independiente.** Con las empresas sintéticas A y B, abrir por menú y enlace, recargar, consultar una ficha con solo nombre y otra completa e intentar leer sin permiso y con empresa ajena.

### Pruebas

- [x] T017 [P] [US1] Sustituir la comprobación de ruta en `backend/tests/e2e/company-profile-read.e2e-spec.ts` por peticiones HTTP reales al GET de ficha. Probar envoltura, vacíos, caché, UUID inválido, cuenta sin acceso, empresa propia no disponible y denegación indistinguible para otras empresas.
- [x] T018 [P] [US1] Ejercitar el GET de imagen en `backend/tests/e2e/company-logo-read.e2e-spec.ts` con versión obligatoria, JPEG privado, ausencia, fallo de lectura, versión obsoleta, sesión inválida y acceso cruzado según el [contrato](contracts/company-profile.md).
- [x] T019 [P] [US1] Ampliar `frontend/e2e/company-profile-read.spec.ts` y crear `frontend/e2e/company-profile-states.spec.ts` para A y B, menú móvil, enlace previo al login, carga lenta, reintento, permisos y respuestas tardías al cambiar de cuenta. Mantener separadas las pruebas simuladas y reales.
- [x] T020 [P] [US1] Completar `backend/src/contexts/organizations/modules/organizations/application/use-cases/get-company-profile.use-case.spec.ts` y `backend/src/contexts/organizations/modules/organizations/application/use-cases/get-company-logo.use-case.spec.ts` con acceso directo ajeno, solo edición y conflicto de versión. Reemplazar la expectativa de devolver la imagen nueva ante una versión obsoleta por el 409 previsto.

### Implementación e integración

- [x] T021 [P] [US1] Implementar el lector privado en `backend/src/contexts/organizations/modules/organizations/application/ports/out/company-profile-reader.port.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/typeorm/company-profile-reader.adapter.ts` y la consulta autorizada en `backend/src/contexts/organizations/modules/organizations/application/use-cases/get-company-profile.use-case.ts` sin revelar claves (FR-002, FR-003).
- [x] T022 [P] [US1] Componer el proveedor dedicado en `backend/src/contexts/organizations/modules/organizations/infrastructure/company-logo-storage.provider.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/company-logo-storage.policy.ts` con el prefijo y procesamiento de [investigación](research.md) (FR-012).
- [x] T023 [P] [US1] Conservar el cliente protegido y blob de `frontend/src/modules/organizations/company-profile/api/company-profile.ts`. Ajustar `frontend/src/modules/organizations/company-profile/api/contracts.ts` para validar cadenas canónicas de versión y fecha conforme al [contrato HTTP](contracts/company-profile.md) y probar respuestas inválidas.
- [x] T024 [US1] Corregir `backend/src/contexts/organizations/modules/organizations/application/use-cases/get-company-logo.use-case.ts` para exigir la revisión solicitada. Ante objeto faltante, releer la referencia, diferenciar cambio concurrente, ausencia y fallo temporal sin entregar bytes de otra versión (FR-002, FR-012).
- [x] T025 [US1] Alinear ambos GET en `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile.controller.ts`, `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/dtos/company-profile.dto.ts`, `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile-errors.mapper.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile.messages.ts` con los códigos del contrato, 404 diferenciados, 409, versión positiva, caché privada y Swagger. Conservar la composición de `backend/src/contexts/organizations/organizations.module.ts`.
- [x] T026 [US1] Completar `frontend/src/modules/organizations/company-profile/hooks/use-company-profile.ts` con claves de ambas consultas por generación, cuenta y empresa, más versión de imagen. Cancelar respuestas antiguas, comprobar lectura, revalidar acceso ante 403 de cualquiera de las consultas y renovar la ficha antes de repetir la descarga tras 409 (FR-002, FR-012).
- [x] T027 [US1] Completar `frontend/src/modules/organizations/company-profile/components/company-profile-view.tsx` y `frontend/src/modules/organizations/company-profile/components/company-profile-view.stories.tsx` con los estados A y B, sin lectura, reintento, empresa ausente, datos largos, ficha completa, logo inaccesible y campos ausentes. Seguir [UI/UX](ui-ux.md) con accesibilidad y foco (FR-003, FR-011, FR-012).
- [x] T028 [US1] Corregir «Empresa» a «Configuraciones» en `frontend/src/pages/area-navigation.tsx` y `frontend/src/pages/settings/company-profile-page.tsx`. Conservar la ruta y returnTo en `frontend/src/app/router.tsx` y la API de `frontend/src/modules/organizations/company-profile/index.ts`. Verificar selección, cierre móvil, ocultación y salida a Inicio según A–B (FR-001, FR-002, FR-011).
- [x] T029 [US1] Tras T016, T022 y T025 comprobar que `backend/tests/setup/identity-browser-harness.ts` y `frontend/e2e/fixtures/real-identity.ts` inicializan y limpian por suite las empresas A/B y el logo en Garage. Ejecutar T017–T020 y `frontend/e2e/company-profile-real.spec.ts`. Registrar en `specs/002-editar-perfil-empresa/evidence/ui-ux.md` la matriz [A–B](ui-ux.md) con permisos, interacción y comparación visual (FR-001, FR-002, FR-003, FR-011, FR-012).

**Control de salida.** Solo se muestran datos autorizados de la revisión solicitada. La consulta y sus estados se pueden probar sin editar.

## Phase 4: User Story 2 — Corregir y guardar los datos compartidos (P1)

**Objetivo.** Editar los textos sin alterar la imagen ni la cuenta personal. [Recorridos C–E](ui-ux.md) · FR-002, FR-004 a FR-008, FR-011, FR-014 · SC-001 a SC-005.

**Prueba independiente.** Completar los opcionales, verificar que el NIT 800.197.268 da 4, cancelar, borrar un opcional y comprobar desde otra cuenta. Repetir con la descarga de imagen interrumpida.

### Pruebas

- [x] T030 [P] [US2] Crear `backend/tests/e2e/company-profile-update.e2e-spec.ts` para PATCH con `keep`, roles de solo lectura o solo edición, empresa ajena, 400 por estructura, 422 por esquema y valores, errores por campo y respuesta confirmada según [HTTP](contracts/company-profile.md).
- [x] T031 [P] [US2] Ampliar `backend/src/contexts/organizations/modules/organizations/domain/value-objects/company-profile.vo.spec.ts` con todos los límites, normalización, Unicode, ceros iniciales, dígito, separadores inválidos y borrado de opcionales de [quickstart.md](quickstart.md).
- [x] T032 [P] [US2] Crear `backend/src/contexts/organizations/tests/integration/company-profile-update.integration-spec.ts` con PostgreSQL real. Probar rollback, cambios parciales imposibles, propuesta equivalente, conservación del logo, revocación durante la espera del bloqueo y dos escrituras que compiten por una revisión.
- [x] T033 [P] [US2] Ampliar `frontend/e2e/company-profile-edit.spec.ts` para C–E con errores múltiples, teclado, Escape, Atrás, navegación, estado original, doble envío, reconsulta durante edición y pérdida de permisos.

### Implementación e integración

- [x] T034 [P] [US2] Completar la transición de `backend/src/contexts/organizations/modules/organizations/domain/entities/organization.entity.ts` y `backend/src/contexts/organizations/modules/organizations/domain/value-objects/company-profile.vo.ts` para [`OrganizationEntity.name`](data-model.md), [`OrganizationEntity.nit`](data-model.md), [`OrganizationEntity.verificationDigit`](data-model.md), [`OrganizationEntity.address`](data-model.md), [`OrganizationEntity.city`](data-model.md), [`OrganizationEntity.phone`](data-model.md), [`OrganizationEntity.email`](data-model.md), [`OrganizationEntity.version`](data-model.md), [`OrganizationEntity.last_change_id`](data-model.md) y [`OrganizationEntity.updated_at`](data-model.md). Validar antes de escribir, preservar el instante anterior ante regresión temporal y no avanzar la versión en cambios equivalentes (FR-005, FR-008).
- [x] T035 [P] [US2] Trasladar las reglas actuales del editor a `frontend/src/modules/organizations/company-profile/model/company-profile-form.ts` con Zod y cubrir los vectores de T031 en `frontend/src/modules/organizations/company-profile/model/company-profile-form.test.ts` para [`OrganizationEntity.name`](data-model.md), [`OrganizationEntity.nit`](data-model.md), [`OrganizationEntity.verificationDigit`](data-model.md), [`OrganizationEntity.address`](data-model.md), [`OrganizationEntity.city`](data-model.md), [`OrganizationEntity.phone`](data-model.md) y [`OrganizationEntity.email`](data-model.md). Conservar las pruebas útiles de `frontend/src/modules/organizations/company-profile/components/company-profile-view.test.tsx` (FR-005, FR-006).
- [x] T036 [US2] Completar el puerto y adaptador existentes `backend/src/contexts/organizations/modules/organizations/application/ports/out/company-profile-writer.port.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/typeorm/company-profile-writer.adapter.ts` con un alcance transaccional que permita reautorizar tras adquirir el bloqueo, antes de comparar versión y escribir. Preservar la operación sin cambios y `keep` (FR-002, FR-008, FR-010, FR-014).
- [x] T037 [US2] Aplicar T012 y T036 en `backend/src/contexts/organizations/modules/organizations/application/use-cases/update-company-profile.use-case.ts`. Exigir lectura y edición al entrar y bajo bloqueo. Solo señalar rechazo temporal si no comenzó la escritura o se confirmó la reversión. Probar revocación, conflicto y resultado incierto en `backend/src/contexts/organizations/modules/organizations/application/use-cases/update-company-profile.use-case.spec.ts`.
- [x] T038 [US2] Ajustar el PATCH de `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile.controller.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile-errors.mapper.ts`. Validar DTO en `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/dtos/update-company-profile.dto.ts`, exigir multipart con una parte profile, rechazar partes extra y aplicar la matriz 400/413/422/503 del [contrato](contracts/company-profile.md). Conservar las tres acciones de imagen ya conectadas.
- [x] T039 [US2] Conservar FormData en `frontend/src/modules/organizations/company-profile/api/company-profile.ts` y separar la mutación en `frontend/src/modules/organizations/company-profile/hooks/use-update-company-profile.ts`. Fijar la versión base al abrir, conservar changeId durante la comprobación, impedir envíos duplicados y no sustituir la base ante reconsultas. Actualizar las consultas correctas tras confirmar y revalidar acceso ante 403 (FR-008, FR-010).
- [x] T040 [US2] Extraer el editor existente a `frontend/src/modules/organizations/company-profile/components/company-profile-editor.tsx` con Sheet, FormSheetContent y React Hook Form. Asociar cada mensaje y ayuda, autocompletado y foco inicial y de error. Seguir [C](ui-ux.md) con pie accesible (FR-004, FR-005, FR-006, FR-011).
- [x] T041 [US2] Completar [D](ui-ux.md) en `frontend/src/modules/organizations/company-profile/components/discard-profile-dialog.tsx` y `frontend/src/modules/organizations/company-profile/hooks/use-profile-navigation-blocker.ts`. Cubrir Atrás y navegación interna además de los cierres del panel. Preservar borrador al continuar, devolver foco y seguir el destino una sola vez al descartar (FR-007, FR-011).
- [x] T042 [US2] Integrar [E](ui-ux.md) en `frontend/src/modules/organizations/company-profile/components/company-profile-view.tsx` y `frontend/src/modules/organizations/company-profile/components/company-profile-editor.tsx`. Impedir edición y cierre accidental durante el envío, tratar errores por campo, limpiar borrador al perder acceso y bloquear un reenvío incierto. Conservar el aviso de éxito y el foco (FR-002, FR-008, FR-014).
- [x] T043 [US2] Añadir historias de validación, descarte, envío, éxito y revocación en `frontend/src/modules/organizations/company-profile/components/company-profile-editor.stories.tsx`. Ampliar `frontend/e2e/company-profile-real.spec.ts` con consulta por otro usuario, borrado de opcionales y aislamiento de B y «Mi perfil».
- [x] T044 [US2] Ejecutar T030–T033 y T043 y completar `specs/002-editar-perfil-empresa/evidence/ui-ux.md` para [C–E](ui-ux.md). Reutilizar capturas válidas, documentar todos los tamaños y temas, foco, desplazamiento, teclado, mensajes y referencias Kivo (FR-004, FR-005, FR-006, FR-007, FR-008, FR-011).

**Control de salida.** Una edición de texto válida se comparte solo dentro de la empresa y nunca sustituye cambios de una revisión posterior.

## Phase 5: User Story 3 — Administrar el logo de la empresa (P1)

**Objetivo.** Añadir, sustituir y quitar la imagen con publicación conjunta. [Recorridos D–F](ui-ux.md) · FR-002, FR-007, FR-008, FR-011 a FR-014 · SC-003 a SC-005.

**Prueba independiente.** Partir de una ficha sin imagen, añadir un PNG transparente, cambiarlo por un JPEG vertical, deshacer, cancelar y quitar. Verificar desde otra cuenta qué se publicó y provocar un fallo al guardar imagen y textos.

### Pruebas

- [x] T045 [P] [US3] Crear `backend/tests/e2e/company-profile-logo.e2e-spec.ts` para PATCH con `replace` y `remove` y posterior GET. Contrastar límites inclusivos, 413 por bytes y 422 por dimensiones, contenido falso, duplicado y combinación incompatible según [quickstart.md](quickstart.md).
- [x] T046 [P] [US3] Implementar `backend/src/contexts/organizations/tests/integration/company-logo-storage.integration-spec.ts` sobre PostgreSQL y Garage reales. Cubrir fallo al preparar, revocación, rollback, confirmación perdida después del commit, reserva liberada y limpieza concurrente sin borrar objetos referenciados ni ajenos.
- [x] T047 [P] [US3] Crear `frontend/e2e/company-profile-logo.spec.ts` para previsualización horizontal, vertical y transparente, cancelación del selector, archivo inválido, retirada, deshacer y preservación de los textos y la última selección válida.

### Implementación e integración

- [x] T048 [P] [US3] Conservar la transición conjunta de [`OrganizationEntity.logo_key`](data-model.md), [`OrganizationEntity.version`](data-model.md) y [`OrganizationEntity.last_change_id`](data-model.md) en `backend/src/contexts/organizations/modules/organizations/domain/entities/organization.entity.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/typeorm/company-profile-writer.adapter.ts`. Añadir consulta transaccional de referencias tras esperar el bloqueo, para retirada segura y pruebas de cambios exclusivos del logo (FR-014).
- [x] T049 [P] [US3] Extraer la propuesta local a `frontend/src/modules/organizations/company-profile/model/company-logo.ts`. Proteger en `frontend/src/modules/organizations/company-profile/api/company-profile.ts` la combinación de acción y archivo incluso fuera de la vista y mantener `keep` sin archivo. Verificar que una selección inválida no borra la válida previa (FR-013, FR-014).
- [x] T050 [US3] Corregir la compensación en `backend/src/contexts/organizations/modules/organizations/application/use-cases/update-company-profile.use-case.ts` y `backend/src/contexts/organizations/modules/organizations/application/company-logo-compensation.ts`. Tras un commit incierto comprobar referencias en una transacción nueva con T048 antes de borrar. Si no se puede comprobar, conservar el objeto. Liberar la reserva siempre, retirar la clave anterior solo si es huérfana y mantener el éxito si falla su limpieza. Probar ambos desenlaces en `backend/src/contexts/organizations/modules/organizations/application/use-cases/update-company-profile.use-case.spec.ts`.
- [x] T051 [US3] Implementar `backend/src/contexts/organizations/modules/organizations/application/use-cases/cleanup-company-logos.use-case.ts` y registrarlo en `backend/src/contexts/organizations/organizations.module.ts` mediante mantenimiento diario con el puerto compartido. Aplicar prefijo propio, retención, referencias y reservas del [modelo](data-model.md). Verificar que las CLI no inicien trabajos.
- [x] T052 [US3] Completar en `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile.controller.ts` y `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile-errors.mapper.ts` la traducción de FileInvalid y FileTooLarge al campo logo. Distinguir tamaño binario, píxeles, archivo inválido y fallo transitorio de preparación según T038. No exponer nombres ni claves (FR-013, FR-014).
- [x] T053 [US3] Separar los controles existentes en `frontend/src/modules/organizations/company-profile/components/company-logo-editor.tsx` conforme a [F](ui-ux.md). Mostrar ambos límites antes de elegir, transparencia sobre blanco, imagen completa, alternativa accesible y propuesta pendiente. Verificar sustitución, deshacer, retirada y liberación de URL temporales (FR-011, FR-012, FR-013).
- [x] T054 [US3] Integrar el selector en `frontend/src/modules/organizations/company-profile/components/company-profile-editor.tsx` y `frontend/src/modules/organizations/company-profile/hooks/use-update-company-profile.ts`. Conservar cambios de texto y última imagen válida ante un rechazo tardío, descartar en conjunto y publicar solo al confirmar cambios de imagen sola o combinados (FR-007, FR-008, FR-014).
- [x] T055 [US3] Crear `frontend/src/modules/organizations/company-profile/components/company-logo-editor.stories.tsx` y extender `frontend/e2e/company-profile-real.spec.ts` con publicación visible desde otra cuenta, fallo de preparación y conservación del avatar personal.
- [x] T056 [US3] Ejecutar T045–T047, T055 y la regresión de T018. Completar `specs/002-editar-perfil-empresa/evidence/ui-ux.md` para [D–F](ui-ux.md), incluida comparación de vista previa y resultado guardado, proporción, contraste y errores en la matriz completa (FR-007, FR-008, FR-011, FR-012, FR-013, FR-014).

**Control de salida.** Un fallo de guardado no publica datos parciales y la compensación conserva cualquier objeto cuya referencia siga vigente o sea incierta.

## Phase 6: User Story 4 — Recuperarme de un fallo sin sobrescribir otro cambio (P2)

**Objetivo.** Resolver rechazo confirmado, respuesta perdida y conflicto. [Recorridos B y G](ui-ux.md) · FR-002, FR-009, FR-010, FR-011, FR-014 · SC-002, SC-004, SC-005.

**Prueba independiente.** Con dos sesiones sobre la misma revisión, guardar propuestas distintas. Interrumpir otra respuesta antes y después del commit. Verificar que la comprobación no reenvía la escritura y que se pueden elegir los cambios que se quieren conservar.

### Pruebas

- [x] T057 [P] [US4] Crear `backend/tests/e2e/company-profile-conflict.e2e-spec.ts` con PATCH concurrentes y GET posterior. Probar un éxito y un 409, correlación del último cambio, revocación, reversión confirmada y confirmación incierta. Exigir `organizations.profile.not_applied` únicamente ante rechazo temporal confirmado.
- [x] T058 [P] [US4] Cubrir en `frontend/src/modules/organizations/company-profile/model/profile-recovery.test.ts` los resultados del [contrato](contracts/company-profile.md), estado equivalente, identificador coincidente, cambios posteriores, comparación con imagen incierta y selección por campo.
- [x] T059 [P] [US4] Añadir `frontend/e2e/company-profile-recovery.spec.ts` para desconexión, 500, ambos 503, pérdida de permisos, dos editores y comprobación GET fallida sin reenvío. Ampliar la prueba previa que solo comprueba la aparición del botón.

### Implementación e integración

- [x] T060 [P] [US4] Modelar en `frontend/src/modules/organizations/company-profile/model/profile-recovery.ts` la base capturada al abrir, la propuesta y la ficha vigente por separado. Comparar [`OrganizationEntity.version`](data-model.md), [`OrganizationEntity.last_change_id`](data-model.md), textos normalizados y acción de logo. No deducir igualdad entre archivo original y JPEG procesado por sus bytes (FR-009, FR-010).
- [x] T061 [P] [US4] Extender `backend/tests/setup/identity-browser-harness.ts` y `frontend/e2e/fixtures/real-identity.ts` con coordinación de dos sesiones simultáneas sobre la misma empresa. Controlar el orden de confirmación sin introducir rutas de prueba en producción.
- [x] T062 [US4] Conectar T060 a `frontend/src/modules/organizations/company-profile/hooks/use-update-company-profile.ts` y `frontend/src/modules/organizations/company-profile/hooks/use-company-profile.ts`. Reservar «Reintentar» al rechazo temporal confirmado. Mantener la propuesta y el bloqueo hasta verificar el GET. Si falla, repetir solo la consulta. Limpiar al perder sesión o permisos (FR-002, FR-009).
- [x] T063 [US4] Crear `frontend/src/modules/organizations/company-profile/components/company-profile-conflict.tsx` según [G](ui-ux.md). Comparar valor actual y propuesta campo por campo, incluidas ambas imágenes, con opción de descartar la propuesta, foco visible y orden móvil (FR-010, FR-011, FR-014).
- [x] T064 [US4] Integrar la selección en `frontend/src/modules/organizations/company-profile/components/company-profile-editor.tsx`. Adoptar la ficha vigente, reaplicar solo las correcciones elegidas y exigir una nueva confirmación con su versión e identificador nuevo. Conservar la propuesta si hay otro conflicto (FR-009, FR-010).
- [x] T065 [US4] Añadir `frontend/src/modules/organizations/company-profile/components/company-profile-conflict.stories.tsx` y completar `frontend/e2e/company-profile-real.spec.ts` con dos editores. Comprobar que solo avanza la versión por cambios efectivos y que no hay sobrescritura.
- [x] T066 [US4] Ejecutar T057–T059 y T065. Registrar en `specs/002-editar-perfil-empresa/evidence/ui-ux.md` [B y G](ui-ux.md), con versiones distintas, textos largos, imágenes, pérdida de permisos y recuperación por teclado en los tres tamaños y dos temas (FR-002, FR-009, FR-010, FR-011, FR-014).

**Control de salida.** La comprobación de un guardado mantiene la propuesta, evita un segundo envío accidental y permite revisión explícita de las diferencias.

## Phase 7: Polish & Cross-Cutting Concerns

**Objetivo.** Verificar la entrega integrada frente a los cinco criterios de éxito.

- [x] T067 [P] Actualizar `backend/docs/http.md`, `backend/src/contexts/organizations/docs/README.md`, `backend/src/contexts/identity/docs/permissions.md` y `backend/docs/architecture.md`. Corregir la descripción de ausencia de endpoints, documentar permisos, operaciones, despliegue compatible, reversión, compensación y mantenimiento.
- [x] T068 [P] Documentar composición y catálogo en `frontend/docs/architecture.md` y `frontend/src/modules/organizations/company-profile/README.md` con consumidores, fuentes, acceso, fecha, versión disponible, adaptaciones y stories según [política visual](../../frontend/docs/design-system/shadcnuikit.md).
- [x] T069 [P] Exportar `backend/artifacts/openapi.json` desde entorno local preparado según [quickstart.md](quickstart.md). Validar en `backend/tests/architecture/company-profile-openapi.spec.ts` exactamente las tres operaciones nuevas, respuestas, archivo y errores, conservando contratos anteriores.
- [x] T070 Ejecutar `npm run verify:all` y documentar en `specs/002-editar-perfil-empresa/evidence/verification.md` migraciones nuevas y previas, recuperación, acceso directo, aislamiento, concurrencia y limpieza en PostgreSQL y Garage reales. Acreditar SC-003 y SC-004 con resultados observados.
- [x] T071 Ejecutar `pnpm check`, builds de aplicación y Storybook, Playwright simulado y real de [quickstart.md](quickstart.md). Ejecutar los archivos que usan el servidor 4176 de forma secuencial. Verificar que no se omitan suites reales y registrar regresiones de login, Terceros y «Mi perfil» en `specs/002-editar-perfil-empresa/evidence/verification.md`.
- [x] T072 Consolidar `specs/002-editar-perfil-empresa/evidence/ui-ux.md` según [UI/UX](ui-ux.md) y la [guía de verificación](../../frontend/docs/engineering/verification.md). Comparar A–G en 1440 × 900, 768 × 1024 y 390 × 844 en ambos temas, con estado, pasos, FR, foco, teclado, textos largos, capturas, diferencias justificadas y consumidores afectados. Mantener SC-005 abierto donde falte evidencia.
- [ ] T073 Evaluar SC-001 y SC-002 con diez participantes, cinco en móvil y cinco en escritorio. Registrar resultados anónimos de tiempo sin ayuda, alcance del cambio y comprensión del estado en `specs/002-editar-perfil-empresa/evidence/usability.md`. Comprobar los dos umbrales de 9/10 y el límite de 90 segundos. Dejar abierto si falta la evaluación.
- [x] T074 Conciliar en `specs/002-editar-perfil-empresa/evidence/verification.md` las cuatro historias, catorce FR y cinco SC con enlaces a resultados y pendientes reales. Revisar el estado de `specs/002-editar-perfil-empresa/tasks.md` sin renumerar ni borrar tareas completadas.

## Revisión de tarjeta solicitada el 2026-12-28

- [x] T075 Sustituir la edición en panel lateral por la tarjeta de edición directa de Kivo Settings, con filas, logo compacto, separadores y acciones al pie. Conservar guardado, recuperación, permisos y confirmación de descarte; actualizar la story y la procedencia.
- [x] T076 Mostrar «Celular o teléfono» como opcional, preservando el contrato nullable y la validación de formatos cuando existe un valor.
- [x] T077 Colocar Configuraciones después de las secciones de negocio, manteniendo permisos y navegación móvil.
- [x] T078 Añadir regresión de edición directa, contacto vacío, teléfono válido/inválido, descarte, navegación, permisos y orden de menú; adaptar selectores y recorridos de las suites reales al formulario integrado.
- [x] T079 Registrar la comparación visual de la tarjeta en escritorio, tablet y móvil, en claro/oscuro, con teclado, foco, contenido largo y acciones al pie; ejecutar checks y builds y registrar las verificaciones reales pendientes en `evidence/settings-card/verification.md`.

- [X] T080 Retirar el título y subtítulo internos de la tarjeta, según el ajuste posterior del usuario, y actualizar el contrato visual, el localizador de evidencia y las capturas antes/después.

## Dependencies & Execution Order

### Dependencias y reanudación

El orden funcional es preparación → fundamentos → consulta → edición → logo → recuperación → cierre. La numeración es estable. En esta reanudación se trabaja sobre el editor y el servicio existentes. Ejecutar cada bloque con sus pruebas y dejar visibles las verificaciones pendientes.

| Orden | Trabajo                                                     | Criterio para continuar                                                                                                                                                                                            |
| ----- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1     | T002–T004 y fundamentos abiertos T006, T011–T012, T014–T016 | Datos previos compatibles, permisos efectivos y pruebas reales del esquema.                                                                                                                                        |
| 2     | Completar T017–T020 y T023–T029                             | Lectura de ficha y logo por revisión, navegación A–B y controles de acceso.                                                                                                                                        |
| 3     | T030–T044                                                   | Usar la lectura autorizada de US1 y comprobar la autorización bajo bloqueo con T032, T036 y T037. Habilitar la edición completa solo después de verificar también la compensación de US3 y la recuperación de US4. |
| 4     | T045–T056                                                   | El logo usa el mismo PATCH y panel de US2. T046, T048 y T050 preceden al barrido de T051.                                                                                                                          |
| 5     | T057–T066                                                   | Resolver el resultado incierto de US2 y comparar las imágenes de US3 antes de dar por cerrado el editor.                                                                                                           |
| 6     | T067–T074                                                   | Solo cerrar con pruebas, revisión visual y evaluación de uso acreditadas.                                                                                                                                          |

Al ampliar la vista actual, conservar las operaciones ya integradas. Aislar el código nuevo de cada fase sin retirar controles de fases posteriores. En cada historia preparar primero las pruebas y completar dominio, adaptadores, interacción y evidencia en ese orden. La verificación parcial de un recorrido se completa al integrar sus dependencias posteriores.

### Ejemplos de paralelismo por historia

| Bloque      | Grupos independientes de edición  | Dependencias                                                                         |
| ----------- | --------------------------------- | ------------------------------------------------------------------------------------ |
| Preparación | T001, T002 y T003                 | T004 consolida el punto de partida.                                                  |
| Fundamentos | T005–T007 y después T010–T013     | Segundo grupo tras T008 y T009. T013 solo define funciones, T029 las ejecuta.        |
| US1         | T017–T020 y después T021–T023     | Tras T016. Integrar T024 y T025 cuando estén los puertos.                            |
| US2         | T030–T033 y después T034 con T035 | Tras US1. Confrontar los mismos vectores antes de integrar el editor.                |
| US3         | T045–T047 y después T048 con T049 | Tras US2. Coordinar T050 y T052 con el mismo PATCH.                                  |
| US4         | T057–T059 y después T060 con T061 | Tras US3. Los casos de fallo de texto se pueden preparar con respuestas controladas. |
| Cierre      | T067–T069                         | Tras T066. Ordenar T070 y T071 en serie, sin reutilizar servicios simultáneamente.   |

## Implementation Strategy

El primer incremento consultable es US1. El mínimo editable incorpora US2. Las tres historias P1 incluyen la gestión de imagen de US3. Para el cierre integrar US4, comparar los resultados contra los [criterios de aceptación](spec.md) y completar la fase 7. Las marcas de código ya entregado no sustituyen las pruebas reales. No desplegar ni operar sobre datos de producción durante la validación.
