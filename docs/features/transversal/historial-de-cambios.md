# Historial de cambios

## 1. Estado y fuentes

- **Estado:** Listo para ingeniería
- **Actualización:** 2027-01-02, excepción de precios y asignación de listas (TRV-HIS-D10 y D11)
- **Aprobación:** Felipe Ordoñez, solicitante, 2027-01-01
- **Módulo:** Transversal: aplica a los módulos de la empresa. Sin documento de módulo
- **Prefijo de identificadores:** TRV-HIS
- **Fuentes:** Solicitud del 2027-01-01; «Guía de documentos comerciales y auditoría del sistema contable», versión 1.0, entregada por el solicitante; [borrador MVP](../../../borrador%20funcionalidades%20MVP.md), sección «Gestión > Trazabilidad general»; [productos](../../../specs/004-gestionar-productos/spec.md); [sedes](../../../specs/003-gestionar-sedes/spec.md); [perfil de empresa](../../../specs/002-editar-perfil-empresa/spec.md); [terceros](../../../specs/001-gestionar-terceros/spec.md)
- **Especificación de ingeniería:** Pendiente

## 2. Problema y objetivo

Cuando cambia un precio, el nombre de una sede o el NIT de la empresa, hoy solo se conserva el valor nuevo y, en algunos casos, quién hizo el último cambio. No se puede saber qué valor había antes ni quién hizo los cambios anteriores. Terceros es la excepción: conserva los reemplazos del documento de identidad.

Con esta feature, cada acción que modifica información deja un registro permanente que responde a «¿qué hizo directamente esta persona aquí?». El historial se consulta en la ficha correspondiente y funciona igual en todos los módulos.

Habrá funcionado cuando se pueda abrir una ficha y explicar cada cambio posterior a la entrega, con su responsable, su fecha y los valores anterior y nuevo. Las funcionalidades futuras, incluidos los documentos de venta y compra, deberán nacer con este mismo historial.

## 3. Alcance

### Incluye

| ID | Capacidad | Resultado esperado |
| --- | --- | --- |
| TRV-HIS-C01 | Registrar las acciones sobre productos | Quedan registradas altas, ediciones y cambios de estado, incluidos etiquetas, campos personalizados, fotos y precios en cada lista |
| TRV-HIS-C02 | Registrar las acciones sobre categorías y etiquetas de productos | Quedan registradas altas, ediciones, traslados de categoría y cambios de estado |
| TRV-HIS-C03 | Registrar las acciones sobre listas de precios | Quedan registradas altas, ediciones de la cabecera y cambios de estado. Los precios se registran en el producto (TRV-HIS-R20) y la asignación a clientes, en el tercero (TRV-HIS-R15) |
| TRV-HIS-C04 | Registrar las acciones sobre sedes | Quedan registradas altas, ediciones y cambios de estado |
| TRV-HIS-C05 | Registrar las ediciones del perfil de empresa | Quedan registrados los cambios de datos y de logo |
| TRV-HIS-C06 | Consultar el historial desde cada ficha | Se ven las acciones, de la más reciente a la más antigua, con responsable, fecha, hora y cambios |
| TRV-HIS-C07 | Conservar lo eliminado | Al retirar un elemento guardado, queda registrado todo lo que contenía |

### No incluye

- Terceros: conserva su historial actual sin cambios. Se incorporará cuando se trabajen los cambios de ese módulo (TRV-HIS-D04).
- Perfil personal, contraseñas y sesiones de cada cuenta: son datos de la persona, no de la operación de la empresa.
- Documentos de venta y compra: todavía no existen. Sus features aplicarán este historial y las [reglas de documentos transaccionales](../../../backend/docs/transactional-documents.md).
- Bodegas: su feature aún no está implementada. Nacerá con este historial según TRV-HIS-R17.
- Vista general de trazabilidad de toda la empresa: el borrador MVP la menciona y queda para otra feature.
- Reconstruir cómo estaba una ficha en una fecha pasada o restaurar una versión anterior (TRV-HIS-D02).
- Exportar el historial.

