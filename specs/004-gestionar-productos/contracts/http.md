# Contrato HTTP propuesto · Inventario

[Acceso](access.md) · [Modelo](../data-model.md) · [Convenciones del backend](../../../backend/docs/http.md)

## Convenciones

- Base `/api/v1/companies/{companyId}`. Sesión Bearer vigente. Los identificadores son UUID. Los nombres de propiedades son camelCase, los códigos de error son estables y los mensajes públicos se redactan en español. No se modifica ninguna operación vigente.
- Éxito JSON `{statusCode,code,message,data,meta:{requestId,timestamp}}`. Error `{statusCode,code,message,details?,meta}`, sin datos sensibles. Validaciones con `field,rule,message`, incluida la posición de imagen si aplica. Usar los decoradores de éxito y error de la plataforma. Respuestas de fotos binarias sin envoltura. Errores, archivos y precios por cliente con `Cache-Control: no-store`.
- 200 para lecturas, consultas POST y cambios, 201 para altas. Cada mutación incluye `operationId` UUID en el cuerpo o en los metadatos multipart. Respuesta mínima `data={id,version}` del titular actualizado. Repetición exacta autorizada devuelve el mismo resultado y estado HTTP. Si ya cambió la versión tras confirmar, refrescar la ficha por GET. Ver [control de concurrencia](../data-model.md#estado-y-cambios-simultáneos).
- Cada cambio salvo el alta de un recurso incluye `expectedVersion` entero del titular. El primer vínculo de un cliente lleva versión 0. El POST de estado incluye `operationId,expectedVersion,status` con `active` o `disabled` explícito y, solo al deshabilitar, `expectedImpactToken` obligatorio.
- Dinero en COP como string decimal sin signos ni separadores de miles, 1–12 dígitos enteros y 0–2 decimales con punto. Salida canónica con dos decimales. `null` representa ausencia. Fechas civiles ISO `YYYY-MM-DD`, instantes ISO UTC. Validar tipos, rangos y propiedades permitidas antes de proceder.
- Directorios GET con `q` opcional (hasta 200 caracteres), `status=active|disabled|all` por defecto activo, `page` desde 1 y `pageSize` 10, 25, 50 o 100, por defecto 25. Devolver `{items,page,pageSize,total}`. Página fuera de rango devuelve página solicitada vacía y total real. Orden fijo de la [especificación](../spec.md), sin orden local sobre una sola página. Los hijos paginados usan el mismo formato, incluyendo vínculos inactivos por defecto.

### Confirmaciones y conflictos

El GET de detalle de productos, categorías, etiquetas y listas devuelve `impactToken` opaco junto a la versión y los totales permitidos para quien pueda deshabilitar. Enviar el valor presentado como `expectedImpactToken`, incluso con cero vínculos. En la misma transacción comprobar [impacto y bloqueos](../data-model.md#impacto-de-deshabilitar). Un cambio de vínculos con la misma versión devuelve 409 `IMPACT_CHANGED`. Cualquier versión u origen obsoleto devuelve 409 `STALE_VERSION`. Si falta un dato obligatorio o un par id/versión es incoherente, devolver 400.

Tras un conflicto, no aplicar efectos parciales ni reintentar automáticamente. Recargar los datos autorizados, mostrar la diferencia disponible y pedir otra confirmación con valores actuales y nuevo `operationId`. Conservar el mismo identificador y propuesta si solo se desconoce el resultado del envío original. Revalidar autorización y consultar el recibo antes de rechazar por versión o impacto.

## Catálogo

| Método y ruta relativa | Contrato de datos |
| --- | --- |
| GET `/product-units` | `{items:[{code,name}]}`, catálogo completo y fijo. |
| GET `/products` | Filtros adicionales `kind,categoryId,labelId,brand`. Combinar por intersección. Cada fila devuelve id, code, versión, estado, nombre, referencia, marca, tipo, ubicación, unidad, base, id de foto principal y `matches` con campos coincidentes, nombre y valor si es personalizado. |
| GET `/products/{id}` | Ficha con datos de entrada, id, status, version, updatedAt, updatedBy, clasificación con nombre y estado, imágenes en orden `{id,position,isPrimary}` y resumen de impacto permitido. |
| POST `/products`, PATCH `/products/{id}` | Multipart del producto completo, incluidos textos, campos y manifiesto de fotos. Omitir tipo y unidad al editar. Cambiarlos es inválido. |
| POST `/products/{id}/status` | Cambiar estado conservando asociaciones. |
| GET `/products/{id}/images/{imageId}?size=thumbnail` | Elegir `size=thumbnail` o `size=full`. Verificar relación con el producto y devolver JPEG privado. Nunca una clave de Garage. |
| GET/POST `/product-categories`, GET/POST `/product-labels` | Directorio o creación por nombre. Para categorías admitir parentId. Cada recurso devuelve id, name, status y version. |
| GET/PATCH `/{collection}/{id}`, POST `/{collection}/{id}/status` | Detalle con número de productos vinculados, renombrar, mover categorías o cambiar estado. `collection` representa exclusivamente `product-categories` o `product-labels`. |

### Ficha y fotos

Una parte `payload` con JSON y hasta cinco partes repetibles `images` en el orden de selección. Ejemplo de creación, con un archivo en la posición cero.

```json
{
  "operationId": "80e538ae-13c6-4b92-8f13-793d6889b811",
  "kind": "article",
  "name": "Botella térmica",
  "unitCode": "UN",
  "reference": "BT-02",
  "barcode": "00127",
  "description": null,
  "brand": null,
  "manufacturer": null,
  "location": "Pasillo B / arriba",
  "basePrice": null,
  "categoryId": null,
  "labelIds": [],
  "fields": [{"name": "Capacidad", "value": "750 ml"}],
  "images": [{"uploadIndex": 0, "isPrimary": true}]
}
```

Los opcionales omitidos en creación quedan vacíos. En edición, exigir valores completos de las secciones editables, usando `null` para limpiar textos opcionales o la base y `[]` para retirar colecciones. Si solo se omiten `categoryId` y `labelIds` juntos en edición se conserva la clasificación. La identidad del producto se toma de la ruta. Un elemento de `images` indica exactamente `id` ya vinculado o `uploadIndex` entero desde 0. Una imagen previa omitida se retira. Cada entrada y cada archivo se usan una vez. No admitir varios principales ni más de cinco elementos finales. Si falta la selección, aplicar FR-013. No permitir reordenar la antigüedad de las fotos existentes.

Para esta ruta, validar antes de preparar los archivos. Solo JPEG, PNG o WebP estáticos. Máximos inclusivos por imagen de 5 000 000 bytes y 25 000 000 de píxeles originales. Admitir hasta 5 archivos, una parte JSON de hasta 256 KiB y 26 000 000 bytes totales de solicitud incluido multipart. Comprobar el límite tanto con longitud declarada como durante recepción. Verificar la capacidad del proxy. No relajar límites globales. Preparar ambas representaciones según [ciclo de fotos](../data-model.md#ciclo-de-fotos). Un archivo rechazado invalida el envío completo, con su posición y motivo. Probar el máximo exacto y el primer exceso por separado. Devolver 413 por bytes y 422 por exceso de píxeles, animación, formato o decodificación.

## Listas y clientes

| Método y ruta relativa | Contrato de datos |
| --- | --- |
| GET/POST `/price-lists` | Listar o crear con `name,validFrom?,validTo?`. Devuelve estado explícito y vigencia derivada (`disabled`, `future`, `current` o `expired`). Una lista puede crearse vacía. |
| GET/PATCH `/price-lists/{id}`, POST `/price-lists/{id}/status` | Consultar, editar nombre y fechas anulables o cambiar estado. Detalle con versión, último actor, instante y conteos autorizados. |
| GET `/price-lists/{id}/items` | Página de productos con id, code, nombre, estado, unidad e importe fijo. Incluir `basePrice` anulable, `productVersion` por producto y versión de la lista. |
| PUT `/price-lists/{id}/items` | `{operationId,expectedVersion,changes:[{productId,amount,expectedProductVersion?}]}`, 1–100 productos distintos por guardado. Valor decimal inserta o cambia. `null` retira la fila y exige `expectedProductVersion` de la vista previa. Omitir ese campo en los demás cambios. Si cambia la versión del producto retirado o de la lista, rechazar todo el lote con 409 `STALE_VERSION`. Productos omitidos se conservan. Validar todo antes de confirmar. Devuelve id y versión de la lista. |
| GET `/price-lists/{id}/customers` | Página de vínculos con tercero, nombre, elegibilidad, versión del vínculo y versión de lista. Proyectar datos personales solo con acceso. |
| POST `/product-customers/search` | Consulta de solo lectura con `{purpose,q,page,pageSize}`. El propósito `assign` o `quote` aplica la [matriz](access.md). Buscar nombre o documento en Terceros. El documento no se escribe en la URL. |
| GET `/product-customers/{customerId}/price-list` | Retornar `customerId,version,priceList`. El objeto de lista incluye id, nombre, versión y vigencia o es nulo. Versión 0 si nunca se asignó. |
| PUT `/product-customers/{customerId}/price-list` | `{operationId,expectedVersion,previousListId,expectedPreviousListVersion,priceListId,expectedListVersion}`. `expectedVersion` corresponde al vínculo. Enviar ambos pares id y versión, con ambos valores nulos para el origen al asignar o el destino al retirar. Al sustituir, ambos pares son obligatorios y distintos en id. Devolver id de cliente y versión actualizada del vínculo. |
| POST `/products/{id}/price-query` | Consulta sin escritura, cuerpo `{customerId?,date?}`. Omitir el cliente expresa consulta anónima. No necesita `operationId`. |

En la consulta comercial se usa la hora del servidor para determinar el día de negocio si se omite la fecha. Los cambios en cabecera, tarifas y asociación son acciones independientes con confirmaciones separadas. Nunca exponer un único botón para guardar varias acciones de forma parcial. Las fechas futuras y vencidas permiten asignar si la lista está habilitada.

- Para asignar o sustituir, leer el vínculo y su lista anterior por GET de cliente y obtener el id, nombre, versión y vigencia del destino por GET de detalle de lista. Presentar ambas listas si procede, con aviso de destino futuro o vencido. Bajo bloqueo validar el origen, el vínculo y todas las versiones de lista presentadas, incluso si el cambio fue solo de tarifas. Invalidar las vistas de las listas afectadas tras el éxito.
- Para retirar una tarifa, identificar producto y lista y mostrar su base exacta en COP, incluido cero, o «Sin precio definido» si la base es nula. Confirmar explícitamente la retirada antes de guardar el lote.
- Para desvincular al cliente, mostrar cliente y lista de origen. Advertir que cada producto volverá a su propia base o quedará sin precio si carece de ella. No enumerar el catálogo ni exponer precios a quien solo gestiona vínculos. Cancelar cualquiera de las confirmaciones deja el vínculo o la tarifa intactos.

## Consulta comercial

El servidor resuelve el precio en la fecha indicada o en el día actual de Bogotá. Devolver `productId,customerId,date,unitCode,currency,amount,source,reason,priceList`. `currency=COP`. `priceList` contiene id y nombre solo si se aplicó la tarifa. No reproducir el directorio de listas. Aplicar en orden.

| Caso | Resultado |
| --- | --- |
| Sin autorización, producto inaccesible o dependencia caída | 401, 403, 404 o 503, sin precio ni origen comercial. |
| Producto inactivo o cliente propio inelegible | 422 `PRODUCT_DISABLED` o `CUSTOMER_INELIGIBLE`. |
| Cliente con lista aplicable y tarifa | 200 `source=list`, `reason=LIST_RATE`, importe fijo incluso `"0.00"`. |
| Sin tarifa aplicable, con base | 200 `source=base`, importe exacto e indicación del motivo. |
| Sin tarifa aplicable ni base | 200 `source=none`, `amount=null`, mismo motivo y «Sin precio definido». |

Motivos de ausencia de tarifa en orden de evaluación: `NO_CUSTOMER`, `NO_ASSIGNMENT`, `LIST_DISABLED`, `LIST_FUTURE`, `LIST_EXPIRED` y `NO_RATE`. El frontend conserva el mensaje de vigencia de FR-019. Cambiar cliente, producto o fecha invalida el resultado anterior.

## Errores y compatibilidad

400 para DTO, fecha o partes mal formadas. 409 para `PRODUCT_REFERENCE_CONFLICT`, `PRODUCT_BARCODE_CONFLICT`, `PRODUCT_NAME_CONFLICT`, `NAME_CONFLICT`, `STALE_VERSION`, `IMPACT_CHANGED` u `OPERATION_CONFLICT`. 413 para exceso de tamaño. 422 para reglas semánticas como período invertido, unidad inválida, asociación inhabilitada, tarifa duplicada o imagen no decodificable. Indicar el campo concreto. 500 genérico ante fallo inesperado. 503 para dependencias temporalmente indisponibles. Usar mensajes de catálogo sin filtrar excepciones.

Documentar en Swagger ejemplos de base ausente, cero, imagen rechazada y conflicto. Contrastar contratos del frontend con la exportación OpenAPI y probar que se conservan las envolturas vigentes de Identity, Organizaciones y Terceros.

## Evolución de la 004

GET `/product-categories/tree` devuelve `data.items` con todas las categorías autorizadas, incluidas las inactivas. Lista, árbol y detalle de categoría incluyen `parentId`, `path`, `hasChildren` y `hasProducts`. El árbol y las listas de categorías y etiquetas incluyen `productCount` con el mismo valor que el detalle: productos de cualquier estado y, en categorías, de toda la rama. Sin `products.read` se omiten `hasProducts` y `productCount`. PATCH omite el padre para conservarlo o envía null para mover a raíz. El detalle incluye `descendantCount` y `productCount` de la rama. La confirmación valida la rama y los vínculos. En productos `categoryId` incluye descendientes. `code` es una cadena de solo lectura en consultas. Los campos históricos `nameKey`, `referenceKey` y `barcodeKey` quedan obsoletos y se calculan al responder.
