# Bloque 07 · avance parcial

Este registro histórico queda sustituido por el [cierre completo del bloque 07](bloque-07-precios-api.md), de 2026-12-30. Los pendientes descritos abajo corresponden a los intentos anteriores.

Fecha: 2026-12-29

## Estado reconstruido

- El repositorio principal estaba en `feature/branches`; `backend`, `frontend` e `infrastructure` ya tenían cambios locales. Se conservaron.
- En `tasks.md`, T061–T065 seguían pendientes. No se marcó ninguna tarea como completa.
- No existe `.specify/extensions.yml` y no se encontró una carpeta `checklists/` en esta feature.

## Trabajo retomado

- Se añadió `backend/src/contexts/inventory/modules/products/domain/resolve-price.ts` con selección de tarifa, fallback de base, reglas de elegibilidad/estado y fecha de negocio Bogotá.
- Se añadieron rutas de lectura/cambio de estado/tarifas de lista y lectura/asignación de listas de cliente, con SQL transaccional y comprobación de versiones. El adaptador comparte compatibilidad con la aceptación, pero el resto de T061–T065 aún requiere completar resolución HTTP, consulta por cliente y proyecciones.

## Verificación

- `npm test -- --runTestsByPath src/contexts/inventory/modules/products/domain/resolve-price.spec.ts` — PASS, 1 suite y 34 pruebas.
- `npx eslint src/contexts/inventory/modules/products/domain/resolve-price.ts` — PASS.
- `npm run test:integration -- --runTestsByPath tests/integration/price-lists.integration-spec.ts` — sigue FAIL. La ruta 404 inicial ya está conectada; la última ejecución deja fallos en concurrencia/confirmación renovada. El compose no define `TEST_DB_PASSWORD`; las ejecuciones usan una clave efímera local y `TEST_DATABASE_URL` solo en el proceso. No se usa `DATABASE_URL`.

## Pendiente del bloque

T061–T063 y T065 completos; completar el caso de uso de consulta de T064, hacer pasar la aceptación HTTP/concurrencia y registrar evidencia integral. El bloque 08 no se inició.