## 4. Actores y permisos

| Actor | Puede | No puede o límite |
| --- | --- | --- |
| Persona que puede consultar una ficha | TRV-HIS-C06 sobre esa ficha | No ve datos de otros módulos para los que no tiene permiso ni nada de otra empresa |
| Persona que modifica información | Genera registros al usar las acciones que ya tiene permitidas | No decide si se registra, ni indica el responsable o la fecha |
| Cualquier persona, incluidos los administradores | — | Nadie edita ni elimina registros del historial |

No se crean permisos nuevos (TRV-HIS-D05).

## 5. Flujos

### TRV-HIS-F01 — Modificar información y dejar registro

- **Capacidades:** TRV-HIS-C01 a C05, TRV-HIS-C07
- **Condición inicial:** La persona tiene permiso para la acción.
- **Pasos:**
  1. Realiza la acción como hasta ahora, sin pasos adicionales.
  2. El sistema compara lo guardado con lo nuevo e identifica qué cambió la persona.
  3. El sistema guarda juntos el cambio y su registro.
- **Resultado:** El cambio está aplicado y aparece en el historial de la ficha.
- **Excepciones:** Si no hubo ningún cambio, no se crea un registro. Si la acción se rechaza, tampoco. Si no se puede guardar el registro, no se aplica el cambio y se informa como cualquier otro error de guardado. Si se repite una solicitud ya aplicada, no se crea un segundo registro.

### TRV-HIS-F02 — Consultar el historial de una ficha

- **Capacidades:** TRV-HIS-C06
- **Condición inicial:** La persona puede consultar la ficha.
- **Pasos:**
  1. Abre la ficha y elige ver su historial.
  2. El sistema muestra las acciones, de la más reciente a la más antigua.
  3. La persona revisa en cada acción el responsable, la fecha, la hora y los valores anterior y nuevo.
  4. Si hay más registros, avanza a los anteriores.
- **Resultado:** Sabe quién hizo cada cambio, cuándo y cuál era el valor previo.
- **Excepciones:** Si la ficha es anterior a esta feature y no ha cambiado, se informa que no hay cambios registrados desde que existe el historial. Si falla la carga, se puede reintentar sin perder la ficha.

## 6. Reglas de negocio

