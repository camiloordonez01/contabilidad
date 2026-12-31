# Evidencia · Bloque 02 · Catálogo backend

Fecha: 2026-12-29

## Tareas verificadas

- T017: `product.entity.spec.ts` cubre normalización de identidad, retiro de referencia, versión/estado, ausencia y precios inválidos. Ejecución dirigida: 4 pruebas verdes.
- T020: `frontend/e2e/products-real.spec.ts` queda preparado para V1 con apertura del directorio, cancelación y recuperación de foco; requiere `PRODUCTS_E2E_BASE_URL` para ejecutarse.
- T021–T025: unidades sembradas, entidad/modelo/mapper, migraciones y adaptadores creados. `npm run typecheck`, `npm run lint`, `npm run build` y arquitectura pasan.

## Comandos y resultados

```text
backend: npm run typecheck                         PASS
backend: npm run lint                              PASS
backend: npm run format:check                     PASS
backend: npm test -- --runInBand                   PASS (57 suites, 475 tests)
backend: npm run test:architecture                 PASS (8 suites, 68 tests)
backend: npm run build                             PASS
backend: test:integration products.integration     PASS (2 PostgreSQL tests)
backend: test:e2e products.e2e                     PASS (1 real HTTP test)
frontend: pnpm typecheck                           NO EJECUTADO: Node.js 24 no está instalado
```

## Pendientes de cierre

- T018 se ejecutó contra PostgreSQL `_test`: reconstrucción decimal, aislamiento por empresa y carrera de referencia duplicada.
- T019 se ejecutó con el backend real: unidades, alta multipart, detalle, `impactToken`, deshabilitación con `expectedImpactToken`, conflicto 409 y respuestas 401/403/404.
- T026–T027 quedaron cerradas con vista previa de impacto, bloqueo transaccional, DTO validado, Swagger, multipart y rechazo de secciones no soportadas.

## Ejecución real

```text
TEST_DATABASE_URL -> contabilidad-postgres-test-1 / 127.0.0.1:55433 / contabilidad_test
inventory-migrations.integration-spec.ts: 4 tests PASS
products.integration-spec.ts: 2 tests PASS
products.e2e-spec.ts: 1 test PASS contra http://127.0.0.1:4176
```
- La evidencia visual H1 y V1 se completa en T034, bloque 03, cuando exista la interfaz de Productos.
