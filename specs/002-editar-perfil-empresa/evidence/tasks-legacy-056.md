# Tasks: Editar el perfil de la empresa

## Phase 1: Setup

- [X] T001 [P] Documentar ADR de la superficie HTTP de Organizations y composición con IdentityAccessModule.
- [X] T002 [P] Registrar el acuerdo del cálculo colombiano en la documentación de Organizations, Third Parties y shared-kernel.
- [X] T003 [P] Preparar `evidence/ui-ux.md` con la matriz A–G, FR y SC.
- [X] T004 Preparar servicios aislados y registrar versiones y checks iniciales en `evidence/verification.md`.

## Phase 2: Foundational

- [X] T005 [P] Cubrir sesiones y permisos existentes en los contratos y controlador de sesión frontend.
- [X] T006 [P] Preparar pruebas de migraciones PostgreSQL para perfil de empresa.
- [X] T007 [P] Extraer y caracterizar el cálculo del dígito de NIT en shared-kernel.
- [X] T008 Ampliar contratos frontend con `organizations.profile.read` y `organizations.profile.update`.
- [X] T009 Incorporar las concesiones al catálogo de permisos y política de acceso.
- [X] T010 [P] Crear y registrar la migración de permisos de perfil de empresa.
- [X] T011 [P] Crear y registrar la migración de la ficha de empresa.
- [X] T012 Definir la política de acceso efectiva y su adaptador para la ficha.
- [X] T013 [P] Definir harness de identidad y fixtures reales para empresas sintéticas.
- [X] T014 Cubrir restauración del agregado y value objects del perfil.
- [X] T015 Alinear modelo ORM, mapper y persistencia de empresas previas y completas.
- [X] T016 Integrar ACCESS_VERIFIER, proveedores y errores de acceso; verificar arquitectura.

## Phase 3: User Story 1 — Encontrar y consultar la ficha de mi empresa (P1)

- [X] T017 [P] [US1] Preparar el contrato GET de ficha en `backend/tests/e2e/company-profile-read.e2e-spec.ts`.
- [X] T018 [P] [US1] Preparar el contrato GET de logo en `backend/tests/e2e/company-logo-read.e2e-spec.ts`.
- [X] T019 [P] [US1] Preparar `frontend/e2e/company-profile-read.spec.ts` para estados A/B, recarga, enlace directo y permisos visibles.
- [X] T020 [P] [US1] Probar autorización directa de los casos de uso de ficha y logo.
- [X] T021 [P] [US1] Definir lector privado, adaptador TypeORM y caso de uso GET de ficha.
- [X] T022 [P] [US1] Componer el proveedor compartido de almacenamiento de logos.
- [X] T023 [P] [US1] Crear contratos y cliente frontend protegido para ficha y logo.
- [X] T024 [US1] Implementar el caso de uso de logo con comprobación de acceso y versión.
- [X] T025 [US1] Exponer ambos GET con DTO, Swagger, respuestas privadas y composición del módulo.
- [X] T026 [US1] Implementar hook de ficha con claves por identidad, versión, cancelación y revalidación.
- [X] T027 [US1] Componer la ficha, estados de carga, vacío, error e imagen accesible.
- [X] T028 [US1] Publicar la vista, ruta autenticada y navegación de Configuraciones.
- [X] T029 [US1] Inicializar fixtures reales A/B, roles y permisos mutables, logo en Garage, suites reales y evidencia visual.

## Phase 3: Foundational — Base de edición del perfil (alcance de esta ejecución)

- [X] T030 [P] Ampliar el value object del perfil con normalización y validación de NIT, contacto y longitudes.
- [X] T031 [P] Añadir a `OrganizationEntity` la transición inmutable de perfil con versión, instante e identificador de cambio.
- [X] T032 Definir el puerto de escritura de ficha para comandos completos y resultados públicos.
- [X] T033 Implementar el adaptador TypeORM de escritura con bloqueo pesimista de la empresa.
- [X] T034 Aplicar control de `expectedVersion`, actualización atómica y conservación de versión cuando no hay cambios efectivos.
- [X] T035 Implementar `UpdateCompanyProfileUseCase` con revalidación de acceso antes de persistir.
- [X] T036 Integrar preparación, reemplazo, eliminación y compensación del logo mediante `FileStoragePort`.
- [X] T037 Exponer `PATCH /companies/{companyId}/profile` con propuesta JSON y archivo opcional.
- [X] T038 Mapear conflictos de versión, validación y rechazo temporal al catálogo HTTP del contexto.
- [X] T039 Registrar writer, caso de uso y dependencias en `OrganizationsModule`.
- [X] T040 Ampliar los contratos frontend con el esquema de actualización y las acciones de logo.
- [X] T041 Implementar el cliente frontend protegido para enviar el guardado como `multipart/form-data`.
- [X] T042 Cubrir compensación del logo, revalidación y respuesta pública con pruebas unitarias.
- [X] T043 Ejecutar typecheck, lint y suite unitaria del backend para la base de edición.
- [X] T044 Ejecutar typecheck, lint y suite Vitest del frontend para el contrato y cliente de actualización.

## Phase 4: User Story 2 — Corregir y guardar los datos compartidos (P1)

- [X] T045 [P] Crear el estado de borrador del editor y conectar la mutación protegida del perfil.
- [X] T046 Implementar el panel lateral `Sheet` con foco inicial, pie accesible y navegación móvil.
- [X] T047 [P] Añadir validación normalizada de nombre, NIT, dirección, ciudad, teléfono y correo.
- [X] T048 [P] Calcular y mostrar el dígito de verificación del NIT como valor de solo lectura.
- [X] T049 Implementar selección, validación, vista previa, reemplazo, eliminación y deshacer del logo.
- [X] T050 Implementar confirmación de descarte para Cancelar, Escape, cierre exterior y botón de cierre.
- [X] T051 Implementar guardado idempotente con control de cambios efectivos, bloqueo de doble envío y anuncio de éxito.
- [X] T052 Implementar recuperación de rechazo temporal, conflicto de versión y resultado incierto mediante reintento o comprobación.
- [X] T053 Aplicar la pérdida de permisos de edición y limpiar la propuesta al cambiar la sesión.
- [X] T054 Añadir pruebas unitarias para reglas de NIT y validación de campos del editor.
- [X] T055 Registrar evidencia visual e interacción de los recorridos C–G en claro/oscuro y 1440/768/390 px.
- [X] T056 Ejecutar typecheck, lint dirigido y suite Vitest del alcance de edición.