| ID | Regla | Estado |
| --- | --- | --- |
| TRV-HIS-R01 | Cada acción efectiva crea un solo registro, en la ficha donde se ejecutó. | Acordado |
| TRV-HIS-R02 | El registro muestra únicamente lo que la persona cambió directamente. Los valores que el sistema recalcula no se guardan en el historial. | Acordado |
| TRV-HIS-R03 | Los efectos automáticos sobre otras fichas no crean registros en ellas. | Acordado |
| TRV-HIS-R04 | Al eliminar una línea guardada, el registro conserva todos sus datos previos, incluidos los vacíos y los calculados. Es la excepción a TRV-HIS-R02. | Acordado |
| TRV-HIS-R05 | TRV-HIS-R04 se aplica también a las tarifas de una lista y a los campos personalizados, etiquetas y fotos retirados de un producto. De una foto se conservan sus datos, no la imagen. | Acordado |
| TRV-HIS-R06 | El cambio y su registro se guardan juntos: si uno falla, no se aplica ninguno. | Acordado |
| TRV-HIS-R07 | Guardar sin cambios, cancelar una edición o recibir un rechazo no crea registros. | Acordado |
| TRV-HIS-R08 | Repetir una solicitud ya aplicada no crea otro registro. | Acordado |
| TRV-HIS-R09 | El responsable es la persona autenticada y la fecha es la del sistema; ninguno se toma de lo que envía el navegador. | Acordado |
| TRV-HIS-R10 | Los registros no se pueden modificar ni eliminar. | Acordado |
| TRV-HIS-R11 | No hay borrado por antigüedad mientras no se apruebe una política de conservación. | Acordado |
| TRV-HIS-R12 | Quien puede consultar una ficha puede consultar su historial. | Acordado |
| TRV-HIS-R13 | Si un registro menciona datos de otro módulo, como la lista de precios de un cliente, esos datos se ocultan a quien no puede consultarlos. La acción sigue visible. | Acordado |
| TRV-HIS-R14 | Las fichas creadas antes de esta feature no reciben un registro de alta inventado. Su historial empieza con el primer cambio posterior. | Acordado |
| TRV-HIS-R15 | La asignación de una lista a un cliente se registra en el historial del tercero, con la lista anterior y la nueva. Será visible cuando Terceros adopte este historial (TRV-HIS-D04). | Acordado |
| TRV-HIS-R16 | Al deshabilitar una categoría con subcategorías, solo la categoría elegida recibe el registro. Las subcategorías afectadas siguen TRV-HIS-R03. | Acordado |
| TRV-HIS-R17 | Toda funcionalidad nueva que cree, modifique, elimine o cambie el estado de información de la empresa debe registrar y mostrar su historial con estas reglas. | Acordado |
| TRV-HIS-R18 | Al eliminar definitivamente una ficha, el registro conserva todos sus datos previos. El registro permanece, aunque en esta entrega no haya una pantalla para consultarlo. | Acordado |
| TRV-HIS-R19 | El historial no contiene contraseñas, credenciales ni archivos. | Acordado |
| TRV-HIS-R20 | Excepción: el cambio de un precio en una lista se registra en el historial del producto, aunque se haga desde la lista. Guarda la lista, el precio anterior y el precio nuevo. | Acordado |

## 7. Información requerida

| Dato | Obligatorio | Condiciones o validaciones de negocio |
| --- | --- | --- |
| Empresa | Sí | La de la ficha. Aísla los registros entre empresas |
| Ficha | Sí | Identifica sin ambigüedad el elemento donde se ejecutó la acción, aunque después cambie de nombre |
| Acción | Sí | Alta, edición, deshabilitación, reactivación o eliminación. Los documentos añadirán confirmación, cierre manual, reapertura y anulación |
| Responsable | Sí | Persona autenticada o servicio del sistema. Se muestra por su nombre |
| Fecha y hora | Sí | Las del sistema al guardar |
| Cambios directos | Cuando existan | Nombre del dato en español, valor anterior y valor nuevo. Distingue un valor vacío de uno no informado |
| Datos de lo eliminado | En cada retiro | Todos los que tenía guardados, según TRV-HIS-R04 |
| Motivo | Cuando la acción lo exija | Ninguna acción actual lo exige; será obligatorio en los cierres manuales de documentos |

## 8. Criterios de aceptación

