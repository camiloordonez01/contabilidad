# Contrato de acceso y capacidades públicas

[Plan](../plan.md) · [HTTP](http.md) · [Seguridad](../../../backend/docs/security.md) · [Arquitectura](../../../backend/docs/architecture.md)

## Identidad y alcance

El guard del adaptador Inventory obtiene el actor con `AccessVerifierPort` de Identity. El caso de uso comprueba acceso efectivo con `CurrentAccessPort` y empresa en cada invocación, también sin HTTP y al confirmar tras adquirir bloqueos. Comparar el identificador de ruta con el de acceso. Ignorar la sede como partición del catálogo y no aceptar empresa, permisos ni actor en el cuerpo. Denegar por defecto.

Ampliar [PERMISSIONS](../../../backend/src/contexts/identity/contracts/permissions.ts) y la traducción de acceso del frontend. Propuesta de concesiones iniciales para `admin` y `super-admin` siguiendo [la migración de sedes](../../../backend/src/contexts/identity/infrastructure/persistence/migrations/1799000000000-AddOrganizationBranchPermissions.ts). Actualizar la restricción de códigos sin perder los actuales. La autorización se decide por las concesiones vigentes. No añadir permisos implícitos por nombre de rol ni modificar las capacidades de terceros existentes.

## Matriz propuesta · FR-002

Cada fila suma los permisos indicados. En las tres primeras filas las acciones crear, editar y cambiar estado requieren además el sufijo `.create`, `.update` y `.status.update` respectivamente, sobre el mismo prefijo de lectura.

| Acción | Concesiones necesarias |
| --- | --- |
| Listado, ficha, unidades, descarga de fotos, productos y sus campos | `products.read` |
| Administrar categorías y etiquetas de Productos | `products.taxonomy.read` para consultar y el sufijo correspondiente para escribir |
| Gestionar listas, incluida su cabecera y estado | `price-lists.read` para consultar y el sufijo correspondiente para escribir |
| Asociar o retirar clasificaciones en un producto | Crear o editar producto según corresponda y `products.taxonomy.read` |
| Consultar tarifas con identificación de producto | `price-lists.read` y `products.read` |
| Añadir, modificar o retirar tarifas | Lecturas anteriores y `price-lists.update` |
| Buscar clientes para asignación, consultar vínculos o cambiarlos | `price-lists.read`, `third-parties.read` y `price-lists.assign` |
| Buscar cliente para consulta comercial y resolver su precio | `products.read`, `third-parties.read` y `products.price.resolve` |

Las fichas de producto pueden mostrar los nombres y estados de las clasificaciones ya vinculadas. Sin lectura de clasificación, desactivar cambios y omitir esos campos del envío de edición conservando el estado previo. Sin lectura de listas, el vendedor con consulta comercial recibe solo el resultado aplicable y su origen, nunca el directorio de tarifas o clientes asociados. La ficha de lista omite clientes, vínculos y totales de clientes si falta acceso. Un usuario con acceso parcial nunca recibe por precarga los datos de un área restringida.

Revalidar permisos al servir cada binario y cada reintento. 401 para sesión inválida, 403 para acceso insuficiente o empresa de ruta no autorizada, 404 indistinguible para id ajeno o inexistente dentro de una ruta autorizada. No devolver el id de otra empresa en mensajes de duplicidad. Ocultar en cliente no sustituye estas comprobaciones.

## Contrato nuevo de Terceros

Exponer `CustomerDirectoryPort` y su token en `backend/src/contexts/third-parties/contracts/` mediante un módulo público `ThirdPartyCustomersModule` registrado en `PUBLIC_CAPABILITY_MODULES` de `backend/scripts/architecture.ts`. Implementar dentro del módulo de Terceros sobre su consulta de directorio, reutilizando autorización. El adaptador de salida de Inventario consume este contrato puro a través de la composición permitida. Mantener privados sus modelos y repositorios.

| Operación interna | Entrada | Salida y fallo |
| --- | --- | --- |
| `searchEligible` | Actor, empresa, texto de nombre o documento, página, tamaño | Solo contactos activos clasificados como `customer` de esa empresa. Proyección id, nombre, documento permitido y total. |
| `readCustomers` | Actor, empresa, hasta 100 UUID distintos, incluida consulta individual | Por id propio, nombre, documento permitido, estado y si conserva clasificación Cliente. No devolver terceros ajenos. |
| `requireEligible` | Actor, empresa, id | Volver a verificar lectura y elegibilidad sobre el estado actual antes de asignar, reemplazar o consultar precio. |

Cuando la ficha propia esté deshabilitada o pierda su clasificación, mostrar el vínculo suspendido y permitir retirarlo. Nunca asociar una nueva lista ni aplicar el precio base como si fuera una consulta anónima. La devolución de clientes se restringe al propósito solicitado. Un tercero ajeno o inexistente da 404. Un cliente propio inelegible da 422. Si falla la dependencia técnica devolver 503, sin reutilizar datos anteriores.

La operación de Terceros se ejecuta en su propio contexto. No compartir manager, pool ni transacción. Los listados de asociaciones resuelven una página en lote. Si vuelve a estar activo y clasificado, se evalúa la lista conservada. No publicar un contrato de ventas o contabilidad sin consumidor.

## Pruebas de frontera

Verificar con permisos parciales y actor revocado entre apertura y guardado. Probar cambio de empresa en la ruta, sustitución de producto, lista, imagen y tercero en payload válido, descarga directa, reintento de un recibo ajeno y llamada directa al caso de uso. Registrar request id, operación, duración, estado y código, sin cuerpos, documentos, importes, nombres de archivo, claves internas ni tokens.

## Evolución de la 004

El árbol exige lectura de clasificaciones. Mover una rama exige edición de categorías. El producto muestra la ruta vinculada bajo la misma autorización que el nombre. Los totales de impacto respetan los permisos de lectura de productos.
