# Evidencia · Bloque 04 · Identificación

Fecha de verificación: 2026-12-29.

## Implementado y verificado

- Campos personalizados: entidad, normalización, mapper, modelo, migración y pruebas unitarias.
- Fotografías: agregado de orden/principal, modelos, mappers, migración e índice parcial de principal.
- Storage: perfiles privados `inventory/products/images/` y `inventory/products/thumbs/`, salida WebP estática, límites de 5 MiB y 25 MP, lectura acotada y barrido registrado.
- API: manifiesto de campos/fotos, preparación multipart y descarga privada autorizada.
- Búsqueda: coincidencias en fabricante, marca, identificadores y `EXISTS` de campos sin multiplicar filas; proyección de campos e imágenes por producto.

## Comandos y resultados

- `npm run typecheck -- --pretty false` (backend): OK.
- ESLint dirigido de los archivos del bloque (backend): OK.
- `npm test -- --runTestsByPath ...product-field... ...product-image... ...sharp-image...`: 3 suites, 13 tests OK.
- `npm test -- --runTestsByPath ...file-storage.factory... ...managed-file-storage... ...sharp-image...`: 3 suites, 18 tests OK.
- `npm run test:architecture -- --runTestsByPath tests/architecture/inventory.spec.ts`: 9 tests OK.
- PostgreSQL aislado (`TEST_DATABASE_URL` del contenedor `contabilidad-postgres-test-1`), migraciones: 4 tests OK.
- Integración del bloque (Garage, PostgreSQL, búsqueda y compensación): 3 suites, 10 tests OK.
- `node_modules/.bin/tsc -b` (frontend): OK.
- ESLint dirigido (frontend): OK.
- Vitest `src/modules/inventory/products/permissions.test.ts`: 4 tests OK.
- Playwright local Vite `product-gallery-real.spec.ts`: 1 test OK; captura [product-gallery-real.png](ui/product-gallery-real.png) y estado [product-gallery-real.json](ui/product-gallery-real.json).

## Alcance cerrado

- Garage y PostgreSQL se ejecutaron con el contenedor de prueba activo; se cubrieron PUT incierto, fallo de miniatura, compensación, referencia conservada y migraciones.
- El barrido comprueba referencias de `image_key` y `thumbnail_key` antes de `removeOrphan`; las reservas siguen protegidas por Storage.
- La galería V2/V3 se verificó con selección de seis archivos truncada a cinco, previsualización, cambio de principal, retiro y retorno de foco.

Bloque 04 terminado. El bloque 05 queda como siguiente bloque y no se inició en esta sesión.
