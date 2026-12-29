---
description: "Task list for the single-document third-party change"
---

# Tasks: Gestión de terceros con documento único

**Input**: Design documents from `specs/001-gestionar-terceros/`
**Invariant**: exactly one current identity per third party, shared by all classifications.

**Source roots**: `backend/src/contexts/third-parties/modules/third-parties/` and `frontend/src/modules/third-parties/`. Migration files remain in `backend/src/contexts/third-parties/infrastructure/persistence/migrations/`.

## Phase 1: Setup

- [x] T001 Replace array-based identity transport types with singular identification shapes in backend HTTP messages and frontend API.
- [x] T002 Change the frontend form schema from `identifications[]` to one `identification` object.
- [x] T003 Create forward migration `1800000000004-SingleCurrentIdentification.ts` without editing historical migrations.
- [x] T004 Add localized errors for multiple documents, unresolved legacy identity and legacy payloads.

## Phase 2: Foundational

- [x] T005 Implement migration preflight, canonical resolution, history record and one-current index.
- [x] T006 Enforce singular identity in the value object and aggregate creation invariants.
- [x] T007 Update command, query and unit-of-work mappings to singular current identity and retired history.
- [x] T008 Make classification-document resolution share the one current identity; historical migration remains unchanged.
- [x] T009 Map singular conflicts and legacy ambiguity through the HTTP controller.
- [x] T010 Add migration and foundational invariant tests.

## Phase 3: User Story 1 — Registrar un tercero

- [x] T011 Add backend contract tests for singular identification and duplicate-company conflict.
- [x] T012 Add frontend schema/API tests for one document and no per-classification selectors.
- [x] T013 Enforce one identification and unique classifications in create use case.
- [x] T014 Update create DTO and OpenAPI metadata to singular identification.
- [x] T015 Render one Documento de identidad block with shared classification controls.
- [x] T016 Connect singular create payload and conflict messaging.
- [x] T017 Run the full US1 contract, unit and browser journey.

## Phase 4: User Story 2 — Consultar, corregir y deshabilitar

- [x] T020 Query and detail projection expose one current identity per row.
- [x] T018 Add backend search, replacement, disabled-status and optimistic-version integration tests.
- [x] T019 Add frontend replacement-history assertions.
- [x] T021 Implement atomic replacement and append-only history end to end.
- [x] T022 Align status transitions and authorization tests.
- [x] T023 Complete singular detail, replacement and ambiguity UI states.
- [x] T024 Preserve URL context, drafts and focus in edit/status flows.
- [x] T025 Run the independent US2 journey.

## Phase 5: User Story 3 — Organizar contactos

- [x] T026 Add taxonomy regression tests proving assignments do not mutate identity.
- [x] T027 Add responsive taxonomy assignment coverage.
- [x] T028 Guard assignment use cases against identity writes.
- [x] T029 Show classifications separately from the identity block.
- [x] T030 Run the taxonomy journey.

## Phase 6: User Story 4 — Importar desde Excel

- [x] T031 Add parser tests for Contactos-only, one identity and legacy-sheet rejection.
- [x] T032 Add import worker/review/resume integration tests.
- [x] T033 Add frontend import review/progress tests.
- [x] T034 Parser accepts only Contactos and rejects additional/unknown sheets.
- [x] T035 Template and export use Contactos only; error reports use Contactos plus Errores (FR-022), always with one identity set and no additional-document sheet.
- [x] T036 Update worker confirmation, idempotency and reauthorization flow.
- [x] T037 Update import UI copy, columns and progress for one document.
- [x] T038 Execute six-row, 5,000-row, overflow, retry, resume and legacy-sheet scenarios.

## Phase 7: User Story 5 — Exportar contactos

- [x] T039 Add backend export assertions for one row and one identity.
- [x] T040 Add frontend export filter and permission coverage.
- [x] T041 Project one identity and classifications in export.
- [x] T042 Emit one Contactos sheet with singular identity headers.
- [x] T043 Align export filters, progress and empty state UI.
- [x] T044 Run filtered export comparison.

## Phase 8: Polish & validation

- [x] T045 Update UI/UX traceability for singular identity and Contactos-only import.
- [x] T046 Update quickstart and HTTP contract references.
- [x] T047 Run backend/frontend typecheck and record the available validation.
- [x] T048 Run rendered desktop/tablet/mobile light/dark evidence checks.
- [x] T049 Scan architecture and dependency boundaries.
- [x] T050 Run complete backend/frontend test and build matrix.
- [x] T051 Record final validation report and remaining environment blockers.

### Dependency notes

- Setup precedes foundational work; foundational work precedes all stories.
- US1 is the MVP. US2–US5 depend on the singular transport/domain contract.
- Tests that require PostgreSQL, browser rendering or full worker infrastructure remain pending when those services are unavailable.

## Cierre de implementación — 2026-12-26

51/51 tareas completas. Validación y límites en [informe vigente](validation-single-identity.md); capturas y comparación en [evidencia de documento único](evidence/single-identity/README.md). La matriz completa backend pasó sin carga de navegador concurrente; el intento con contención se conserva por trazabilidad. Los estudios con participantes de SC-001/SC-002 no se ejecutaron.

## Ampliación de permisos explícitos — 2026-12-27

Trazabilidad: [matriz y decisiones](permissions.md), FR-001/FR-021 y [validación](validation-permissions.md).

- [x] T052 Ampliar catálogo y política de identidad; crear migración reversible con concesiones explícitas para ambos roles y paridad ORM/SQL.
- [x] T053 Autorizar todas las operaciones de terceros con lectura, permiso específico, sesión y empresa; eliminar listas de roles permitidos.
- [x] T054 Separar preparación interna del alta manual; importar y revalidar por fila sin exigir crear/editar manualmente.
- [x] T055 Aplicar capacidades a navegación, URLs, consultas, detalle, asignaciones, taxonomía e importación/exportación, conservando lectura tras rechazos de acciones.
- [x] T056 Verificar instalación, evolución, reversión, acceso permitido/denegado, revocación y alcance con PostgreSQL y HTTP reales.
- [x] T057 Verificar recorridos de permisos en navegador, foco y capturas en 1440/768/390 px, claro/oscuro; registrar evidencia y límites.
