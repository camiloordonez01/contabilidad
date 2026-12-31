# Evidencia · US1 catálogo de productos

Fecha: 2026-12-29 20:xx America/Bogota

## Cambios verificados

- T028: `MoneyDisplay` conserva el formato anterior sin centavos y acepta `showCents` con dos decimales exactos. Se cubrieron ausencia, cero, centavos, redondeo y valores grandes en `src/shared/money/format-money.test.ts` y stories.
- T029: API, esquemas Zod, claves de React Query, cancelación por `AbortSignal`, invalidación por empresa y UUID de operación en `modules/inventory/products/api`.
- T030: `AreaShell` y `CompanyScopeNotice` aceptan el texto de alcance del catálogo sin cambiar el aviso de otras áreas.
- T031: directorio y ficha reutilizan `CollectionPanel`, `DataTable`, `StatusBadge`, `MoneyDisplay` y estados de carga, vacío y error.
- T032: panel lateral con React Hook Form/Zod, selector cerrado de tipo/unidad, campos de duplicado y diálogo de impacto con versión/token.
- T033: ruta autenticada `/inventory/products`, navegación Inventario → Productos, búsqueda validada y parámetros de directorio/detalle.

## Pruebas y evidencia

- `frontend`: `pnpm typecheck` ✅
- `frontend`: `pnpm lint` ✅
- `frontend`: `pnpm test` ✅ (24 archivos, 127 pruebas)
- `frontend`: `pnpm build` ✅
- Protección de ruta: Playwright navegó a `/inventory/products` sin sesión y observó redirección a `/login?returnTo=%2Finventory%2Fproducts`.
- Recorrido sintético autenticado: Playwright interceptó sesión, permisos, unidades y productos; verificó render del directorio y del detalle, búsqueda/estado visibles y URL con `id` conservando filtros.
- Capturas: [directorio escritorio](ui/productos-directorio-desktop.png), [detalle escritorio](ui/productos-detalle-desktop.png), [directorio móvil 390 px](ui/productos-directorio-mobile.png), [V1 directorio](ui/productos-v1-directorio.png), [V1 retorno/foco](ui/productos-v1-retorno.png), [confirmación de estado](ui/productos-v1-confirmacion.png), [login/redirección escritorio](ui/productos-login-desktop.png), [login/redirección móvil](ui/productos-login-mobile.png).

## Pendiente

- T034 queda abierto: la prueba de cancelar el panel aún observa el overlay de Sheet abierto y no confirma la restauración de foco al disparador. La comparación visual del directorio y detalle ya quedó capturada; falta cerrar y repetir ese estado de interacción antes de marcar T034.
- La ejecución con backend/PostgreSQL y usuarios reales queda para el recorrido integrado posterior; esta evidencia usa datos sintéticos y no contiene credenciales.