| ID | Relacionado con | Dado | Cuando | Entonces |
| --- | --- | --- | --- | --- |
| TRV-HIS-CA01 | C01, C06, R01, R02 | Un producto cuesta 120.000 COP | Cambio el precio a 130.000 COP | Su historial muestra una edición con mi nombre, la fecha, la hora y «Precio base de 120.000 a 130.000» |
| TRV-HIS-CA02 | C01, R01 | Estoy editando un producto | Cambio a la vez nombre, marca y precio | Hay un solo registro con los tres cambios |
| TRV-HIS-CA03 | R07 | Tengo abierta la edición de una sede | Guardo sin cambios o cancelo | El historial no varía |
| TRV-HIS-CA04 | C01, C07, R04, R05, R20 | «Filtro» tiene un precio de 105.000 COP en una lista | Retiro ese precio | El historial de «Filtro» muestra el retiro y conserva la lista y los 105.000 COP |
| TRV-HIS-CA05 | C01, R20 | Una lista tiene varios precios | Modifico tres en un solo guardado | Cada uno de los tres productos tiene un registro con la lista y su precio anterior y nuevo |
| TRV-HIS-CA06 | R06 | El registro no se puede guardar | Cambio el nombre de una sede | La sede conserva el nombre anterior y veo un error |
| TRV-HIS-CA07 | R08 | Guardé un cambio y perdí la respuesta | Se reenvía la misma solicitud | El cambio se aplica una vez y hay un solo registro |
| TRV-HIS-CA08 | R09 | Modifico una ficha | La solicitud incluye otro responsable u otra fecha | El registro usa mi identidad y la hora del sistema, o la solicitud se rechaza |
| TRV-HIS-CA09 | R10 | Existe un registro | Se intenta modificarlo o eliminarlo, incluso desde la base de datos con las operaciones normales | El intento se rechaza y el registro queda intacto |
| TRV-HIS-CA10 | C06, R12 | Puedo consultar productos, pero no editarlos | Abro el historial de un producto | Lo veo completo |
| TRV-HIS-CA11 | R12 | No puedo consultar el producto o es de otra empresa | Intento abrir su historial con un enlace directo | No obtengo ningún dato |
| TRV-HIS-CA12 | R13, R15 | Terceros ya adoptó este historial y un cliente pasa de la lista Mayoristas a Talleres | Consulto el historial del cliente con y sin permiso para ver listas de precios | En ambos casos veo la acción; solo con permiso veo los nombres de las listas |
| TRV-HIS-CA13 | R14 | Una sede se creó antes de esta feature | Consulto su historial y después cambio su dirección | Primero se informa que no hay cambios registrados; después aparece solo la edición |
| TRV-HIS-CA14 | C02, R03, R16 | Textiles contiene Telas | Deshabilito Textiles | Textiles muestra la deshabilitación y Telas no recibe un registro |
| TRV-HIS-CA15 | C05, R19 | La empresa tiene logo | Lo cambio junto con el teléfono | Un solo registro indica que cambió el logo y muestra el teléfono anterior y el nuevo, sin guardar las imágenes |
| TRV-HIS-CA16 | R01 | Dos personas editan la misma sede | La segunda guarda con datos desactualizados | Recibe el aviso de conflicto y solo queda registrado el primer cambio |
| TRV-HIS-CA17 | C01, C04 | Un producto y una sede están activos | Deshabilito y reactivo cada uno | Cada historial muestra dos acciones distintas, en orden |
| TRV-HIS-CA18 | C06 | Una ficha tiene más registros de los que caben en una página | Recorro el historial mientras otra persona hace un cambio | No se omiten ni se repiten los registros que ya estaba consultando |
| TRV-HIS-CA19 | D04 | Un tercero tiene reemplazos de documento registrados | Consulto su historial después de la entrega | Veo lo mismo que antes y el módulo funciona igual |
| TRV-HIS-CA20 | R17, R18 | Una funcionalidad nueva permite eliminar definitivamente una ficha | La elimino | Queda un registro con todos sus datos previos |

## 9. Decisiones y preguntas

### Decisiones

