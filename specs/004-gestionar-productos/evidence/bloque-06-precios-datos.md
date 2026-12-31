# Bloque 06 · Precios: datos y Terceros

Fecha local: 2026-12-29. Alcance exclusivo: **T052–T060**. Bloque completo; la operación comercial y su interfaz siguen pendientes según la secuencia oficial.

## Estado reconstruido antes de editar

- Raíz `7356890`, backend `c695e45`, frontend `761b915`. Los tres árboles ya tenían cambios de los bloques anteriores; la feature estaba sin seguimiento en la raíz.
- `continuidad.md` situaba el cierre en el bloque 05. T052–T060 estaban abiertas y sus archivos objetivo no existían. Se conservaron los cambios previos, incluido `infrastructure/README.md`.
- Prerrequisitos de Spec Kit: feature `specs/004-gestionar-productos`, con tareas y documentos disponibles. `requirements.md`: 16/16, sin modificar sus marcadores.
- Consultadas constitución, plan, requisitos, modelo, contratos HTTP/acceso y H3/UI/UX, junto con las guías de arquitectura, persistencia y verificación. Ignorados de Git/Docker existentes suficientes; no se publican paquetes. `.specify/extensions.yml` ausente: sin hooks previos ni posteriores.
- PostgreSQL 18 aislado en loopback 55433, base de entrada terminada en `_test`; cada fixture crea y elimina su propia base `_test`. Suites de datos ejecutadas en serie. Garage de pruebas en loopback 53900. Sin cambios de dependencias ni credenciales guardadas en esta evidencia.

## Implementación de T056–T060

- `CustomerDirectoryPort` y token `CUSTOMER_DIRECTORY`, con `searchEligible`, `readCustomers` por lote de hasta 100 UUID distintos, lectura individual y `requireEligible`. Proyección limitada a identidad permitida, estado y elegibilidad.
- `ReadCustomersUseCase` consulta el directorio existente de Terceros. `getMany` hidrata un lote; no hay una consulta por cliente. Distingue contacto propio suspendido, inexistente/ajeno e indisponibilidad técnica, sin devolver resultados anteriores.
- `CustomerDirectoryAccessAdapter` vuelve a consultar Identity en cada entrada. `assign` exige lectura de Terceros/listas y asignación; `quote` exige lectura de Terceros/productos y consulta comercial. Se prueban perfiles parciales, empresa ajena, propósito desconocido y revocación.
- `ThirdPartyCustomersModule` exporta solo el token del directorio y se registra como la única entrada pública nueva en el checker. Los tests HTTP arrancan también ese módulo para comprobar su composición real; Inventory lo consumirá en T062.
- Entidades `PriceListEntity`, `PriceListItemEntity` y `CustomerPriceListEntity`, cada una con su modelo ORM. Vigencia inclusiva derivada, día de Bogotá, intervalos abiertos, importe fijo exacto y cero distinto de ausencia. Desvincular conserva la fila y su versión; suspensión depende de la elegibilidad actual.
- Migración `1810100005000-CreatePriceLists`: claves compuestas, nombres únicos incluso deshabilitados, checks, índices y FK de empresa exclusivamente internas a Inventory. No hay FK a Terceros. Registrada junto a los tres modelos en `INVENTORY_DATABASE`.

## Verificación verde de este bloque

| Verificación | Resultado | Registro |
| --- | --- | --- |
| Entidades comerciales y calendario | 20/20 | [dominio](bloque-06-dominio.log) |
| Directorio con Identity/Terceros reales, esquema comercial y migraciones previas | 26/26, 3 suites | [datos](bloque-06-datos.log) |
| Arquitectura y entrada pública acotada | 9/9 | [arquitectura](bloque-06-arquitectura.log) |
| Tipos backend y frontend | salida 0 | [backend](bloque-06-tipos-backend.log), [frontend](bloque-06-tipos-frontend.log) |
| ESLint y formato de archivos afectados | salida 0 | [lint backend](bloque-06-eslint.log), [formato backend](bloque-06-formato.log), [lint frontend](bloque-06-eslint-frontend.log), [formato frontend](bloque-06-formato-frontend.log) |

Las **55 pruebas verdes** incluyen precisión decimal con PostgreSQL, reconstrucción de fechas/auditoría/versiones, unicidad, rechazo de relaciones entre empresas, rollback de lote inválido, persistencia del vínculo retirado, ausencia de FK externas y reversión/reinstalación sin perder el catálogo ni generar diferencias con los modelos ORM.

## Pruebas de aceptación preparadas: fallo inicial esperado

