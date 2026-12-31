# Modelo de datos · Inventario > Productos

[Fuente DBML](inventory.dbml) · [Abrir diagrama SVG](inventory.svg) · [Contratos](contracts/http.md) · [Decisiones](research.md)

![Tablas de Inventario y claves externas internas](inventory.svg)

Importar el archivo completo en un lector DBML v2 con soporte de `checks`. Las once tablas pertenecen al esquema `inventory`. Las nueve relaciones físicas están representadas con `Ref`. Los índices parciales se señalan con notas y se detallan aquí. El SQL exportado desde el diagrama no sustituye las migraciones.

## Identidad, propiedad y límites

- UUID para fichas y recursos independientes. Cada padre referenciado dentro de la empresa expone `UNIQUE(company_id,id)`. Las FK compuestas impiden enlazar empresas. Solo la unidad de medida es global. No hay sede, bodega, cantidad, cuenta ni saldo en una ficha.
- `company_id` identifica a `organizations.organizations.id`. `updated_by` y `actor_id` identifican a `identity.users.id` del actor verificado. `third_party_id` corresponde a `third_parties.third_party.id`. Son referencias lógicas, sin FK, consultas entre esquemas ni réplicas de documentos. Consultar [contrato de integración](contracts/access.md).
- Cada producto o lista guarda último actor e instante UTC, también al cambiar hijos. `version` inicia en 1 y avanza una vez por cambio confirmado. La versión de una asociación inexistente es 0. No exponer claves de almacenamiento ni huellas.
- Propuesta de límites técnicos para validación simétrica. Longitudes de texto corto en el DBML, descripción hasta 4 000 caracteres, 50 campos por ficha, valor de hasta 500 caracteres y 50 etiquetas distintas. Contar puntos de código, recortar bordes, rechazar exceso sin truncar. El formulario debe avisar antes de enviar. Confirmar estos límites con las pruebas de uso.

## Catálogo · H1, H2 y H4

| Entidad | Reglas y transiciones |
| --- | --- |
| `unit_of_measure` | Semilla cerrada de Inventario. Propuesta inicial UN unidad, PAR par, CJ caja, PAQ paquete, G gramo, KG kilogramo, ML mililitro, L litro, CM centímetro, M metro, M2 metro cuadrado, M3 metro cúbico, MIN minuto, H hora y DIA día. Solo consulta. Sin conversiones. |
| `product` | Nombre, tipo y unidad obligatorios. Tipo `article` o `service` y unidad inmutables. Referencia y código opcionales, descripción, marca, fabricante, ubicación y categoría opcionales. Precio base anulable. Activo al crear. Una presentación por ficha. |
| `product_category`, `product_label` | Nombre único entre hermanos para categorías y por empresa para etiquetas. Una categoría opcional en producto. Etiquetas distintas por `product_label_link`. Renombrar mantiene el identificador. |
| `product_field` | Par obligatorio nombre–valor si se agrega. Nombre único por ficha. El valor sigue siendo texto, incluso si parece cantidad o código. Alta, corrección y retiro en el guardado del producto. |
| `product_image` | 0–5 filas. Cada una conserva posición, principal y claves privadas de dos representaciones JPEG. El identificador no cambia al elegir principal. |
| `write_receipt` | Una escritura confirmada por empresa, actor y UUID de operación. No es un historial de precios. |

### Unicidad y recuperación del producto

Los índices de expresión usan `inventory.catalog_key` con NFC, recorte exterior y minúsculas. Se conservan tildes, ceros, signos y espacios interiores. Referencia y código de barras vacíos pasan a NULL. Los nombres y referencias de productos admiten duplicados. El código de barras informado es único por empresa. Los nombres de etiquetas y listas son únicos por empresa, los de campos por ficha y los de categorías entre hermanos, con índices separados para raíces e hijas.

El código entero de producto es único por empresa. `product_code_counter` guarda el último valor confirmado. Incrementar en la transacción tras verificar el recibo. Las categorías guardan `parent_id` con FK compuesta por empresa y `path` con la ruta completa. Serializar cambios de árbol y asignaciones por empresa.

| Índice | Tabla y columnas | Predicado |
| --- | --- | --- |
| `uq_product_primary_image` | product_image (company_id, product_id) | `is_primary` |

Ninguna regla de unicidad depende de estado o tipo. Incluir estas definiciones en la comprobación de esquema y probar violaciones directas en PostgreSQL. Mapear por nombre de restricción conocido.

La búsqueda parcial pliega mayúsculas y tildes **solo en la consulta**, con una función local al esquema que normaliza los mismos caracteres en texto y patrón (incluir vocales acentuadas y diéresis, conservar ñ). Escapar comodines. Filtrar siempre por empresa, usar EXISTS para etiquetas y campos, proyectar las coincidencias personalizadas sin multiplicar filas. Orden por código exacto, exactitud de referencia o código de barras, nombre normalizado, referencia con nulos al final y código numérico. Contar antes de paginar. Resolver textos y miniaturas de la página por lote.