| ID | Decisión | Motivo | Fecha |
| --- | --- | --- | --- |
| TRV-HIS-D01 | Se aplica a lo que ya existe, salvo Terceros, y será obligatorio en lo nuevo. | Prueba el mecanismo con datos reales. Se descartó crear solo la base o empezar por un módulo piloto. | 2027-01-01 |
| TRV-HIS-D02 | Se usa la modalidad directa, no la reconstrucción completa. | Responde quién hizo qué con menos datos y complejidad. Resuelve la decisión pendiente de la guía. Activar más adelante la modalidad completa no recuperaría el periodo anterior. | 2027-01-01 |
| TRV-HIS-D03 | Al eliminar una línea se guarda completa. | Excepción expresa del solicitante: la línea deja de existir y el historial es su única copia. | 2027-01-01 |
| TRV-HIS-D04 | Terceros queda fuera y conserva su historial. Adoptará el modelo común cuando se implementen los cambios de ese módulo. | Indicado por el solicitante. | 2027-01-01 |
| TRV-HIS-D05 | El historial se ve con el mismo permiso que la ficha. | Sigue lo que ya ocurre en Terceros. Se descartó un permiso aparte. | 2027-01-01 |
| TRV-HIS-D06 | El historial se muestra en cada ficha desde esta entrega. | Hace útil la feature desde el primer día. La vista general queda para después. | 2027-01-01 |
| TRV-HIS-D07 | No hay borrado por antigüedad. | No existe una política de conservación aprobada. | 2027-01-01 |
| TRV-HIS-D08 | La guía se sigue fielmente y se adapta a las convenciones del proyecto donde difieran. | Indicado por el solicitante. Las adaptaciones están en las [reglas de historial](../../../backend/docs/change-history.md#adaptaciones-de-la-guía). | 2027-01-01 |
| TRV-HIS-D09 | Se aprueban las reglas TRV-HIS-R05, R13, R14, R15, R16 y R18, propuestas durante la definición. Resuelve TRV-HIS-P01. | Completan los casos de elementos retirados, datos de otros módulos, fichas anteriores, asignación de listas, categorías con subcategorías y eliminación definitiva. | 2027-01-01 |
| TRV-HIS-D10 | Los cambios de precio se registran en el producto y los de la cabecera, en la lista. Cambia lo acordado para TRV-HIS-C03, CA04 y CA05. TRV-HIS-CA01 aplica mientras exista el precio base. | Indicado por el solicitante al definir el [rediseño de listas de precios](../inventario/listas-de-precios.md). | 2027-01-02 |
| TRV-HIS-D11 | La asignación de listas se registra en el tercero y no en la lista. Cambia TRV-HIS-C03, R15 y CA12. | La lista pasa a ser un dato del tercero, según el [rediseño de listas de precios](../inventario/listas-de-precios.md). | 2027-01-02 |

### Preguntas abiertas

| ID | Pregunta | Afecta a | ¿Bloquea? | Quién responde |
| --- | --- | --- | --- | --- |
| TRV-HIS-P02 | ¿Qué plazo, responsable y excepciones tendrá la conservación definitiva? | TRV-HIS-R11 | No | Solicitante y contabilidad |

## Efecto en otros módulos

| Módulo o feature | Qué necesita o qué cambia | ¿Existe hoy? |
| --- | --- | --- |
| Productos, clasificaciones y listas de precios | Registran y muestran su historial. Sus acciones y permisos no cambian | Sí |
| Sedes | Registra y muestra su historial | Sí |
| Perfil de empresa | Registra y muestra su historial | Sí |
| Terceros | Sin cambios en esta entrega | Sí, con un historial limitado al documento de identidad |
| Bodegas | Su definición no menciona el historial. Al especificarla se aplican TRV-HIS-R17 y R18 | No, está pendiente de especificación |
| Ventas, compras, inventario y tesorería | Aplican este historial y las reglas de documentos transaccionales | No |

## Datos existentes

La información actual se conserva sin cambios. El historial no recupera valores anteriores a la entrega ni supone quién hizo cambios pasados (TRV-HIS-R14).

## Expectativas de experiencia de uso

- El historial se abre desde la ficha, sin buscarlo en otro lugar del menú.
- Cada acción se lee como una frase: quién, qué hizo y cuándo; después, los valores anterior y nuevo.
- Se usan los nombres visibles de los datos y sus valores con formato de pesos y fechas. No aparecen códigos internos.

## Restricciones del solicitante

- Implementar las tablas del historial siguiendo la guía entregada, con las adaptaciones de las [reglas de historial](../../../backend/docs/change-history.md).
- Mantener actualizadas esas reglas para que las siguientes funcionalidades las apliquen. Si la implementación obliga a ajustar el contrato, actualizar las reglas en la misma entrega.
- Guardar las decisiones sobre documentos de venta y compra como [reglas de desarrollo](../../../backend/docs/transactional-documents.md). Esta feature no crea tablas de documentos comerciales.
