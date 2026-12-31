# Fundamentos compartidos · bloque 01

Fecha de cierre: 2026-12-29. El bloque 01 queda cerrado; no se inició T017 ni otro bloque posterior.

## Implementación cerrada

- T005: `backend/tests/architecture/inventory.spec.ts` cubre la raíz de contexto, límites por módulo, composición, contratos públicos y rechazo de ORM, Node y repositorios privados en dominio/aplicación. Resultado: **9 pruebas pasadas**.
- T006: `backend/tests/integration/inventory-access.integration-spec.ts` usa PostgreSQL aislado y fixtures de dos empresas. Cubre lectura permitida, matriz parcial, sede no particionante, empresa ajena, sesión revocada, revocación entre apertura y confirmación, llamada directa y ausencia de capacidades por nombre de rol. Resultado: **11 pruebas pasadas**.
- T007: `backend/tests/integration/inventory-write.integration-spec.ts` cubre huella de propuesta, operación repetida, carrera de la misma clave, conflicto de contenido, rollback sin recibo, commit perdido, autorización antes del recibo y aislamiento por empresa/actor. Resultado: **7 pruebas pasadas**.
- T008: se añadieron 14 concesiones a `PERMISSIONS`, migración reversible `1810000000000-AddInventoryPermissions` y restricciones conservando los 15 códigos anteriores. La migración mantiene `access_scope` cuando existe y siembra solo `admin` y `super-admin`.
- T009/T016: `INVENTORY_DATABASE`, `InventoryPersistenceModule`, `InventoryModule`, `ProductsModule`, `AppModule`, `scripts/migrations.ts` y el harness de navegador registran Inventory. El build compilado ejecutó las migraciones nuevas.
- T010: `InventoryIdentityGuard` extrae Bearer y delega la sesión a Identity. `InventoryAccessAdapter` comprueba empresa, concesiones efectivas y dependencias de lectura en cada invocación.
- T011: `WriteReceiptModel` y `CreateInventoryReceipts1810100000000` representan las ocho columnas de `write_receipt`, clave primaria compuesta, checks de operación, huella y versión, sin FK cross-context.
- T012: igualdad NFC separada de búsqueda con pliegue de vocales y escape de comodines; precios COP conservados como texto exacto, con cero, ausencia, máximo, negativos y precisión excesiva. Las pruebas unitarias están incluidas en `inventory-unit.txt`.
- T013: sesión y permisos efectivos del frontend aceptan los nuevos códigos; capacidades de catálogo, taxonomía, listas, asignación y resolución requieren lectura explícita y no el nombre del rol. Resultado: **5 pruebas Vitest pasadas**.
- T014: `InventoryTransactionAdapter` usa `TransactionRunner`/READ COMMITTED, orden de bloqueos, huella SHA-256 canónica, recibos antes de versiones/impacto, comprobación de autorización antes de leer y antes de confirmar, recuperación idempotente y `impactToken` común.
- T015: mapper público de conflictos con estados 400/403/404/409/422/503, detalles de campo y `no-store`; el filtro no registra errores esperados ni expone parámetros.

## Pruebas y evidencia

| Control | Resultado |
| --- | --- |
| Backend unitario completo | 56 suites, 471 pruebas pasadas |
| Backend arquitectura completo | 8 suites, 68 pruebas pasadas |
| Backend integración T006/T007/T011/T014 | 3 suites, 22 pruebas pasadas |
| Backend build y herramientas | `npm run build` salida 0 |
| Backend formato y lint | `npm run format:check`, `npm run lint` salida 0 |
| Frontend permisos | 2 archivos, 5 pruebas pasadas |
| Frontend `pnpm check` | 24 archivos, 126 pruebas pasadas; formato, lint, tipos y docs OK |
| Frontend build | Vite salida 0 |
| Migración compilada local | `inventory` e `identity` ejecutadas; `migration:show` sin pendientes |
| Arranque | backend `/api/docs` 200; frontend `/` 200; log Nest con `InventoryModule` inicializado y 0 errores de compilación |

Logs completos: `evidence/t005-green.txt`, `t006-green.txt`, `t007-green.txt`, `inventory-migrations.txt`, `backend-verify.txt`, `frontend-check.txt`, `backend-typecheck.txt` y `frontend-build.txt`.

## Pendientes fuera de este bloque

No se implementaron historias de catálogo, endpoints de Productos, unidades, listas, fotos, asignaciones ni pantalla de Productos. La evidencia visual de T003 es referencia previa; la verificación visual de la nueva interfaz corresponde a los bloques de catálogo y cierre.