## Precios y asociación · H3

- `price_list`. Nombre único por empresa incluso deshabilitada. `active ↔ disabled` es explícito. Evaluar primero deshabilitada, luego futura si fecha < inicio, vencida si fecha > fin, vigente en el resto. Límites opcionales inclusivos, se permite un solo día. No persistir una vigencia derivada.
- `price_list_item`. Una fila por empresa, lista y producto. Retirarla elimina únicamente esa tarifa. Su importe es manual, obligatorio, independiente de la base y de otras listas. Un importe cero representa un precio real.
- `customer_price_list`. Una fila por empresa y cliente, con lista opcional. Al reemplazar cambiar el destino de la misma fila. Al desvincular mantener versión e id de tercero con lista NULL. Esto detecta el ciclo asignar–retirar incluso si el destino vuelve a estar vacío. Al inhabilitar cliente o quitar clasificación conservar el vínculo suspendido. Reactivar vuelve a evaluar la elegibilidad.
- Importes `numeric(14,2)`, cadenas decimales en dominio y HTTP. Validar escala antes de asignar al tipo SQL para evitar redondeo implícito. Base NULL, tarifa ausente y error operativo tienen significados distintos. La fecha consultada evalúa los valores actuales. Ver [tabla de decisión](contracts/http.md#consulta-comercial).

### Estado y cambios simultáneos

1. Productos, categorías, etiquetas y listas se crean activos y admiten deshabilitar y reactivar. Sin borrado físico de esos cuatro recursos. Mostrar relaciones existentes aunque estén inactivas. Permitir retirar vínculos previos. Rechazar nuevas asociaciones a recursos deshabilitados. La edición de datos propios no reactiva.
2. El adaptador transaccional del módulo usa `TransactionRunner` y READ COMMITTED. Orden común de bloqueos para filas afectadas, dentro de cada grupo por UUID ascendente, primero clasificaciones, producto, listas y finalmente asignación. Si se requiere una lista previa, leer su id, bloquear ambas en orden y volver a comprobar la asignación. Para filas aún ausentes resolver carreras con unicidad y versión, sin sobrescribir al ganador. Toda alta, sustitución o retirada de un vínculo debe bloquear también a los titulares de origen y destino afectados, incluidas las clasificaciones previas. Si la relación leída antes de bloquear ya cambió, abortar con conflicto.
3. Revalidar acceso y referencias antes de confirmar. Comparar versiones bajo bloqueo. Una discrepancia revierte el conjunto y devuelve 409. El alta o edición completa incluye campos, etiquetas e imágenes. Cambiar tarifas avanza la lista. Para retirar una tarifa comprobar además la versión del producto cuya base se mostró. Para asignar, sustituir o desvincular comparar la versión del vínculo, su origen y la versión de cada lista no nula de la propuesta, antes de actualizar. Avanzar una vez la asociación y cada lista afectada con su último actor y fecha. Si el vínculo no existe y otra transacción lo inserta, la unicidad provoca el mismo conflicto. Una lectura comercial obtiene producto, vínculo, lista y tarifa en una sola consulta de Inventario tras validar al cliente en Terceros.
4. El UUID de operación se crea una vez por intención. Serializar reintentos de la misma clave mediante bloqueo transaccional específico de esa clave. Buscar primero el recibo tras verificar autorización. Igual operación, recurso y huella del contenido normalizado, incluidas todas las versiones esperadas, el indicador de impacto cuando proceda y los bytes de fotos en orden, devuelven el mismo identificador y versión sin nuevo efecto. Distinto contenido devuelve 409. Registrar recibo en la misma transacción al confirmar. Conservarlo mientras exista la empresa, sin cuerpo, fotos ni datos de cliente adicionales. En fallo previo al commit no hay recibo. Ante resultado incierto, resolver con la misma clave bajo el mismo bloqueo. Nunca repetir con un UUID nuevo automáticamente.
5. Sin transacción distribuida. Si cambia el contacto tras la última lectura autorizada, la siguiente consulta lo vuelve a evaluar. Si la verificación está indisponible, cancelar la escritura o consulta dependiente. Los fallos de otras empresas no exponen su existencia.

### Impacto de deshabilitar

El detalle y la vista previa leen en una misma instantánea la versión del titular, los totales autorizados y el conjunto de vínculos afectados que se conservan al deshabilitar. Incluir relaciones inactivas ya existentes. El conjunto se determina en Inventario sin consultar datos personales de otros contextos.

| Titular | Relaciones que intervienen en la comparación |
| --- | --- |
| Producto | Categoría, etiquetas y listas que tengan una tarifa para ese producto. |
| Categoría | Descendientes con su versión y productos de toda la rama con su categoría. |
| Etiqueta | Productos asociados a esa clasificación. |
| Lista | Productos con tarifa y clientes cuyo vínculo apunta a la lista. |

Calcular `impactToken` como huella opaca del alcance autorizado, la empresa, el tipo e id del titular y los pares ordenados de tipo e id de relación. No persistir una columna nueva. No devolver los identificadores usados en la huella ni totales sin permiso. El indicador no concede acceso. Al deshabilitar, bloquear al titular y en una lectura posterior bajo ese bloqueo verificar la versión y recalcular la huella. Las modificaciones del conjunto se coordinan mediante el bloqueo del titular y, para categorías, el bloqueo de la jerarquía por empresa. A igualdad de versión, un conjunto diferente devuelve 409 `IMPACT_CHANGED` incluso si el total coincide. Una versión distinta devuelve 409 `STALE_VERSION`. En ambos casos no escribir ni generar recibo y exigir revisión nueva. Aplicar la recuperación de recibos antes de comparar para no rechazar la repetición de un éxito previo.

## Ciclo de fotos

Preparar antes de tomar bloqueos largos. Mantener las dos claves como texto opaco con extensión. Reservar `inventory/products/images/` y `inventory/products/thumbs/`. Reprocesar sin metadatos, orientando y ajustando sin recorte ni ampliación a 2 048 y 240 px de lado mayor respectivamente. Aceptar solo JPEG, PNG o WebP estáticos con un máximo inclusivo de 5 000 000 bytes y 25 000 000 de píxeles por archivo. Validar dimensiones originales antes de redimensionar y aplicar el límite también al decodificar. Rechazar animaciones y fuentes corruptas por archivo. Los límites internos propuestos de salida y lectura, 8 MB y 512 kB respectivamente, se aplican a las representaciones procesadas.

Bajo bloqueo del producto, validar que los identificadores conservados le pertenecen. Retirar los ausentes, compactar posiciones en orden ascendente y añadir nuevas fotos al final. Desmarcar la principal anterior antes de marcar la nueva. Si no se eligió otra, conservar la anterior o elegir la primera restante. Exigir exactamente una principal al quedar imágenes, comprobada en el agregado antes del commit. El índice parcial garantiza como máximo una.

Liberar cada reserva en `finally`. Solo ante rollback confirmado compensar objetos nuevos propios que no estén referenciados. Un reintento que encuentre recibo descarta las preparaciones redundantes con el mismo cuidado. Mantener objetos antiguos e inciertos hasta el barrido por perfil. Volver a comprobar referencias, antigüedad y reservas antes de `removeOrphan` según [Storage](../../backend/src/platform/storage/README.md). Nunca borrar por edad como único criterio.

## Evolución

La migración `1810100007000-EvolveProductCatalog` agrega el contador, las rutas y los índices de expresión. Con las escrituras detenidas, respaldar y comparar los recuentos de productos, categorías y vínculos. Verificar que el último valor de cada empresa coincide con el máximo código asignado. Los recibos de alta ordenan la numeración y los registros sin recibo se ordenan por UUID al final. La reversión automática exige un catálogo sin productos ni ramas. Para datos en uso, recuperar hacia delante o restaurar el respaldo.

Registrar esquema, pool, modelos y migraciones de Inventario en la composición y CLI. Sembrar unidades sin datos de empresas. Añadir permisos en una migración separada de Identity. Probar instalación vacía, actualización con Terceros y sedes existentes, comprobación de índices, reversión y reinstalación en base aislada. La reversión que destruye tablas solo se prueba en fixtures desechables. Con datos reales conservar el esquema y recuperar con una corrección hacia delante. La futura imputación contable puede referenciar los UUID de producto y categoría sin añadir cuentas en esta etapa.

## Índice de campos para la implementación

Nombres canónicos del [DBML](inventory.dbml). Cada sección identifica los campos que las tareas deben validar, persistir y reconstruir. El asterisco dentro de un tipo indica que el campo admite NULL. PK indica participación en la clave primaria. Aplican las reglas de negocio, unicidad, pertenencia y transacción de las secciones anteriores. Los identificadores y columnas de auditoría se derivan de datos confiables del servidor, según corresponda.

### unit_of_measure

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `unit_of_measure.code` | `varchar(16)` | PK · Catálogo fijo compartido. Sin edición por empresa. |
| `unit_of_measure.name` | `varchar(80)` | Único |

### product_category

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `product_category.id` | `uuid` | PK |
| `product_category.company_id` | `uuid` | — |
| `product_category.name` | `varchar(120)` | — |
| `product_category.parent_id` | `uuid*` | Padre en la misma empresa |
| `product_category.path` | `text` | Ruta completa |
| `product_category.status` | `varchar(8)` | Inicial 'active' |
| `product_category.version` | `integer` | Inicial 1 |

### product_label

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `product_label.id` | `uuid` | PK |
| `product_label.company_id` | `uuid` | — |
| `product_label.name` | `varchar(120)` | — |
| `product_label.status` | `varchar(8)` | Inicial 'active' |
| `product_label.version` | `integer` | Inicial 1 |

### product_code_counter

| Campo | Tipo | Regla |
| --- | --- | --- |
| `product_code_counter.company_id` | `uuid` | PK |
| `product_code_counter.last_value` | `integer` | Último código confirmado |

### product

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `product.id` | `uuid` | PK |
| `product.company_id` | `uuid` | Empresa autorizada. No hay branch_id. |
| `product.kind` | `varchar(8)` | article o service, fijo al crear |
| `product.unit_code` | `varchar(16)` | Fija al crear |
| `product.name` | `varchar(200)` | — |
| `product.code` | `integer` | Único por empresa |
| `product.reference` | `varchar(100)*` | Opcional, nunca autogenerada |
| `product.barcode` | `varchar(100)*` | — |
| `product.description` | `text*` | — |
| `product.brand` | `varchar(120)*` | — |
| `product.manufacturer` | `varchar(120)*` | — |
| `product.location` | `varchar(250)*` | Texto libre único para toda la empresa |
| `product.category_id` | `uuid*` | — |
| `product.base_price` | `numeric(14,2)*` | COP con impuestos. NULL indica ausencia de precio. |
| `product.status` | `varchar(8)` | Inicial 'active' |
| `product.version` | `integer` | Inicial 1 |
| `product.updated_by` | `uuid` | — |
| `product.updated_at` | `timestamptz` | — |

### product_label_link

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `product_label_link.company_id` | `uuid` | PK |
| `product_label_link.product_id` | `uuid` | PK |
| `product_label_link.label_id` | `uuid` | PK |

### product_field

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `product_field.id` | `uuid` | PK |
| `product_field.company_id` | `uuid` | — |
| `product_field.product_id` | `uuid` | FK |
| `product_field.name` | `varchar(120)` | — |
| `product_field.value` | `varchar(500)` | — |

### product_image

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `product_image.id` | `uuid` | PK |
| `product_image.company_id` | `uuid` | — |
| `product_image.product_id` | `uuid` | — |
| `product_image.position` | `smallint` | Orden de incorporación. Máximo cinco posiciones. |
| `product_image.is_primary` | `boolean` | Índice único parcial por empresa y producto WHERE is_primary |
| `product_image.image_key` | `text` | Único · Clave privada de la imagen procesada |
| `product_image.thumbnail_key` | `text` | Único |

### price_list

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `price_list.id` | `uuid` | PK |
| `price_list.company_id` | `uuid` | — |
| `price_list.name` | `varchar(120)` | — |
| `price_list.status` | `varchar(8)` | Inicial 'active' |
| `price_list.valid_from` | `date*` | — |
| `price_list.valid_to` | `date*` | — |
| `price_list.version` | `integer` | Inicial 1 |
| `price_list.updated_by` | `uuid` | — |
| `price_list.updated_at` | `timestamptz` | — |

### price_list_item

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `price_list_item.company_id` | `uuid` | PK |
| `price_list_item.price_list_id` | `uuid` | PK |
| `price_list_item.product_id` | `uuid` | PK |
| `price_list_item.amount` | `numeric(14,2)` | Precio final manual en COP por unidad. Sin fila significa ausencia de tarifa. |

### customer_price_list

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `customer_price_list.company_id` | `uuid` | PK |
| `customer_price_list.third_party_id` | `uuid` | PK · Cliente en Terceros. Relación lógica consultada por contrato. |
| `customer_price_list.price_list_id` | `uuid*` | NULL tras desvincular. Se conserva la versión para detectar ediciones obsoletas. |
| `customer_price_list.version` | `integer` | — |
| `customer_price_list.updated_by` | `uuid` | — |
| `customer_price_list.updated_at` | `timestamptz` | — |

### write_receipt

| Campo | Tipo | Restricción local |
| --- | --- | --- |
| `write_receipt.company_id` | `uuid` | PK |
| `write_receipt.actor_id` | `uuid` | PK |
| `write_receipt.operation_id` | `uuid` | PK |
| `write_receipt.operation` | `varchar(100)` | — |
| `write_receipt.request_fingerprint` | `varchar(64)` | — |
| `write_receipt.resource_id` | `uuid` | Identificador lógico del recurso titular de la escritura |
| `write_receipt.result_version` | `integer` | — |
| `write_receipt.recorded_at` | `timestamptz` | — |