La regla de ejecución por chats permite cerrar tareas de escritura de pruebas cuando se descubren y fallan por la capacidad pendiente. **Estos resultados no acreditan la operación ni la UI terminadas.**

| Tarea | Ejecución final | Primer fallo esperado | Bloque que debe dejarlas verdes |
| --- | --- | --- | --- |
| T052 | 34 casos descubiertos y rojos | Todavía no existe `resolve-price.ts` | 07, T064 |
| T053 | 26 casos HTTP rojos, aplicación y datos reales preparados | Rutas comerciales devuelven 404 | 07, T065 |
| T054 | 10 casos de integración rojos | Precondición de lectura de lista devuelve 404 | 07, T061–T065 |
| T055, servidor simulado | 11 casos Playwright rojos | Faltan los controles de consulta, asignación y retiro | 08 |
| T055, backend real | 1 caso rojo; producto y cliente creados con HTTP 201 | Crear la lista devuelve 404 | 07 habilita la API; 08 completa el recorrido |

Registros: [resolución](bloque-06-resolucion-red.log), [HTTP](bloque-06-http-red.log), [concurrencia](bloque-06-concurrencia-red.log), [descubrimiento UI](bloque-06-ui-discovery.log), [interacción UI](bloque-06-ui-red.log), [recorrido real](bloque-06-ui-real-red.log).

T053 define estados HTTP, campos omitidos por permisos, búsquedas por propósito, pares origen/destino con versiones, retiros con versión de producto, revocación y 503 sin precio. T054 define carreras reales entre solicitudes, bloqueos observables en PostgreSQL, rollback, confirmación renovada, repetición de éxitos y cambios de impacto. **Las carreras todavía no se ejercitaron:** se detienen en la precondición 404, sin sustituir la operación pendiente por SQL de prueba.

T055 define asignación, sustitución cancelada, desvinculación y origen del importe; cambio rápido de cliente, respuesta tardía, 503, cero, ausencia de base, los dos avisos de FR-016 y confirmación renovada tras 409 para tarifa y asociación. El runner real usa `npm run dev`, disponible en este entorno, en lugar del shim global de pnpm que falla por NVM.

## Evidencia renderizada y límite de UI/UX

Chromium, 1280×720, tema claro, datos sintéticos, ruta `/inventory/products` con identificadores sintéticos en su búsqueda. La sesión se establece y luego se abre expresamente el destino para evitar confundir un fallo de navegación con un control pendiente.

- [Ficha de producto sin «Consultar precio»](playwright-bloque-06/product-pricing-H3-pricing-dad0a-and-ignores-a-late-response-chromium/pricing-pending.png).
- [Directorio actual sin la vista de listas](playwright-bloque-06/product-pricing-H3-pricing-ebff0-ginal-association-and-focus-chromium/pricing-pending.png).

Se inspeccionaron ambas capturas. Documentan la ausencia actual; **no son aprobación visual de H3**. La comparación Kivo, 1440×900/768×1024/390×844 en ambos temas, teclado/foco, móvil, etiquetas y estados comerciales queda para el bloque 08. No se modificaron pantallas ni componentes de producción en este bloque.

## Reproducción y continuidad

Usar `TEST_DATABASE_URL` local terminado en `_test`, sin recurrir a `DATABASE_URL`; para HTTP real, `TEST_STORAGE_S3_ENDPOINT=http://127.0.0.1:53900`.

- Backend: `npm test -- --runTestsByPath src/contexts/inventory/modules/products/domain/price-list.entity.spec.ts` y `npm run test:architecture -- --runTestsByPath tests/architecture/inventory.spec.ts`.
- Datos: `npm run test:integration -- --runTestsByPath tests/integration/customer-directory.integration-spec.ts tests/integration/price-list-schema.integration-spec.ts tests/integration/inventory-migrations.integration-spec.ts`.
- Aceptación pendiente: ejecutar `resolve-price.spec.ts` con `npm test`, `price-lists.e2e-spec.ts` con `npm run test:e2e` y `price-lists.integration-spec.ts` con `npm run test:integration`, siempre en serie.
- Frontend: `npx playwright test e2e/product-pricing.spec.ts --workers=1 --timeout=10000 --trace=off`; recorrido real: `npx playwright test --config=playwright.real.config.ts e2e/product-pricing-real.spec.ts`.

Siguiente bloque: **07, T061–T065**. No se implementaron sus adaptadores, casos de uso, resolvedor ni rutas. El bloque 08 conserva la implementación y verificación completa de UI/UX.
