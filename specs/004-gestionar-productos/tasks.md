---
description: "Implementación y validación de Inventario > Productos"
---

# Tasks: Inventario > Productos

**Entrada** · [Plan](plan.md), [especificación](spec.md), [decisiones](research.md), [modelo](data-model.md), [DBML](inventory.dbml), [HTTP](contracts/http.md), [acceso](contracts/access.md), [UI/UX](ui-ux.md) y [validación](quickstart.md).

**Pruebas** · Los escenarios de la especificación, SC-001 a SC-006 y los principios V y VI de la [constitución](../../.specify/memory/constitution.md) requieren controles funcionales, de riesgo y visuales. Escribir primero los casos de aceptación, comprobar que detectan la carencia y volver a ejecutarlos tras integrar cada historia.

## Formato y rutas

`[P]` permite trabajar simultáneamente dentro de los grupos señalados al final. `[USn]` identifica la historia de la especificación. Las rutas de trabajo parten de la raíz del repositorio. Los destinos nuevos se crean al implementar. Las citas de campo enlazan con el índice del modelo. Mantener un archivo por entidad, modelo decorado y mapper estático.

## Phase 1: Preparación

**Objetivo** · Confirmar el entorno y conservar las referencias necesarias para validar cambios.

- [X] T001 Verificar herramientas y comandos de [quickstart.md](quickstart.md) contra `backend/package.json` y `frontend/package.json`. Preparar PostgreSQL y Garage aislados, registrar versiones y estado inicial sin credenciales en `specs/004-gestionar-productos/evidence/entorno.md`.
- [X] T002 [P] Validar `specs/004-gestionar-productos/inventory.dbml` con el lector v2 de la guía. Contrastar SVG e índices parciales con el modelo y dejar la referencia para migraciones en `specs/004-gestionar-productos/evidence/esquema.md`.
- [X] T003 [P] Capturar Terceros y Kivo antes de cambios compartidos según [UI/UX](ui-ux.md#evidencia-exigida-al-implementar). Registrar stories, tamaños, temas, foco y paginación en `specs/004-gestionar-productos/evidence/referencia-ui.md`.
- [X] T004 [P] Preparar datos sintéticos de dos empresas, sedes, perfiles parciales y clientes activos e inelegibles en `backend/tests/setup/inventory-fixtures.ts`. Reutilizar los fixtures de acceso y Terceros sin crear cuentas fuera de pruebas.

## Phase 2: Fundamentos compartidos

**Objetivo** · Proveer permisos, persistencia, reintentos y composición común antes de las historias. FR-001 a FR-003, FR-018 y SC-005.

- [X] T005 [P] Especificar los límites de Inventory, registros de contexto y dependencias permitidas en `backend/tests/architecture/inventory.spec.ts`. Detectar importaciones de repositorios de Terceros y librerías externas en dominio.
- [X] T006 [P] Cubrir la [matriz de acceso](contracts/access.md), empresa ajena, revocación, invocación directa y ausencia de permisos implícitos en `backend/tests/integration/inventory-access.integration-spec.ts` con los perfiles de T004.
- [X] T007 [P] Definir escritura repetida, huella distinta, rollback y respuesta de commit perdida de FR-003 en `backend/tests/integration/inventory-write.integration-spec.ts`. Comprobar la autorización antes de leer un recibo.
- [X] T008 Crear los códigos de la matriz en `backend/src/contexts/identity/contracts/permissions.ts` y migración reversible en `backend/src/contexts/identity/infrastructure/persistence/migrations/1810000000000-AddInventoryPermissions.ts`. Conservar los códigos anteriores, las restricciones y el alcance de las concesiones.
- [X] T009 Crear `backend/src/contexts/inventory/infrastructure/persistence/inventory.database.ts` y `backend/src/contexts/inventory/infrastructure/persistence/inventory-persistence.module.ts`. Componer `backend/src/contexts/inventory/inventory.module.ts` y `backend/src/contexts/inventory/modules/products/products.module.ts` en `backend/src/app.module.ts`. Registrar inventory en `backend/scripts/migrations.ts` incluida la ejecución compilada.
- [X] T010 [P] Verificar sesión en `backend/src/contexts/inventory/infrastructure/http/inventory-identity.guard.ts` y acceso efectivo en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/identity/inventory-access.adapter.ts`. Inyectar el puerto puro de `backend/src/contexts/inventory/modules/products/application/ports/out/inventory-access.port.ts` y comprobar empresa y permisos al entrar y al confirmar según [acceso](contracts/access.md).
- [X] T011 [P] Crear modelo `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/write-receipt.model.ts` y migración `backend/src/contexts/inventory/infrastructure/persistence/migrations/1810100000000-CreateInventoryReceipts.ts` conforme a [`write_receipt.company_id`](data-model.md#write_receipt), [`write_receipt.actor_id`](data-model.md#write_receipt), [`write_receipt.operation_id`](data-model.md#write_receipt), [`write_receipt.operation`](data-model.md#write_receipt), [`write_receipt.request_fingerprint`](data-model.md#write_receipt), [`write_receipt.resource_id`](data-model.md#write_receipt), [`write_receipt.result_version`](data-model.md#write_receipt), [`write_receipt.recorded_at`](data-model.md#write_receipt).
- [X] T012 [P] Implementar normalización separada de igualdad y búsqueda en `backend/src/contexts/inventory/modules/products/domain/catalog-key.ts` y dinero exacto de FR-018 en `backend/src/contexts/inventory/modules/products/domain/catalog-price.ts`. Probar cero, ausencia, máximo, exceso de precisión y negativos en `backend/src/contexts/inventory/modules/products/domain/catalog-price.spec.ts`.
- [X] T013 [P] Incorporar códigos de sesión en `frontend/src/modules/identity/session/model/contracts.ts` y proyectar permisos efectivos en `frontend/src/modules/inventory/products/permissions.ts`. Verificar acceso parcial en `frontend/src/modules/inventory/products/permissions.test.ts` sin deducir capacidades del rol.
- [X] T014 Implementar `backend/src/contexts/inventory/modules/products/application/ports/out/inventory-transaction.port.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/inventory-transaction.adapter.ts` sobre TransactionRunner. Aplicar [orden de bloqueos y recibos](data-model.md#estado-y-cambios-simultáneos), versiones, huella de propuesta y recuperación con la misma clave. Implementar el cálculo común de `impactToken` y el bloqueo de titulares del [modelo](data-model.md#impacto-de-deshabilitar). Comprobar recibos antes de comparar versiones e impacto en un reintento autorizado.
- [X] T015 Traducir errores de `backend/src/contexts/inventory/modules/products/application/errors/inventory-conflict.error.ts` en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/mappers/inventory-error.mapper.ts`. Respetar estados, códigos, mensajes públicos, detalles por campo y no-store del [contrato HTTP](contracts/http.md). Evitar cuerpos y datos privados en logs.
- [X] T016 Registrar modelos, migraciones y proveedores compartidos en `backend/src/contexts/inventory/infrastructure/persistence/inventory.database.ts` y `backend/src/contexts/inventory/modules/products/products.module.ts`. Adaptar `backend/tests/setup/inventory-database.ts` y `backend/tests/setup/identity-browser-harness.ts` para limpieza aislada. Ejecutar T005–T007 en secuencia y registrar resultados en `specs/004-gestionar-productos/evidence/fundamentos.md`.

**Punto de control** · El contexto arranca y se migra sin romper los contextos actuales. Confirmar aislamiento y reintentos antes de US1.

## Phase 3: US1 · Registrar y mantener el catálogo (P1) · MVP

**Objetivo** · Habilitar el directorio y el ciclo de vida del artículo y servicio en una empresa. FR-001 a FR-006, FR-009 y FR-020 a FR-027.

**Prueba independiente** · V1 y V7. Desde un catálogo vacío, dar de alta ambos tipos solo con sus datos mínimos, volver a abrir, editar ubicación, cambiar de sede, probar duplicados y deshabilitar/reactivar. Recuperar los datos sin depender de galerías, clasificaciones ni listas.

### Pruebas de US1

- [X] T017 [P] [US1] Cubrir la tabla de [unicidad](data-model.md#unicidad-y-recuperación-del-producto), cambios de nombre, quitar referencia, inactivos, cero y ausencia de base en `backend/src/contexts/inventory/modules/products/domain/product.entity.spec.ts`.
- [X] T018 [P] [US1] Definir en `backend/tests/integration/products.integration-spec.ts` carreras de creación y edición, reconstrucción exacta de importes, intento de cambiar tipo o unidad y aislamiento de empresa con PostgreSQL.
- [X] T019 [P] [US1] Especificar en `backend/tests/e2e/products.e2e-spec.ts` el contrato de unidades, directorio, detalle, altas multipart sin fotos, edición, estado, rechazo de campos ajenos y errores 401/403/404/409/422. Exigir `expectedImpactToken` al deshabilitar, aun sin vínculos. Comprobar rechazo por ausencia o discrepancia.
- [X] T020 [P] [US1] Preparar V1 en `frontend/e2e/products-real.spec.ts` con panel, cancelación, conflictos, salida con cambios, enlaces, navegación y recuperación de foco según [UI/UX H1](ui-ux.md).

### Implementación de US1

- [X] T021 [US1] Crear semilla y modelo de unidades en `backend/src/contexts/inventory/infrastructure/persistence/migrations/1810100001000-CreateProductUnits.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/unit-of-measure.model.ts` para [`unit_of_measure.code`](data-model.md#unit_of_measure), [`unit_of_measure.name`](data-model.md#unit_of_measure). Proveer su lectura en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/unit-catalog.adapter.ts`.
- [X] T022 [US1] Construir `backend/src/contexts/inventory/modules/products/domain/product.entity.ts` con las reglas de identidad, alta y transición de estado de [`product.id`](data-model.md#product), [`product.company_id`](data-model.md#product), [`product.kind`](data-model.md#product), [`product.unit_code`](data-model.md#product), [`product.name`](data-model.md#product), [`product.reference`](data-model.md#product), [`product.barcode`](data-model.md#product), [`product.status`](data-model.md#product), [`product.version`](data-model.md#product).
- [X] T023 [US1] Traducir la ficha completa en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/product.model.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/mappers/product.mapper.ts`, incluyendo [`product.description`](data-model.md#product), [`product.brand`](data-model.md#product), [`product.manufacturer`](data-model.md#product), [`product.location`](data-model.md#product), [`product.base_price`](data-model.md#product), [`product.updated_by`](data-model.md#product), [`product.updated_at`](data-model.md#product). Derivar el último cambio de la operación autorizada.
- [X] T024 [US1] Crear tabla, FK de unidad, checks e índices del producto en `backend/src/contexts/inventory/infrastructure/persistence/migrations/1810100002000-CreateProducts.ts`. Aplicar la [unicidad parcial](data-model.md#unicidad-y-recuperación-del-producto) a [`product.name_key`](data-model.md#product), [`product.reference_key`](data-model.md#product), [`product.barcode_key`](data-model.md#product). Registrar ambas migraciones y modelos en `backend/src/contexts/inventory/infrastructure/persistence/inventory.database.ts`. La clasificación se añade en US4.
- [X] T025 [US1] Implementar `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/products.adapter.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/product-directory.adapter.ts` con puertos de lectura y escritura en `backend/src/contexts/inventory/modules/products/application/ports/out/products.port.ts`. Limitar por empresa, paginar y contar con orden estable, búsqueda básica, filtros de tipo, marca y estado. Traducir conflictos conocidos de unicidad.
- [X] T026 [US1] Coordinar altas, edición, consulta, estado y reactivación en `backend/src/contexts/inventory/modules/products/application/use-cases/save-product.use-case.ts`, `backend/src/contexts/inventory/modules/products/application/use-cases/read-products.use-case.ts` y `backend/src/contexts/inventory/modules/products/application/use-cases/change-product-status.use-case.ts`. Actualizar versión y auditoría en la transacción de T014. Calcular la vista previa autorizada y comprobar bajo bloqueo el conjunto de vínculos conforme a FR-009. Incorporar los vínculos de precios y clasificación en T061 y T080.
- [X] T027 [US1] Exponer unidades, directorio, detalle, POST, PATCH y cambio de estado con DTO, Swagger y multipart en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/products.controller.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/dto/product-payload.dto.ts`. Registrar proveedores en `backend/src/contexts/inventory/modules/products/products.module.ts`. Rechazar secciones aún no soportadas sin descartar entradas silenciosamente. Incluir `impactToken` en detalle y validar `expectedImpactToken` en el DTO de estado según [confirmaciones](contracts/http.md#confirmaciones-y-conflictos).
- [X] T028 [P] [US1] Ampliar `frontend/src/shared/money/format-money.ts` y `frontend/src/shared/components/money-display.tsx` con dos decimales exactos opcionales. Demostrar ausencia, cero, centavos, máximo y comportamiento anterior en `frontend/src/shared/components/money-display.stories.tsx` y `frontend/src/shared/money/format-money.test.ts`.
- [X] T029 [P] [US1] Implementar `frontend/src/modules/inventory/products/api/products-api.ts`, `frontend/src/modules/inventory/products/api/products-queries.ts` y `frontend/src/modules/inventory/products/schemas/product.ts` con React Query y Zod. Diferenciar falta de precio, cero y error. Conservar UUID de reintentos y versión, cancelar peticiones e invalidar caché por empresa y permisos.
- [X] T030 [P] [US1] Adaptar `frontend/src/pages/area-shell.tsx` y `frontend/src/modules/organizations/branches/components/company-scope-notice.tsx` para emitir una sola vez el mensaje FR-001 al elegir sede, preservando otros módulos.
- [X] T031 [US1] Construir `frontend/src/modules/inventory/products/views/product-directory-view.tsx` y `frontend/src/modules/inventory/products/views/product-detail-view.tsx` siguiendo [UI/UX H1](ui-ux.md) y FR-020, FR-021, FR-022, FR-023, FR-024 y FR-027. Resolver carga, actualización, vacíos, error, página inválida, falta de acceso y estado con texto.
- [X] T032 [US1] Implementar el panel `frontend/src/modules/inventory/products/components/product-form-sheet.tsx` con React Hook Form, selector cerrado y aviso de duplicado. En `frontend/src/modules/inventory/products/components/product-status-dialog.tsx` confirmar el impacto con su indicador y restaurar el foco. En `frontend/src/modules/inventory/products/api/products-api.ts` transmitir `expectedImpactToken`. Si el impacto o versión cambian, recargar, avisar y solicitar nueva confirmación sin repetir automáticamente. Cubrir descarte, error de campo, bloqueo de reenvío y revisión de versión según [UI/UX](ui-ux.md), FR-025 y FR-026.
- [X] T033 [US1] Conectar `frontend/src/modules/inventory/products/index.ts` y `frontend/src/pages/inventory/products-page.tsx` a `frontend/src/app/router.tsx` y `frontend/src/pages/area-navigation.tsx`. Validar destino y parámetros, proteger enlaces directos, preservar filtros y foco al volver y retirar datos ante pérdida de acceso.
- [X] T034 [US1] Ejecutar T017–T020 y V1 y las rutas, permisos y navegación de V7. La descarga directa se comprueba en T051 y el recorrido completo en T092. Comparar visualmente el directorio, ficha, panel y confirmación con [UI/UX](ui-ux.md#evidencia-exigida-al-implementar) para FR-020 a FR-027. Guardar capturas, interacción, resultados y pendientes de SC-001, SC-005 y SC-006 en `specs/004-gestionar-productos/evidence/us1-catalogo.md`.

**Punto de control** · Se puede demostrar el catálogo sin crear tarifas ni depender de Terceros.

## Phase 4: US2 · Identificar por referencia, características y fotos (P1)

**Objetivo** · Reconocer la presentación correcta en una búsqueda y gestionar sus fotos privadas. Adelantar de H4 la captura y modificación de campos personalizados necesaria para H2. FR-008, FR-010 a FR-013, FR-021 a FR-027.

**Prueba independiente** · V2 y V3 sobre US1. Crear dos botellas de igual nombre con referencias y capacidades distintas. Buscar por código con ceros y por «750 ml». Ampliar, sustituir y retirar la principal, comprobar el servicio sin foto y recuperar una carga fallida. No se necesitan listas ni categorías.

### Pruebas de US2

- [X] T035 [P] [US2] Definir en `backend/tests/e2e/product-images.e2e-spec.ts` el contrato multipart y JPEG privado, archivo ajeno, firma falsa, formatos, tamaño acumulado, posición repetida, sexto archivo y acceso revocado de FR-012 y FR-013. Verificar máximos inclusivos de FR-012, exceso de píxeles, bytes y animación con los resultados de V3.
- [X] T036 [P] [US2] Reproducir con Garage y PostgreSQL fallos de miniatura, PUT incierto, rollback, commit incierto, reintento y barrido bajo reserva en `backend/tests/integration/product-images.integration-spec.ts`.
- [X] T037 [P] [US2] Cubrir búsqueda por fabricante, código, referencia y valor, caracteres literales, orden, filtros concurrentes y una fila por producto en `backend/tests/integration/product-search.integration-spec.ts`. Comprobar que la proyección no filtra datos ajenos.
- [X] T038 [P] [US2] Automatizar V2 y V3 en `frontend/e2e/product-gallery-real.spec.ts` con selección múltiple, vista previa, descarte, error por archivo, retorno y controles de teclado y tacto según [UI/UX H2](ui-ux.md).

### Implementación de US2

- [X] T039 [P] [US2] Implementar `backend/src/contexts/inventory/modules/products/domain/product-field.entity.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/product-field.model.ts` con migración `backend/src/contexts/inventory/infrastructure/persistence/migrations/1810100003000-CreateProductFields.ts` para [`product_field.company_id`](data-model.md#product_field), [`product_field.product_id`](data-model.md#product_field), [`product_field.name`](data-model.md#product_field), [`product_field.name_key`](data-model.md#product_field), [`product_field.value`](data-model.md#product_field). Cubrir en `backend/src/contexts/inventory/modules/products/domain/product-field.entity.spec.ts` alta, edición, nombres equivalentes y retiro.
- [X] T040 [P] [US2] Implementar reglas de orden y elección de principal en `backend/src/contexts/inventory/modules/products/domain/product-image.entity.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/product-image.model.ts`. Crear `backend/src/contexts/inventory/infrastructure/persistence/migrations/1810100004000-CreateProductImages.ts` con el [índice de principal](data-model.md#unicidad-y-recuperación-del-producto) para [`product_image.id`](data-model.md#product_image), [`product_image.company_id`](data-model.md#product_image), [`product_image.product_id`](data-model.md#product_image), [`product_image.position`](data-model.md#product_image), [`product_image.is_primary`](data-model.md#product_image), [`product_image.image_key`](data-model.md#product_image), [`product_image.thumbnail_key`](data-model.md#product_image).
- [X] T041 [P] [US2] Ampliar `backend/src/platform/storage/file-storage.factory.ts`, `backend/src/platform/storage/processing/file-processor.ts` y `backend/src/platform/storage/processing/sharp-image.processor.ts` para WebP estático mediante opción de perfil. Probar firma, animación, dimensiones, orientación y regresión de perfiles existentes en `backend/src/platform/storage/processing/sharp-image.processor.spec.ts`. Verificar dimensiones originales antes de redimensionar y limitar la decodificación según FR-012. Probar animaciones también en los demás formatos que las admitan.
- [X] T042 [US2] Registrar modelos y migraciones en `backend/src/contexts/inventory/infrastructure/persistence/inventory.database.ts`. Incorporar mappers propios en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/mappers/product-field.mapper.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/mappers/product-image.mapper.ts`. Ampliar `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/products.adapter.ts` para aplicar conjuntamente campos y manifiesto de fotos bajo bloqueo.
- [X] T043 [US2] Ampliar `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/product-directory.adapter.ts` con coincidencias parciales, prioridad de identificador, EXISTS sobre campos y proyección por lote de valores e imagen principal. Mantener paginación y conteo de FR-010, FR-011 y FR-023.
- [X] T044 [US2] Registrar los dos perfiles de almacenamiento en `backend/src/contexts/inventory/infrastructure/product-files.module.ts` y coordinar preparación, reservas, compensación y liberación de ambas representaciones en `backend/src/contexts/inventory/modules/products/application/use-cases/prepare-product-images.ts`. Aplicar [ciclo de fotos](data-model.md#ciclo-de-fotos) y huella del contenido en `backend/src/contexts/inventory/modules/products/application/use-cases/save-product.use-case.ts`.
- [X] T045 [US2] Implementar barrido por perfil en `backend/src/contexts/inventory/modules/products/application/use-cases/cleanup-product-images.use-case.ts` y registrarlo en `backend/src/contexts/inventory/infrastructure/inventory-maintenance.module.ts`. Revalidar referencias y reservas, proteger claves inciertas y cubrir limpieza de fixtures en `backend/tests/setup/inventory-database.ts`.
- [X] T046 [US2] Completar `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/products.controller.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/dto/product-payload.dto.ts` con manifiesto, campos, límites de recepción y GET privado de imágenes. Autorizar la descarga en `backend/src/contexts/inventory/modules/products/application/use-cases/read-product-image.use-case.ts`, documentar respuestas binarias y registrar puertos en `backend/src/contexts/inventory/modules/products/products.module.ts`. Diferenciar 413 por bytes de 422 por resolución o animación e identificar la imagen rechazada.
- [X] T047 [P] [US2] Implementar edición de pares en `frontend/src/modules/inventory/products/components/product-fields.tsx` y validación en `frontend/src/modules/inventory/products/schemas/product-fields.ts` para artículos y servicios. Mostrar unidades escritas, enfocar errores y ocultar la sección vacía conforme a FR-008 y [UI/UX H4](ui-ux.md).
- [X] T048 [P] [US2] Implementar gestión de selección, previsualización y errores en `frontend/src/modules/inventory/products/components/product-image-picker.tsx` y galería accesible en `frontend/src/modules/inventory/products/components/product-gallery.tsx` según [UI/UX H2](ui-ux.md). Distinguir imagen ausente de fallo recuperable. Anunciar formatos, tamaño, megapíxeles y exclusión de animaciones antes de seleccionar.
- [X] T049 [P] [US2] Ampliar `frontend/src/modules/inventory/products/api/products-api.ts` y `frontend/src/modules/inventory/products/api/products-queries.ts` con manifiesto, imágenes privadas y coincidencias. Cargar miniaturas visibles y liberar objetos temporales, datos de sesión y descargas pendientes al cerrar o cambiar de empresa.
- [X] T050 [US2] Integrar campos y fotos en `frontend/src/modules/inventory/products/components/product-form-sheet.tsx`, `frontend/src/modules/inventory/products/views/product-detail-view.tsx` y `frontend/src/modules/inventory/products/views/product-directory-view.tsx`. Verificar que cancelar conserva la ficha y que la búsqueda explica cada coincidencia sin duplicados.
- [X] T051 [US2] Ejecutar T035–T038. Revisar V2/V3, acceso directo a binarios de V7, búsqueda sin coincidencias, nombres largos, galería y errores con [UI/UX](ui-ux.md#evidencia-exigida-al-implementar) y FR-008, FR-010 a FR-013, FR-021 a FR-027. Guardar evidencia de interacción y comparación para SC-002, SC-003 y SC-006 en `specs/004-gestionar-productos/evidence/us2-identificacion.md`.

**Punto de control** · Las pruebas comprueban la identidad de la presentación, el aislamiento de imágenes y la recuperación sin cambios parciales.

## Phase 5: US3 · Consultar y administrar el precio por cliente (P1)

**Objetivo** · Gestionar listas compartidas y explicar el importe aplicable con datos actuales. FR-001 a FR-003, FR-009, FR-014 a FR-019 y FR-020 a FR-027.

**Prueba independiente** · V4 y V5. Con el artículo de US1 y tres clientes sintéticos, asignar Talleres a dos. Probar límites de fecha, lista vacía, precio cero y cambio de base. Reemplazar y retirar una asociación. Verificar que no cambian los demás clientes y que un fallo no devuelve un precio confirmado.

### Pruebas de US3

- [X] T052 [P] [US3] Cubrir todos los casos de la [tabla de decisión](contracts/http.md#consulta-comercial) y de FR-019 en `backend/src/contexts/inventory/modules/products/domain/resolve-price.spec.ts`, incluidos día de Bogotá, ambos extremos, vigencia abierta y consulta de fecha pasada con valores actuales.
- [X] T053 [P] [US3] Especificar en `backend/tests/e2e/price-lists.e2e-spec.ts` los contratos de listas, tarifas, búsqueda por propósito, vínculos, consulta comercial y permisos de vendedor sin administración. Verificar datos omitidos y estado HTTP exacto. Probar pares de origen y destino con sus versiones, `expectedProductVersion` en retiros y errores por datos ausentes o incoherentes.
- [X] T054 [P] [US3] Definir concurrencia de asignaciones, carrera entre edición de tarifa y estado, conflictos de versión, retiro y lote inválido en `backend/tests/integration/price-lists.integration-spec.ts`. Exigir cambios completos o rollback. Intercalar ediciones de origen, destino y base mientras se confirma. Verificar 409 sin cambios, confirmación renovada y repetición de un éxito. Probar deshabilitación de producto y lista tras un cambio de vínculos.
- [X] T055 [P] [US3] Definir en `frontend/e2e/product-pricing-real.spec.ts` asignación, sustitución cancelada, retiro y origen del importe. Simular cambio rápido de cliente, respuesta tardía y 503 en `frontend/e2e/product-pricing.spec.ts` según [UI/UX H3](ui-ux.md). Contrastar ambos avisos de FR-016, cancelación, cero, base ausente y nueva confirmación tras 409.

### Implementación de US3

- [X] T056 [P] [US3] Publicar `backend/src/contexts/third-parties/contracts/customer-directory.port.ts`, implementar búsqueda, lectura por lote y elegibilidad en `backend/src/contexts/third-parties/modules/third-parties/application/use-cases/read-customers.use-case.ts` y exponer `backend/src/contexts/third-parties/third-party-customers.module.ts`. Autorizar solo esa entrada en `backend/scripts/architecture.ts` y probar el [contrato público](contracts/access.md#contrato-nuevo-de-terceros) en `backend/tests/integration/customer-directory.integration-spec.ts`.
- [X] T057 [P] [US3] Crear `backend/src/contexts/inventory/modules/products/domain/price-list.entity.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/price-list.model.ts` con estado explícito, vigencia derivada y reconstrucción de [`price_list.id`](data-model.md#price_list), [`price_list.company_id`](data-model.md#price_list), [`price_list.name`](data-model.md#price_list), [`price_list.name_key`](data-model.md#price_list), [`price_list.status`](data-model.md#price_list), [`price_list.valid_from`](data-model.md#price_list), [`price_list.valid_to`](data-model.md#price_list), [`price_list.version`](data-model.md#price_list), [`price_list.updated_by`](data-model.md#price_list), [`price_list.updated_at`](data-model.md#price_list).
- [X] T058 [P] [US3] Modelar tarifas con `backend/src/contexts/inventory/modules/products/domain/price-list-item.entity.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/price-list-item.model.ts` según [`price_list_item.company_id`](data-model.md#price_list_item), [`price_list_item.price_list_id`](data-model.md#price_list_item), [`price_list_item.product_id`](data-model.md#price_list_item), [`price_list_item.amount`](data-model.md#price_list_item). Diferenciar importe fijo y retirada de fila según FR-014 y FR-018.
- [X] T059 [P] [US3] Modelar la asignación en `backend/src/contexts/inventory/modules/products/domain/customer-price-list.entity.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/customer-price-list.model.ts` para [`customer_price_list.company_id`](data-model.md#customer_price_list), [`customer_price_list.third_party_id`](data-model.md#customer_price_list), [`customer_price_list.price_list_id`](data-model.md#customer_price_list), [`customer_price_list.version`](data-model.md#customer_price_list), [`customer_price_list.updated_by`](data-model.md#customer_price_list), [`customer_price_list.updated_at`](data-model.md#customer_price_list). Distinguir vínculo ausente, suspendido y desvinculado en la lectura.
- [X] T060 [US3] Crear `backend/src/contexts/inventory/infrastructure/persistence/migrations/1810100005000-CreatePriceLists.ts` con FK de empresa internas, checks, índices y claves de tarifa y asignación. Registrar modelos y migración en `backend/src/contexts/inventory/infrastructure/persistence/inventory.database.ts`. Probar que no se necesitan FK a Terceros.
- [X] T061 [US3] Implementar mappers separados y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/price-lists.adapter.ts`, `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/customer-price-list.adapter.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/price-query.adapter.ts`. Usar proyecciones paginadas, bloqueos en orden y una lectura consistente de producto, vínculo, lista y tarifa. Incorporar las tarifas al impacto de producto y las tarifas y clientes al de lista. Devolver base y versión de producto en la página de tarifas. Bloquear todos los titulares que cambien de relación.
- [X] T062 [US3] Conectar el puerto de Terceros en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/third-parties/customer-directory.adapter.ts`. Gestionar propósito, elegibilidad, clientes inactivos y errores de dependencia en `backend/src/contexts/inventory/modules/products/application/use-cases/assign-customer-price-list.use-case.ts`. Comprobar origen y actualizar asociación y listas afectadas atómicamente. Comparar bajo bloqueo la versión del vínculo, `expectedPreviousListVersion` y `expectedListVersion` según [HTTP](contracts/http.md#listas-y-clientes) antes de escribir.
- [X] T063 [US3] Implementar consulta, alta, edición, estado y gestión de tarifas por lote en `backend/src/contexts/inventory/modules/products/application/use-cases/manage-price-lists.use-case.ts` y `backend/src/contexts/inventory/modules/products/application/use-cases/change-list-items.use-case.ts`. Aplicar permisos diferenciados, validación completa y versión de cabecera. Verificar al retirar `expectedProductVersion` y al deshabilitar `expectedImpactToken`. Ante cualquier discrepancia rechazar el guardado completo.
- [X] T064 [US3] Seleccionar el importe y motivo de FR-017 en `backend/src/contexts/inventory/modules/products/domain/resolve-price.ts` y coordinar consulta de cliente, acceso y reloj de negocio en `backend/src/contexts/inventory/modules/products/application/use-cases/query-product-price.use-case.ts`. Impedir el retorno a la base cuando falle una dependencia.
- [X] T065 [US3] Exponer las rutas de [listas, clientes y consulta](contracts/http.md#listas-y-clientes) en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/price-lists.controller.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/product-customers.controller.ts` con DTO, errores, Swagger y respuestas privadas. Registrar capacidades y proveedores en `backend/src/contexts/inventory/modules/products/products.module.ts`. Documentar las versiones de vínculo, origen, destino, lista y producto y el indicador de impacto con sus condiciones de obligatoriedad.
- [X] T066 [P] [US3] Crear cliente tipado, validadores y consultas en `frontend/src/modules/inventory/products/api/price-lists-api.ts`, `frontend/src/modules/inventory/products/schemas/price-list.ts` y `frontend/src/modules/inventory/products/api/price-list-queries.ts`. Invalidar precios al cambiar base, estado, vigencia, tarifa o vínculo. Mantener documento y cliente fuera de la URL. Enviar las versiones e indicador de impacto presentados, nunca reemplazarlos automáticamente con datos recargados.
- [X] T067 [P] [US3] Construir directorio y panel de listas en `frontend/src/modules/inventory/products/views/price-lists-view.tsx` y `frontend/src/modules/inventory/products/components/price-list-sheet.tsx` según [UI/UX H3](ui-ux.md). Separar visiblemente estado, fechas y vigencia.
- [X] T068 [P] [US3] Crear editor de tarifas en `frontend/src/modules/inventory/products/components/list-items-editor.tsx` con cambios pendientes, errores por producto, retiro confirmado y guardado por lote independiente de la cabecera. Antes de retirar, mostrar producto, lista y base exacta, cero incluido, o «Sin precio definido». Al cancelar excluir la retirada. Si cambia la base, exigir que se revise el lote.
- [X] T069 [P] [US3] Crear búsqueda, tabla de clientes y confirmaciones en `frontend/src/modules/inventory/products/components/list-customers.tsx`. Mostrar suspensión, destino anterior, nueva lista y advertencia de vigencia. Permitir cancelar y retirar según la matriz de acceso. Al desvincular, identificar cliente y lista y explicar el resultado general por producto sin mostrar importes. Requerir otra confirmación si cambió el vínculo o cualquiera de las listas.
- [X] T070 [US3] Implementar `frontend/src/modules/inventory/products/components/product-price-query.tsx` y conectarlo a `frontend/src/modules/inventory/products/views/product-detail-view.tsx`. Separar base y resultado, mostrar fecha, moneda, unidad, origen, motivo y ayuda de vigencia. Descartar respuestas obsoletas y ofrecer reintento sin importe.
- [X] T071 [US3] Componer detalle y pestañas de lista en `frontend/src/modules/inventory/products/views/price-list-detail-view.tsx`, exportar por `frontend/src/modules/inventory/products/index.ts` e integrar la vista y el destino por permisos en `frontend/src/pages/inventory/products-page.tsx`. Mantener los tres guardados independientes. Al deshabilitar la lista, aplicar [confirmaciones](contracts/http.md#confirmaciones-y-conflictos) y permitir revisar el impacto actualizado.
- [X] T072 [US3] Ejecutar T052–T055 y V4/V5 con consulta comercial sin administración. Registrar en `specs/004-gestionar-productos/evidence/us3-precios.md` la matriz de importes, conflictos, permisos y evidencia visual de [UI/UX H3](ui-ux.md) para FR-014 a FR-019, FR-020 a FR-027 y SC-004 a SC-006.

**Punto de control** · Un vendedor puede explicar el precio aplicable sin administrar listas ni consultar relaciones ajenas.

## Phase 6: US4 · Organizar el catálogo por actividad (P2)

**Objetivo** · Clasificar productos, conservar relaciones inactivas y completar la experiencia de campos personalizados de FR-007 a FR-009 y FR-022, independiente de la industria y de Terceros.

**Prueba independiente** · V6. Con la empresa de textiles, crear Telas, Lavable y Exterior. Asociar, buscar, renombrar y deshabilitar. Probar Ancho y Composición, añadir y retirar Duración en un servicio. Verificar que otras fichas conservan sus propios valores. No requiere listas ni archivos.

### Pruebas de US4

- [X] T073 [P] [US4] Especificar directorios, detalle, altas, cambios, estado, permisos y asociación parcial en `backend/tests/e2e/product-taxonomy.e2e-spec.ts`. Comprobar que una edición sin lectura de clasificación conserva los vínculos.
- [X] T074 [P] [US4] Probar en `backend/tests/integration/product-taxonomy.integration-spec.ts` aislamiento, nombres duplicados por clase, carrera entre asociación y deshabilitación, retirada permitida y restauración del estado sin pérdida. Intercambiar productos asociados manteniendo el mismo total. Verificar `IMPACT_CHANGED` sin escritura para categoría y etiqueta, y confirmar después de recargar.
- [X] T075 [P] [US4] Definir el recorrido V6 en `frontend/e2e/product-taxonomy-real.spec.ts` con filtros combinados, contador, limpieza, vuelta a la primera página, nombre de campo repetido y retirada del último valor. Verificar aviso, cancelación y segunda confirmación de deshabilitación tras cambiar los vínculos.
- [X] T075a [US4] Corrección de prerrequisito detectada por T075: aceptar el resultado mínimo `{id,version}` de guardado en `frontend/src/modules/inventory/products/api/products-api.ts` y consultar la ficha por GET antes de actualizar su caché. Probar el recorrido de campos contra backend real, sin implementar la interfaz de clasificación del bloque 10. Tarea complementaria a las 94 originales, incluida en el bloque 09.

### Implementación de US4

- [X] T076 [P] [US4] Crear `backend/src/contexts/inventory/modules/products/domain/product-category.entity.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/product-category.model.ts` conforme a [`product_category.id`](data-model.md#product_category), [`product_category.company_id`](data-model.md#product_category), [`product_category.name`](data-model.md#product_category), [`product_category.name_key`](data-model.md#product_category), [`product_category.status`](data-model.md#product_category), [`product_category.version`](data-model.md#product_category). Integrar la categoría opcional en `backend/src/contexts/inventory/modules/products/domain/product.entity.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/product.model.ts` para [`product.category_id`](data-model.md#product).
- [X] T077 [P] [US4] Crear `backend/src/contexts/inventory/modules/products/domain/product-label.entity.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/product-label.model.ts` para [`product_label.id`](data-model.md#product_label), [`product_label.company_id`](data-model.md#product_label), [`product_label.name`](data-model.md#product_label), [`product_label.name_key`](data-model.md#product_label), [`product_label.status`](data-model.md#product_label), [`product_label.version`](data-model.md#product_label). Representar el vínculo en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/models/product-label-link.model.ts` según [`product_label_link.company_id`](data-model.md#product_label_link), [`product_label_link.product_id`](data-model.md#product_label_link), [`product_label_link.label_id`](data-model.md#product_label_link).
- [X] T078 [US4] Crear `backend/src/contexts/inventory/infrastructure/persistence/migrations/1810100006000-CreateProductTaxonomy.ts`, añadir la categoría opcional a productos existentes y registrar las tres tablas y sus modelos en `backend/src/contexts/inventory/infrastructure/persistence/inventory.database.ts`. Verificar actualización desde el esquema previo y relaciones internas por empresa.
- [X] T079 [US4] Implementar mappers, proyecciones y repositorio en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/product-taxonomy.adapter.ts`. Coordinar altas, detalle, renombrado, conteo de impacto y estado reversible en `backend/src/contexts/inventory/modules/products/application/use-cases/manage-product-taxonomy.use-case.ts`. Verificar el indicador de impacto bajo bloqueo en ambas clasificaciones antes de deshabilitar.
- [X] T080 [US4] Extender `backend/src/contexts/inventory/modules/products/application/use-cases/save-product.use-case.ts`, `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/products.adapter.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/mappers/product.mapper.ts` con preservación por omisión, validación de asignaciones bajo bloqueo y retirada de vínculos previos. Filtrar con intersección sin multiplicar filas en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/out/typeorm/product-directory.adapter.ts`. Bloquear clasificaciones anteriores y nuevas y completar el impacto de producto incluyendo ambas clases de vínculos.
- [X] T081 [US4] Exponer categorías y etiquetas en `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/product-taxonomy.controller.ts`. Completar `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/dto/product-payload.dto.ts` y `backend/src/contexts/inventory/modules/products/infrastructure/adapters/in/http/products.controller.ts` con lecturas, filtros y escritura de vínculos según [HTTP](contracts/http.md#catálogo). Registrar proveedores en `backend/src/contexts/inventory/modules/products/products.module.ts`. Aplicar `impactToken` y `expectedImpactToken` en los contratos de detalle y deshabilitación de ambos directorios.
- [X] T082 [US4] Implementar `frontend/src/modules/inventory/products/api/product-taxonomy-api.ts` y `frontend/src/modules/inventory/products/views/product-taxonomy-view.tsx` con listado, detalle, panel de alta y edición y confirmación de estado. Integrar vistas en `frontend/src/pages/inventory/products-page.tsx` mediante `frontend/src/modules/inventory/products/index.ts` según [UI/UX H4](ui-ux.md). Conservar el indicador del impacto presentado y solicitar nueva confirmación tras conflicto.
- [X] T083 [US4] Integrar selectores, asociaciones inactivas y campos personalizados de T047 en `frontend/src/modules/inventory/products/components/product-form-sheet.tsx` y `frontend/src/modules/inventory/products/views/product-detail-view.tsx`. Preservar asociaciones sin permiso de modificación y ocultar campos vacíos al consultar.
- [X] T083a [US4] Corregir el prerrequisito visual detectado en T085: sustituir la clase inexistente `field` en el formulario común y el diálogo de filtros por Input y controles nativos con tokens existentes; envolver nombres largos de clasificación y presentar el selector de fotos en español. Verificar límites, foco y regresión de la ficha y la galería en los tres tamaños y ambos temas.
- [X] T084 [US4] Integrar categoría, etiqueta y contador de criterios de FR-022 en `frontend/src/modules/inventory/products/views/product-directory-view.tsx` y `frontend/src/modules/inventory/products/api/products-queries.ts`. Completar la validación de búsqueda en `frontend/src/app/router.tsx` y comprobar combinaciones con campos personalizados y marca.
- [X] T085 [US4] Ejecutar T073–T075 y V6. Documentar en `specs/004-gestionar-productos/evidence/us4-clasificacion.md` comparación visual, navegación, filtrado, errores y recuperación según [UI/UX H4](ui-ux.md), FR-007 a FR-009, FR-020 a FR-027 y SC-001, SC-005 y SC-006.

**Punto de control** · Las clasificaciones de Inventario operan de forma independiente de las de Terceros y el formulario sigue siendo general.

## Phase 7: Verificación conjunta y cierre

**Objetivo** · Validar la integración de US1–US4. Las mediciones y capturas se producen al implementar, no durante la generación de estas tareas.

- [X] T086 [P] Preparar en `backend/tests/integration/inventory-migrations.integration-spec.ts` la instalación limpia, actualización desde sedes y Terceros, reversión solo sobre fixtures desechables y reinstalación. Comparar modelos y migraciones con `specs/004-gestionar-productos/inventory.dbml` e índices parciales de [data-model.md](data-model.md).
- [X] T087 [P] Crear `backend/tests/architecture/inventory-openapi.spec.ts` para comprobar inventario de rutas, cuerpos, estados, errores, binarios y compatibilidad de los consumidores existentes con [HTTP](contracts/http.md). Documentar permisos, formatos y recuperación en `backend/src/contexts/inventory/docs/README.md`.
- [X] T088 [P] Implementar el conjunto sintético y las mediciones SC-002 en `frontend/e2e/fixtures/product-catalog.ts` y `frontend/e2e/product-performance-real.spec.ts` según [quickstart](quickstart.md). Automatizar el [protocolo de medición](quickstart.md#medición-de-sc-002) con 20 consultas por dispositivo, reloj desde la última entrada, primera página correcta y seleccionable sin esperar miniaturas y registro de fallos, duplicados y condiciones de ejecución.
- [X] T089 [P] Completar estados compartidos y regresiones en `frontend/src/shared/components/data-table.stories.tsx` y `frontend/src/shared/components/remote-data.stories.tsx`. Probar combinaciones de permisos, cambio de empresa, caducidad, paginación y enlaces directos de V7 en `frontend/e2e/inventory-access.spec.ts`.
- [X] T090 Verificar en el entorno de prueba la recepción multipart de extremo a extremo, incluida la capa de entrada, con los límites de [HTTP](contracts/http.md#ficha-y-fotos). Probar ambas representaciones, perfiles anteriores, reserva y barrido. Documentar límites efectivos, orden de despliegue y recuperación hacia delante en `specs/004-gestionar-productos/evidence/operacion.md`.
- [X] T091 Preparar la base de desarrollo con las migraciones y ejecutar `npm run openapi:export`. Revisar `backend/artifacts/openapi.json` antes de ejecutar `npm run verify` con T087. Después ejecutar integración con T086 y finalmente e2e de forma secuencial en la base de pruebas según [quickstart](quickstart.md). Registrar comandos, entorno y resultados en `specs/004-gestionar-productos/evidence/backend.md`.
- [X] T092 Ejecutar `pnpm check`, `pnpm build`, `pnpm build-storybook` y las dos suites Playwright de [quickstart](quickstart.md) incluyendo T088 y T089. Registrar descubrimiento de pruebas, V1–V7 y tiempos de SC-002 en `specs/004-gestionar-productos/evidence/frontend.md`. Si no se cumple la meta, medir consultas y corregir el cuello de botella antes de repetir.
- [ ] T093 Medir SC-001 y SC-003 con participantes según [quickstart](quickstart.md#5-integridad-rendimiento-y-evidencia). Verificar SC-004 y SC-005 con la matriz de precios, acceso y carreras. Registrar tiempos, aciertos, valoraciones agregadas, incidencias y pruebas pendientes en `specs/004-gestionar-productos/evidence/aceptacion.md`.
- [X] T094 Contrastar T034, T051, T072 y T085 con [UI/UX](ui-ux.md#evidencia-exigida-al-implementar). Repetir en el conjunto integrado los recorridos que hayan cambiado. Comparar Productos y Terceros con Kivo en escritorio, tableta y móvil, ambos temas, teclado, foco, tacto y textos largos. Consolidar capturas, diferencias justificadas, estado de SC-006 y pendientes por recorrido en `specs/004-gestionar-productos/evidence/revision-visual.md`.

## Dependencias y orden de ejecución

### Fases e historias

```mermaid
flowchart LR
  A["1 · Preparación"] --> B["2 · Fundamentos"]
  B --> C["3 · US1 Catálogo"]
  C --> D["4 · US2 Búsqueda y fotos"]
  C --> E["5 · US3 Precios"]
  D --> F["6 · US4 Clasificación"]
  D --> G["7 · Verificación"]
  E --> G
  F --> G
```

- T001 precede a T002–T004. Completar T005–T016 antes de US1. T034 es la primera entrega demostrable.
- El [plan](plan.md#secuencia-de-implementación-y-trazabilidad) adelanta los campos de H4 porque H2 busca por sus valores. T039, T042, T043, T046, T047 y T050 implementan esa parte en el primer recorrido que la necesita. US4 reutiliza ese trabajo y completa la clasificación. No hay dependencia circular.
- US3 puede empezar tras US1 con datos de T004. T056 aporta el contrato de clientes antes de T062. US3 no requiere datos de US2 ni de US4. Si se adelanta, serializar el registro de migraciones y proveedores, las exportaciones del módulo y la composición de la ficha.
- US4 requiere US1 y el soporte de campos de US2. Puede prepararse sin precios, manteniendo la integración en orden. Ejecutar T086–T094 cuando todos los recorridos estén integrados.
- Dentro de cada fase, seguir la numeración salvo los grupos simultáneos indicados. Completar cada grupo antes de consumir sus resultados. Las tareas de pruebas paralelas autorizan escribir archivos distintos. Ejecutar en serie las suites que compartan base o fixtures.

### Ejemplos de trabajo paralelo

| Fase | Tras completar | Tareas simultáneas con archivos distintos |
| --- | --- | --- |
| Preparación | T001 | T002–T004, diagrama, referencia visual y fixtures |
| Fundamentos | T004 y después T009 | T005–T007 para las pruebas iniciales. T010–T013 para acceso, recibo, valores y permisos de UI |
| US1 | T016 y después T027 | T017–T020 para los casos independientes. T028–T030 para dinero, consultas y aviso de sede |
| US2 | T034, después T038 y T046 | T035–T038 para pruebas. T039–T041 para campos, imágenes y WebP. T047–T049 para editores y cliente HTTP |
| US3 | T034, después T055 y T065 | T052–T055 para pruebas. T056–T059 para Terceros y modelos. T066–T069 para cliente y componentes controlados que reciben datos y acciones por propiedades |
| US4 | Soporte de campos y después T075 | T073–T075 para pruebas. T076 y T077 para categoría y etiquetas |
| Cierre | T034, T051, T072 y T085 | T086–T089 para preparar los controles de esquema, API, rendimiento y acceso |

## Estrategia de implementación

### MVP primero

Completar T001–T034 y demostrar creación, edición, deshabilitación, búsqueda básica y retorno en una empresa. Este corte sirve para validar el catálogo temprano. La entrega completa de Inventario > Productos incluye las cuatro historias y la fase de verificación.

### Entrega incremental

Después de US1, validar identificación con fotos y campos, consulta de precios y organización del catálogo en sus respectivos puntos de control. Usar siempre los datos independientes indicados por historia. Ante cambios compartidos volver a comprobar los recorridos afectados antes del cierre.

### Condiciones de cierre

No marcar una tarea de evidencia como realizada sin registrar el resultado real. Toda captura debe identificar recorrido, estado, datos sintéticos, viewport, tema y comparación. Un control no ejecutado permanece pendiente. La [guía de validación](quickstart.md) detalla comandos, muestras y objetivos. Las funciones contables, movimientos, catálogos sectoriales y descuentos no forman parte de esta entrega.

## Evolución de la 004

La evidencia de los bloques 12 a 18 está en [evolución de la 004](evidence/evolucion-004.md). Los requisitos FR-028 a FR-030 amplían H1, H2 y H4. La aceptación con participantes sigue en T093.

### Bloque 12

- [X] T095 Actualizar requisitos y criterios.
- [X] T096 Revisar modelo y diagrama.
- [X] T097 Actualizar contratos HTTP y acceso.
- [X] T098 Definir interfaz y recorridos.
- [X] T099 Actualizar plan y pruebas.
- [X] T100 Validar trazabilidad y registrar bloques.

### Bloque 13

- [X] T101 Probar migración con registros.
- [X] T102 Añadir contador.
- [X] T103 Numerar fichas.
- [X] T104 Migrar raíces.
- [X] T105 Crear índices de expresión.
- [X] T106 Retirar claves normalizadas.
- [X] T107 Verificar esquema.

### Bloque 14

- [X] T108 Probar altas y reintentos.
- [X] T109 Asignar código transaccional.
- [X] T110 Admitir duplicados.
- [X] T111 Adaptar mappers.
- [X] T112 Exponer código.
- [X] T113 Priorizar búsquedas.
- [X] T114 Verificar concurrencia.

### Bloque 15

- [X] T115 Probar restricciones del árbol.
- [X] T116 Validar padres.
- [X] T117 Implementar cambios de rama.
- [X] T118 Serializar asignaciones.
- [X] T119 Calcular impacto.
- [X] T120 Exponer árbol.
- [X] T121 Filtrar descendientes.
- [X] T122 Verificar permisos.

### Bloque 16

- [X] T123 Probar identificación.
- [X] T124 Actualizar tipos.
- [X] T125 Mostrar código en listado.
- [X] T126 Actualizar ficha y edición.
- [X] T127 Adaptar selectores de precios.
- [X] T128 Verificar móvil.

### Bloque 17

- [X] T129 Probar árbol.
- [X] T130 Consultar jerarquía.
- [X] T131 Implementar expansión y búsqueda.
- [X] T132 Gestionar padres.
- [X] T133 Mostrar impacto.
- [X] T134 Actualizar selectores y filtros.
- [X] T135 Verificar rutas.

### Bloque 18

- [X] T136 Verificar backend y OpenAPI.
- [X] T137 Verificar frontend y Storybook.
- [X] T138 Ejecutar recorridos.
- [X] T139 Medir SC-002.
- [X] T140 Revisar Kivo y accesibilidad.
- [X] T141 Registrar evidencias.
- [X] T142 Actualizar continuidad.
