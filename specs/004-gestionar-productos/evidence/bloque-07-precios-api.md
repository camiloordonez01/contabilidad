# Bloque 07 · Operación y API de precios

Fecha: 2026-12-30. Alcance: T061–T065. Cierre de los avances parciales registrados en los chats anteriores.

## Implementación

- T061: adaptadores separados de listas, vínculos de cliente y consulta; mapper de lista separado de productos; páginas acotadas de tarifas y clientes. La página de tarifas devuelve base exacta, versión de producto y versión de lista. Las consultas comerciales usan una transacción `REPEATABLE READ` para producto, vínculo, lista y tarifa. Las versiones de productos del lote se leen por lote y se bloquean antes de las listas.
- T062: conexión al contrato público de Terceros con actor obtenido de Identity, permisos por propósito, lectura individual y por lote, elegibilidad y traducción de fallos de dependencia. Asignaciones, sustituciones y retiros comprueban vínculo, origen y destino bajo bloqueos ordenados. El recibo de escritura se persiste en la misma transacción; no quedan recibos en memoria.
- T063: casos de uso para alta, consulta, edición, estado y tarifas por lote. Se validan fechas, duplicados, importes COP exactos, versiones y retiro de tarifas. La deshabilitación compara el token de impacto; el impacto de producto incluye las listas vinculadas y el de lista incluye productos y clientes. Los cambios son completos o revierten.
- T064: resolución por tarifa, base o ausencia de precio; cero se conserva. Se aplica el reloj de negocio Bogotá, límites inclusivos y valores actuales aunque la fecha consultada sea anterior. Producto deshabilitado y cliente inelegible devuelven errores de negocio. Un fallo de Terceros o persistencia impide confirmar un importe.
- T065: rutas de listas, tarifas, clientes y consulta conectadas en el módulo; DTO con validación y metadatos Swagger; respuestas privadas `no-store`, errores específicos y permisos diferenciados. Se usa el envoltorio HTTP del proyecto una sola vez.

## Contrato de confirmación

| Acción | Confirmación requerida | Resultado ante discrepancia |
| --- | --- | --- |
| Editar cabecera o tarifas | `expectedVersion` de lista | 409 `STALE_VERSION`, sin cambios |
| Retirar tarifa | Versión de lista y `expectedProductVersion` mostrado | 409 `STALE_VERSION`, rollback del lote |
| Deshabilitar lista o producto | Versión y `expectedImpactToken` de la vista previa | 409 `IMPACT_CHANGED` si cambiaron relaciones |
| Asignar o sustituir | Versión de vínculo y pares id/versión explícitos de origen y destino | 409 `STALE_VERSION` si la propuesta quedó obsoleta |
| Retirar asociación | Destino y su versión nulos; versión de vínculo y par de origen | Conserva una fila con lista nula y versión incrementada |
| Repetir un éxito | Mismo actor, `operationId` y propuesta autorizada | Recupera el recibo; propuesta distinta: 409 `OPERATION_CONFLICT` |

Primera asignación: versión 0 y origen nulo. Los pares incompletos o incoherentes producen 400. La tarifa es un decimal fijo, no un descuento ni un cálculo con coma flotante.

## Entorno y controles

PostgreSQL y Garage de pruebas del compose local, con `TEST_DATABASE_URL` apuntando exclusivamente a `contabilidad_test`; el harness crea su propia base aislada con sufijo `_test`. La clave del contenedor de test se proporcionó solo mediante variables del proceso. No se utilizó `DATABASE_URL`.

El checklist `requirements.md` tiene 16/16 ítems completos. No hay `.specify/extensions.yml`, por lo que no hay hooks anteriores o posteriores que ejecutar. Se verificaron los archivos de exclusión de Git, Docker y Prettier.

El control general encontró formato pendiente en 26 archivos de bloques anteriores. Se aplicó Prettier conservando su comportamiento y contenido funcional; el registro es `bloque-07-format-prior.log`.

## Pruebas y evidencia

- `bloque-07-integration.log`: 5 suites, 41 pruebas verdes. Incluye las 10 pruebas de carreras y atomicidad de T054, más regresión de catálogo, recibos, directorio y esquema.
- `bloque-07-http.log`: 2 suites, 27 pruebas verdes; contratos HTTP de T053 (26) y regresión de productos (1).
- `bloque-07-verify.log`: PASS con código 0. Tipos, lint y formato; 61 suites/535 pruebas unitarias; 8 suites/68 pruebas de arquitectura; compilación Nest y de herramientas. Las advertencias de VM experimental y registro de data source no impidieron el control.

La matriz comercial de T052 incluye 34 casos unitarios. La aceptación HTTP comprueba cero, tarifas exactas, base nula, propósito, permisos renovados, aislamiento por empresa, fechas inválidas y 503 sin precio. Las carreras intercalan cambios reales de origen, destino y base antes de confirmar; verifican conflicto, renovación y repetición del éxito.

## Límite de este bloque

No se implementaron pantallas de precios ni se inició T066–T072. La evidencia visual y de interacción de H3/T055 corresponde al bloque 08 y sigue pendiente. Este cierre acredita el backend/API del bloque 07, no la conformidad visual de la feature completa.
