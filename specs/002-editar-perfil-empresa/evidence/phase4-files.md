# Archivos modificados en Phase 4

Inventario del rango T030–T044. No incluye modificaciones previas de US1, Terceros u otros proyectos que ya estaban en el workspace. El cliente `api/company-profile.ts` y las pruebas útiles de `company-profile-view.test.tsx` se conservaron sin cambios.

## Backend

Prefijo del módulo: `backend/src/contexts/organizations/modules/organizations/`.

| Archivo bajo el prefijo | Cambio |
|---|---|
| `domain/entities/organization.entity.ts` | Propuesta equivalente y reloj monotónico. |
| `domain/entities/organization.entity.spec.ts` | Invariantes de la transición. |
| `domain/value-objects/company-profile.vo.ts` | Límites de contacto según contrato. |
| `domain/value-objects/company-profile.vo.spec.ts` | Vectores, Unicode, separadores y opcionales. |
| `application/errors/company-profile-invalid.error.ts` | Errores de varios campos. |
| `application/ports/out/company-profile-writer.port.ts` | Reautorización obligatoria bajo bloqueo e intención `keep`. |
| `application/use-cases/update-company-profile.use-case.ts` | Validación completa, autorización y coordinación. |
| `application/use-cases/update-company-profile.use-case.spec.ts` | Revocación, errores, conflicto, incertidumbre y `keep`. |
| `infrastructure/adapters/out/typeorm/company-profile-writer.adapter.ts` | Transacción explícita, bloqueo, versión y clasificación conservadora del resultado. |
| `infrastructure/adapters/out/typeorm/company-profile-writer.adapter.spec.ts` | Fallo previo, rollback y COMMIT incierto. |
| `infrastructure/adapters/in/http/company-profile.controller.ts` | Multipart estricto y validación de partes/JSON. |
| `infrastructure/adapters/in/http/company-profile-errors.mapper.ts` | 413 y detalles de validación 422. |
| `infrastructure/adapters/in/http/company-profile.messages.ts` | Mensaje del límite en bytes. |
| `infrastructure/adapters/in/http/dtos/update-company-profile.dto.ts` | DTO sin coerción de tipos y esquema completo. |

Otros archivos backend:

- `backend/src/contexts/organizations/tests/integration/company-profile-update.integration-spec.ts`.
- `backend/tests/e2e/company-profile-update.e2e-spec.ts`.
- `backend/tests/e2e/company-profile-real-fixture.ts`.
- `backend/tests/setup/identity-browser-harness.ts`: exportación OpenAPI desde la aplicación aislada ya inicializada.
- `backend/src/contexts/organizations/docs/README.md`.
- `backend/artifacts/openapi.json`.

## Frontend

Prefijo del módulo: `frontend/src/modules/organizations/company-profile/`.

| Archivo bajo el prefijo | Cambio |
|---|---|
| `model/company-profile-form.ts` | Zod, normalización, equivalencia y dígito. |
| `model/company-profile-form.test.ts` | Vectores compartidos con dominio. |
| `hooks/use-update-company-profile.ts` | Base e identificador capturados, envío único y actualización de caché por sesión. |
| `hooks/use-profile-navigation-blocker.ts` | Atrás, navegación, confirmación y foco de destino. |
| `hooks/use-company-profile.ts` | Cancelación y retirada de caché al perder lectura durante edición. |
| `components/company-profile-editor.tsx` | Sheet con React Hook Form, validación y estados de guardado. |
| `components/discard-profile-dialog.tsx` | Decisión de descarte y retorno de foco. |
| `components/company-profile-view.tsx` | Integración del editor, permisos, aviso de éxito y ajuste de texto largo. |
| `components/company-profile-editor.stories.tsx` | Estados reproducibles de T043. |

Otros archivos frontend:

- `frontend/e2e/company-profile-edit.spec.ts`.
- `frontend/e2e/company-profile-real.spec.ts`.
- `frontend/playwright.real.config.ts`: selección del archivo de edición en el entorno real.
- `frontend/docs/design-system/catalog.md`.

## Spec Kit y evidencia

- `specs/002-editar-perfil-empresa/tasks.md`: solo marcas de T030–T044.
- `evidence/verification.md`, `evidence/ui-ux.md` y este inventario.
- `evidence/phase4-captures.jsonl`: metadatos de 19 capturas.
- `evidence/phase4-c-validation.png` y `phase4-{c,d,e}-{desktop,tablet,mobile}-{light,dark}.png`: 19 PNG originales.
- `evidence/build_phase4_review.py`, `phase4-review-light.png`, `phase4-review-dark.png` y `phase4-review-final.png`: hojas derivadas para cotejo con referencias.
