# Rediseño de listas de precios

## 1. Estado y fuentes

- **Estado:** Listo para ingeniería
- **Actualización:** 2027-01-02
- **Aprobación:** Felipe Ordoñez, solicitante, 2027-01-02
- **Módulo:** Inventario. Sin documento de módulo
- **Prefijo de identificadores:** INV-LPR
- **Fuentes:** Conversación con el solicitante del 2027-01-02; [borrador MVP](../../../borrador%20funcionalidades%20MVP.md), sección «Inventario > Lista de precios»; [productos](../../../specs/004-gestionar-productos/spec.md), FR-004 y FR-014 a FR-019; [historial de cambios](../transversal/historial-de-cambios.md); SAP Business One como referencia, tablas [OPLN](https://help.sap.com/doc/089315d8d0f8475a9fc84fb919b501a3/10.0/en-US/SDKHelp/OPLN.html) e [ITM1](https://help.sap.com/doc/089315d8d0f8475a9fc84fb919b501a3/10.0/en-US/SDKHelp/ITM1.html)
- **Especificación de ingeniería:** Pendiente

## 2. Problema y objetivo

Hoy el precio normal de un producto es un dato del producto y las listas son un complemento con precios escritos uno por uno. Ninguna lista puede calcularse a partir de otra, así que mantener varias exige repetir el trabajo en cada una. La lista de un cliente se asigna desde la lista, de a un cliente, y no se ve en la ficha del tercero.

Con el rediseño, las listas de precios son un maestro independiente y el único lugar donde existen precios. Una empresa puede tener varias listas generales, con precios escritos a mano o calculados desde otra lista con un porcentaje. La estructura debe permitir añadir más adelante otras estrategias de precio.

Habrá funcionado cuando cambiar un precio en la lista de referencia actualice las listas que dependen de ella, y cuando el precio de un producto sea el mismo desde la ficha del producto y desde la lista. También, cuando se pueda saber y cambiar la lista de un cliente desde su propia ficha.

## 3. Alcance

### Incluye

| ID | Capacidad | Resultado esperado |
| --- | --- | --- |
| INV-LPR-C01 | Crear y configurar varias listas de precios generales | Cada lista tiene nombre y una configuración que define de dónde salen sus precios |
| INV-LPR-C02 | Calcular una lista desde otra con un factor | Los precios aumentan o disminuyen según el porcentaje sobre la lista de referencia |
| INV-LPR-C03 | Asignar precios al crear o editar un producto, uno a uno | Se elige una lista y se ve el precio del producto en ella; si la lista es manual, se puede asignar o cambiar |
| INV-LPR-C04 | Asignar precios desde la lista | El detalle de la lista muestra sus productos y permite agregar o modificar varios precios a la vez si la lista es manual |
| INV-LPR-C05 | Marcar la lista principal | La empresa tiene una lista que aparece seleccionada al abrir los precios de un producto |
| INV-LPR-C06 | Obtener el precio que corresponde a un cliente | Se usa su lista o, si no aplica, la lista principal, y se indica el motivo |
| INV-LPR-C07 | Asignar la lista desde el tercero | Al crear o editar un tercero marcado como cliente se elige su lista de precios |
| INV-LPR-C08 | Asignar clientes desde la lista | En la sección Clientes de la lista se agregan varios clientes a la vez |

### No incluye

- Importar o exportar precios y listas asignadas desde archivos, incluido el Excel de terceros (INV-LPR-R24).
- Precios especiales, campañas y descuentos condicionados: quedan para después (INV-LPR-D02).
- Listas calculadas con un porcentaje sobre el costo del producto: quedan para después (INV-LPR-D10). Servirán para asignar precios automáticamente cuando el usuario configure un porcentaje mínimo de ganancia.
- IVA por producto: queda para otra feature (INV-LPR-D09). Al implementarla se deben revisar estos redondeos, para que el valor redondeado sea el total con el IVA configurado. Solo se considerará el IVA, no otros impuestos.
- Construir el mecanismo de historial: es otra feature, [historial de cambios](../transversal/historial-de-cambios.md). Aquí solo se define qué se registra y dónde (INV-LPR-D26).
- Elección automática de la lista al vender, incluidas las promociones: sus reglas se definirán en el módulo de Ventas (INV-LPR-D15).

## 4. Actores y permisos

| Actor | Puede | No puede o límite |
| --- | --- | --- |
| Persona con permiso para editar listas | Asignar y cambiar precios al crear o editar un producto y desde el detalle de la lista | No cambia precios de listas calculadas. Necesita además acceso a la vista donde trabaja |
| Persona que crea o edita productos sin ese permiso | Gestionar los demás datos del producto | No asigna ni cambia precios |
| Persona con permiso para crear listas o cambiar su estado | Lo mismo que hoy | Se conservan los permisos actuales de listas |
| Persona con permiso para asignar listas a clientes | Asignar, cambiar o quitar la lista de un cliente desde el tercero y desde la lista | Necesita además acceso a la vista donde trabaja |
| Persona que edita terceros sin ese permiso | Gestionar los demás datos del tercero | No cambia la lista asignada |

Todas las acciones se limitan a la empresa autorizada. Los precios aplican a todas sus sedes, como hoy.

## 5. Flujos

### INV-LPR-F01 — Crear una lista calculada

- **Capacidades:** INV-LPR-C01, INV-LPR-C02
- **Condición inicial:** Existe la lista Principal con precios.
- **Pasos:**
  1. La persona crea la lista y le da un nombre.
  2. Elige Principal como lista de referencia e indica el factor, por ejemplo −10 %, y el redondeo.
  3. Guarda la lista.
- **Resultado:** La lista muestra los precios calculados de los productos que tienen precio en Principal.
- **Excepciones:** Se rechaza el guardado si se incumple INV-LPR-R07, R08, R44 o R49.

### INV-LPR-F02 — Asignar un precio manual

- **Capacidades:** INV-LPR-C03, INV-LPR-C04
- **Condición inicial:** Existen el producto y una lista de asignación manual.
- **Pasos:**
  1. La persona abre los precios del producto. El desplegable de listas muestra seleccionada la principal.
  2. Conserva esa lista o elige otra. El sistema muestra el precio del producto en la lista elegida, o que no tiene precio.
  3. Escribe el precio y guarda. También puede hacerlo desde el detalle de la lista.
- **Resultado:** El mismo precio se ve en ambos lugares y se actualizan las listas que dependen de esa lista.
- **Excepciones:** Si otra persona cambió ese precio mientras tanto, no se sobrescribe sin revisar el conflicto.

### INV-LPR-F03 — Consultar un precio calculado

- **Capacidades:** INV-LPR-C02, INV-LPR-C03
- **Condición inicial:** Existe una lista calculada.
- **Pasos:**
  1. La persona abre los precios del producto y elige la lista calculada.
  2. El sistema muestra el precio calculado en un campo bloqueado.
- **Resultado:** Conoce el precio, pero no puede cambiarlo en esa lista.
- **Excepciones:** Si falta el precio de referencia, el campo bloqueado queda sin precio y se informa qué lista hay que actualizar.

### INV-LPR-F04 — Actualizar varios precios desde la lista

- **Capacidades:** INV-LPR-C04
- **Condición inicial:** La lista es manual y la persona tiene permiso para editar listas.
- **Pasos:**
  1. Abre el detalle de la lista y ve todos los productos que tienen precio en ella.
  2. Modifica varios precios o agrega productos con su precio.
  3. Guarda todos los cambios juntos.
- **Resultado:** Los precios nuevos se ven en la lista y en cada producto, y se actualizan las listas que dependen de ella.
- **Excepciones:** Si un precio no es válido, se señala y no se aplica ningún cambio. Si la lista es calculada, los precios se ven bloqueados.

### INV-LPR-F05 — Obtener el precio de un cliente

- **Capacidades:** INV-LPR-C06
- **Condición inicial:** Existe un producto activo.
- **Pasos:**
  1. La persona consulta el precio del producto para un cliente y una fecha.
  2. El sistema busca el precio en la lista del cliente.
  3. Si no hay lista, no aplica o no tiene el producto, lo busca en la lista principal.
- **Resultado:** Ve el precio, la lista de la que salió y, si se usó la principal, el motivo.
- **Excepciones:** Si tampoco hay precio en la principal, ve «Sin precio definido».

### INV-LPR-F06 — Cambiar la lista principal

- **Capacidades:** INV-LPR-C05
- **Condición inicial:** Principal es la lista principal y existe otra lista, Público.
- **Pasos:**
  1. La persona crea o edita Público y marca la casilla de lista principal.
  2. Guarda la lista.
- **Resultado:** Público queda como principal y la anterior se desmarca automáticamente.
- **Excepciones:** Si el guardado falla o se cancela, la anterior sigue siendo la principal.

### INV-LPR-F07 — Asignar la lista al crear o editar un tercero

- **Capacidades:** INV-LPR-C07
- **Condición inicial:** Existen las listas activas Minorista y Mayorista.
- **Pasos:**
  1. La persona marca el tercero como cliente y se habilita el campo de lista de precios.
  2. Elige Mayorista y guarda el tercero.
- **Resultado:** El cliente usa Mayorista y aparece en la sección Clientes de esa lista.
- **Excepciones:** Si el tercero no es cliente o la persona no tiene permiso para asignar listas, no puede elegir una lista.

### INV-LPR-F08 — Agregar varios clientes desde la lista

- **Capacidades:** INV-LPR-C08
- **Condición inicial:** La lista está activa y existen clientes.
- **Pasos:**
  1. La persona abre la sección Clientes de la lista.
  2. Selecciona varios clientes y los agrega.
- **Resultado:** Todos quedan con esa lista y se ve también en la ficha de cada tercero.
- **Excepciones:** Si alguno ya tiene otra lista, se aplica INV-LPR-R40.

### INV-LPR-F09 — Eliminar la asociación con la lista de referencia

- **Capacidades:** INV-LPR-C01, INV-LPR-C02
- **Condición inicial:** Mayoristas se calcula desde Público.
- **Pasos:**
  1. La persona edita Mayoristas y elimina la asociación con Público.
  2. El sistema pregunta qué hacer con los precios, según INV-LPR-R47.
  3. La persona elige y guarda.
- **Resultado:** Mayoristas es manual y sus precios se pueden editar. Si ninguna otra lista depende de Público, ya se puede deshabilitar o recibir un vencimiento.
- **Excepciones:** Si cancela, la asociación y los precios se conservan.

## 6. Reglas de negocio

| ID | Regla | Estado |
| --- | --- | --- |
| INV-LPR-R01 | El producto no tiene un precio propio. Todos sus precios pertenecen a listas. | Acordado |
| INV-LPR-R02 | En una lista de asignación manual, el precio se escribe producto por producto. | Acordado |
| INV-LPR-R03 | El precio de un producto en una lista es uno solo: asignarlo desde el producto o desde la lista produce el mismo resultado y se refleja en ambos lugares. | Acordado |
| INV-LPR-R04 | Una lista puede tener una lista de referencia y un factor. Un factor positivo aumenta el precio de referencia y uno negativo lo disminuye. | Acordado |
| INV-LPR-R05 | El factor es un porcentaje: precio = precio de referencia × (1 + factor ÷ 100). | Acordado |
| INV-LPR-R06 | Al cambiar un precio en la lista de referencia, se actualizan los precios calculados de las listas que dependen de ella. | Acordado |
| INV-LPR-R07 | El factor debe ser mayor que −100 %. Un factor de 0 % deja el mismo precio de la referencia. | Acordado |
| INV-LPR-R08 | Una lista no puede depender de sí misma, ni directamente ni a través de otra. | Acordado |
| INV-LPR-R10 | Si falta el precio de referencia, el producto queda sin precio en la lista calculada, nunca en cero. Se explica que no existe un precio base y se nombra la lista que se debe actualizar. | Acordado |
| INV-LPR-R11 | En una lista calculada, los precios no se pueden escribir: el campo está bloqueado y muestra el precio calculado. | Acordado |
| INV-LPR-R12 | Asignar un precio a un producto que no lo tenía en una lista manual lo incorpora a esa lista. | Acordado |
| INV-LPR-R13 | Al abrir los precios de un producto aparece seleccionada la lista marcada como principal. | Acordado |
| INV-LPR-R14 | Solo puede haber una lista principal por empresa. Al marcar otra, la anterior se desmarca automáticamente en el mismo guardado. | Acordado |
| INV-LPR-R15 | Si la lista de referencia también es calculada, el mensaje nombra la lista manual donde falta el precio, porque es la única que se puede corregir. | Acordado |
| INV-LPR-R16 | Cada lista calculada define su redondeo. | Acordado |
| INV-LPR-R17 | El redondeo se aplica al valor final que paga el cliente. En esta etapa ese valor es el precio de la lista, sin sumar ni desglosar IVA. | Acordado |
| INV-LPR-R18 | Las opciones son: sin redondeo, a la decena, a la centena o al millar más cercano. Un valor justo en la mitad sube. | Acordado |
| INV-LPR-R19 | Los precios de las listas son finales: lo que paga el cliente, con impuestos incluidos. | Acordado |
| INV-LPR-R20 | La forma de calcular una lista automática se configura en la propia lista. En esta etapa la única forma es un porcentaje sobre otra lista. | Acordado |
| INV-LPR-R21 | Si el cliente no tiene lista, o la suya está vencida, futura, deshabilitada o no tiene precio para el producto, se usa el precio de la lista principal y se indica el motivo. Si tampoco existe, se muestra «Sin precio definido». | Acordado |
| INV-LPR-R22 | Asignar o cambiar precios exige el permiso para editar listas, tanto al crear o editar un producto como desde la lista. | Acordado |
| INV-LPR-R23 | La lista principal siempre está habilitada y no tiene fechas de vigencia. Para deshabilitarla o ponerle fechas, primero se marca otra como principal. Solo se puede marcar una lista habilitada y sin fechas. | Acordado |
| INV-LPR-R24 | Desde la lista se modifican varios precios y se guardan juntos. La carga desde archivos no se incluye en esta etapa. | Acordado |
| INV-LPR-R25 | Una lista se marca como principal con una casilla, al crearla o editarla. | Acordado |
| INV-LPR-R26 | La casilla no se puede desmarcar en la lista principal: para cambiarla se marca otra. | Acordado |
| INV-LPR-R27 | La primera lista de la empresa queda marcada como principal. Desde entonces siempre hay una. | Acordado |
| INV-LPR-R28 | Los cambios de la cabecera de una lista se registran en el historial de esa lista: nombre, fechas, porcentaje y lista de referencia. | Acordado |
| INV-LPR-R29 | La vigencia de una lista es opcional, como hoy. Permite usar una lista para una promoción. | Acordado |
| INV-LPR-R33 | Un cliente tiene como máximo una lista asignada. Una lista puede tener varios clientes. | Acordado |
| INV-LPR-R34 | El campo de lista de precios se habilita en el tercero solo cuando está marcado como cliente. | Acordado |
| INV-LPR-R35 | El campo ofrece únicamente las listas activas de la empresa, es decir, las habilitadas. | Acordado |
| INV-LPR-R36 | La asignación es una sola: hacerla desde el tercero o desde la lista produce el mismo resultado y se refleja en ambos lugares. | Acordado |
| INV-LPR-R37 | La categoría del tercero no determina su lista de precios, aunque tengan el mismo nombre. | Acordado |
| INV-LPR-R38 | El campo es opcional. Sin lista asignada se aplica INV-LPR-R21. | Acordado |
| INV-LPR-R39 | Asignar listas exige el permiso actual de asignación, también desde el tercero. | Acordado |
| INV-LPR-R40 | Al agregar varios clientes, se avisa cuáles ya tienen otra lista. Solo se reemplaza tras confirmarlo. | Acordado |
| INV-LPR-R41 | En una lista manual se puede retirar el precio de un producto, previa confirmación. El producto queda sin precio en ella y en las listas que dependen de ella. | Acordado |
| INV-LPR-R42 | La asignación de una lista a un cliente se registra en el historial del tercero, porque es un dato suyo. Se hará visible cuando Terceros adopte el historial común. | Acordado |
| INV-LPR-R43 | Si otra persona cambió un dato mientras se editaba, no se sobrescribe sin revisar el conflicto. | Acordado |
| INV-LPR-R44 | Una lista con vencimiento no puede ser lista de referencia. | Acordado |
| INV-LPR-R45 | No se puede poner vencimiento a una lista mientras otra dependa de ella. | Acordado |
| INV-LPR-R46 | No se puede deshabilitar una lista mientras otra dependa de ella. Primero se elimina la asociación. | Acordado |
| INV-LPR-R47 | Al eliminar la asociación con la lista de referencia, la lista pasa a ser manual y se pregunta si se conservan los precios calculados como precios individuales o si los productos quedan sin precio en ella. | Acordado |
| INV-LPR-R48 | Al convertir una lista manual en calculada se pide confirmación. Los precios escritos se reemplazan por los calculados y quedan en el historial de cada producto. | Acordado |
| INV-LPR-R49 | Las reglas INV-LPR-R44 y R45 aplican también a la fecha de inicio: una lista de referencia no tiene fechas. | Acordado |
| INV-LPR-R50 | El cambio de un precio se registra en el historial del producto, no en el de la lista. Guarda la lista, el precio anterior y el precio nuevo. Aplica igual si se hace desde el producto o desde la lista. | Acordado |
| INV-LPR-R51 | Al cambiar varios precios desde una lista, cada producto recibe su propio registro. | Acordado |
| INV-LPR-R52 | Los precios que se recalculan automáticamente no crean registros en los productos. | Acordado |
| INV-LPR-R53 | El estado, el redondeo, el tipo de asignación y la marca de principal también son cambios de cabecera. Al cambiar la principal, el registro queda en la lista que se marca y nombra la anterior. | Acordado |
| INV-LPR-R54 | Si un tercero deja de ser cliente o se deshabilita, conserva su lista, pero sin efecto. Al volver a ser cliente activo, se aplica de nuevo. | Acordado |

## 7. Información requerida

| Dato | Obligatorio | Condiciones o validaciones de negocio |
| --- | --- | --- |
| Nombre de la lista | Sí | Único en la empresa, como hoy |
| Estado | Sí | Habilitada o deshabilitada, como hoy |
| Vigencia | No | Fechas de inicio y fin opcionales, INV-LPR-R29 |
| Lista principal | Una por empresa | Casilla en la lista, INV-LPR-R14 y R25 a R28 |
| Tipo de asignación | Sí | Manual o calculada |
| Lista de referencia | Solo en listas calculadas | INV-LPR-R08, R44 a R46 |
| Factor | Solo en listas calculadas | Porcentaje con signo, INV-LPR-R07 |
| Redondeo | Solo en listas calculadas | INV-LPR-R16 a R18 |
| Lista de precios del cliente | No | Solo en terceros marcados como cliente, INV-LPR-R33 a R39 |
| Precio del producto en la lista | No | En COP. Es un precio final, INV-LPR-R19 |

## 8. Criterios de aceptación

| ID | Relacionado con | Dado | Cuando | Entonces |
| --- | --- | --- | --- | --- |
| INV-LPR-CA01 | C01, C02, R04, R05 | Un producto vale 120.000 en Principal | Creo Mayoristas con −10 % y Crédito con +5 % | Vale 108.000 en Mayoristas y 126.000 en Crédito |
| INV-LPR-CA02 | R06 | Existe Mayoristas con −10 % sobre Principal | Cambio el precio en Principal a 130.000 | Mayoristas muestra 117.000 |
| INV-LPR-CA03 | C03, R01, R02, R03 | Un producto no tiene precio en Principal, que es manual | Asigno 120.000 desde la ficha del producto | El detalle de Principal muestra 120.000 para ese producto |
| INV-LPR-CA04 | C04, R03 | Un producto vale 120.000 en Principal | Lo cambio a 125.000 desde el detalle de la lista | La ficha del producto muestra 125.000 |
| INV-LPR-CA06 | R08 | Mayoristas depende de Principal | Intento que Principal dependa de Mayoristas | No se guarda y se explica el motivo |
| INV-LPR-CA07 | C03, R11 | Mayoristas calcula 108.000 para un producto | Elijo Mayoristas en los precios del producto | Veo 108.000 en un campo bloqueado |
| INV-LPR-CA08 | C03, R10 | Mayoristas depende de Principal y el producto no tiene precio en Principal | Elijo Mayoristas e intento editar el precio | El campo no tiene precio y se informa que falta el precio en Principal |
| INV-LPR-CA09 | C03, R12 | Un producto no tiene precio en la lista manual Feria | Elijo Feria, escribo 95.000 y guardo | El producto aparece en Feria con 95.000 |
| INV-LPR-CA10 | C05, R13 | Principal está marcada como lista principal | Abro los precios de un producto | Principal aparece seleccionada con su precio y puedo elegir otra lista |
| INV-LPR-CA11 | C02, R16, R17, R19 | Un producto vale 15.990 en Principal | Consulto una lista con factor −7 % y redondeo a la centena | Su precio final es 14.900 |
| INV-LPR-CA12 | C06, R21 | Un cliente tiene Mayoristas, sin precio para «Filtro», que vale 120.000 en Principal | Consulto el precio de «Filtro» para ese cliente | Veo 120.000, Principal como origen y que falta el precio en Mayoristas |
| INV-LPR-CA13 | C06, R21 | Un producto no tiene precio ni en la lista del cliente ni en la principal | Consulto su precio | Veo «Sin precio definido» |
| INV-LPR-CA14 | C03, R22 | Puedo editar productos, pero no listas | Edito un producto | Puedo cambiar su nombre, pero no sus precios, ni siquiera con una solicitud directa |
| INV-LPR-CA15 | C04, R03 | Tengo permiso y una lista manual con varios productos | Cambio tres precios y agrego un producto en un solo guardado | Los cuatro precios se ven en la lista y en la ficha de cada producto |
| INV-LPR-CA16 | C05, R14, R25 | Principal es la lista principal | Edito Público, marco la casilla y guardo | Público es la única lista principal y la anterior aparece desmarcada |
| INV-LPR-CA17 | C05, R14 | Principal es la lista principal | Dos personas marcan listas distintas casi al mismo tiempo | Al terminar hay una sola lista principal |
| INV-LPR-CA18 | C05, R27 | La empresa no tiene listas | Creo la primera sin marcar la casilla | Queda como lista principal |
| INV-LPR-CA19 | C05, R26 | Principal es la lista principal | La edito e intento quitar la marca | No puedo quitarla y se explica que debo marcar otra lista |
| INV-LPR-CA20 | C05, R23 | «Feria de junio» está vigente del 1 al 30 de junio | La marco como principal y guardo | No se guarda y se pide quitar las fechas; la principal no cambia |
| INV-LPR-CA21 | C05, R23 | Principal es la lista principal | Intento deshabilitarla | No se deshabilita y se pide marcar antes otra lista |
| INV-LPR-CA22 | C07, R34, R35 | Existen Minorista y Mayorista activas y una lista deshabilitada | Creo un tercero y lo marco como cliente | Se habilita el campo y ofrece solo las listas activas |
| INV-LPR-CA23 | C07, R33, R36 | Un cliente tiene Minorista | Cambio su lista a Mayorista desde su ficha | Aparece en los clientes de Mayorista y ya no en los de Minorista |
| INV-LPR-CA24 | C08, R36 | Tres clientes no tienen lista | Los agrego juntos desde Mayorista | La ficha de cada uno muestra Mayorista |
| INV-LPR-CA25 | R37 | Un cliente está en la categoría Mayorista y no tiene lista | Consulto el precio de un producto | Se usa la lista principal, no Mayorista |
| INV-LPR-CA26 | C03, R15 | Ofertas depende de Mayoristas y Mayoristas de Principal, sin precio del producto en Principal | Elijo Ofertas en los precios del producto | El mensaje indica que falta el precio en Principal |
| INV-LPR-CA27 | C07, R39 | Puedo editar terceros, pero no asignar listas | Edito un cliente | Puedo cambiar su teléfono, pero no su lista |
| INV-LPR-CA28 | C08, R40 | De 20 clientes elegidos, 3 tienen Minorista | Los agrego a Mayorista | Veo esos 3 y solo cambian de lista si lo confirmo |
| INV-LPR-CA29 | C07, R38 | Un cliente no tiene lista | Lo guardo con el campo vacío y consulto un precio | Se guarda y se usa la lista principal |
| INV-LPR-CA30 | C04, R24 | Cambio tres precios y uno es negativo | Guardo | Se señala el precio inválido y no cambia ninguno |
| INV-LPR-CA31 | R28, R53 | Principal es la lista principal | Marco Público como principal y consulto su historial | Veo el cambio, con Principal como la anterior |
| INV-LPR-CA32 | R41 | Un producto vale 120.000 en Principal y 108.000 en Mayoristas | Retiro su precio de Principal y confirmo | Queda sin precio en ambas listas |
| INV-LPR-CA33 | C02, R44 | Feria vence el 30 de junio | Creo una lista calculada desde Feria | No se guarda y se explica que Feria tiene vencimiento |
| INV-LPR-CA34 | R45, R46 | Mayoristas depende de Público | Intento ponerle vencimiento a Público o deshabilitarla | No se guarda y se nombra Mayoristas como lista asociada |
| INV-LPR-CA35 | R47 | Mayoristas calcula 108.000 para un producto | Elimino la asociación y elijo conservar los precios | Mayoristas es manual, el producto vale 108.000 y no cambia con Público |
| INV-LPR-CA36 | R48 | Una lista manual tiene precios | La convierto en calculada y confirmo | Muestra los precios calculados, bloqueados, y el historial de cada producto conserva su precio anterior |
| INV-LPR-CA37 | R21, R47 | Mayoristas calcula 108.000 y el producto vale 120.000 en la lista principal | Elimino la asociación y elijo no conservar los precios | El producto queda sin precio en Mayoristas y sus clientes pagan 120.000 |
| INV-LPR-CA38 | R50 | «Filtro» vale 108.000 en la lista manual Feria | Cambio el precio a 105.000 desde el detalle de Feria | El historial de «Filtro» muestra «Feria: de 108.000 a 105.000»; el de Feria no muestra ese cambio |
| INV-LPR-CA39 | R28 | Mayoristas tiene un factor de −10 % sobre Principal | Lo cambio a −12 % | El historial de Mayoristas muestra de −10 % a −12 % y los productos no reciben registros |
| INV-LPR-CA40 | R51 | Una lista manual tiene varios productos | Cambio tres precios en un solo guardado | Cada uno de los tres productos tiene un registro con su precio anterior y nuevo |
| INV-LPR-CA41 | R43 | Otra persona cambió el precio de «Filtro» mientras yo lo editaba | Guardo mi precio | No se sobrescribe; veo el precio actual y decido |
| INV-LPR-CA42 | R49 | Público empieza el 1 de julio | Creo una lista calculada desde Público | No se guarda y se explica que una lista de referencia no tiene fechas |
| INV-LPR-CA43 | R54 | Un cliente tiene Mayorista | Le quito la condición de cliente y después se la devuelvo | Vuelve a usar Mayorista sin asignarla otra vez |
| INV-LPR-CA44 | C08, R22, R39 | No tengo permiso para editar listas ni para asignarlas | Abro el detalle de una lista que puedo consultar | No puedo cambiar sus precios ni sus clientes |
| INV-LPR-CA45 | C02, R07 | Creo una lista calculada | Indico un factor de −100 % | No se guarda y se explica el límite |
| INV-LPR-CA46 | C02, R18, R20 | El cálculo de un producto da 14.850 | La lista redondea a la centena | Su precio es 14.900 |
| INV-LPR-CA47 | C06, R21, R29 | La lista del cliente vence el 30 de junio | Consulto su precio para el 30 de junio y para el 1 de julio | El primero sale de su lista y el segundo de la principal, con el motivo |
| INV-LPR-CA48 | R50, R52 | Mayoristas depende de Principal | Cambio un precio en Principal | El historial del producto muestra el cambio en Principal y ninguno en Mayoristas |
| INV-LPR-CA49 | R42 | Terceros ya usa el historial común | Cambio la lista de un cliente desde Mayorista | El historial del cliente muestra la lista anterior y la nueva |

## 9. Decisiones y preguntas

### Decisiones

| ID | Decisión | Motivo | Fecha |
| --- | --- | --- | --- |
| INV-LPR-D01 | Se rediseña toda la funcionalidad de listas de precios. | Indicado por el solicitante. | 2027-01-02 |
| INV-LPR-D02 | La primera etapa cubre varias listas generales, sin precios especiales ni campañas. | SAP cubre muchos casos; se empieza por los primeros con una base flexible. | 2027-01-02 |
| INV-LPR-D03 | El producto deja de tener precio propio. Reemplaza el precio base de FR-004 y su uso en FR-017 de productos. | Los precios viven en un solo lugar. | 2027-01-02 |
| INV-LPR-D04 | Los precios se asignan desde el producto y desde la lista. Se descartó que la lista fuera solo de consulta. | Indicado por el solicitante. | 2027-01-02 |
| INV-LPR-D05 | Las listas calculadas no admiten precios manuales por producto. Se retiran la propuesta INV-LPR-R09 y su criterio INV-LPR-CA05. | Indicado por el solicitante: el campo queda bloqueado. | 2027-01-02 |
| INV-LPR-D06 | En el producto se trabaja una lista a la vez con un desplegable, no con una tabla de todas las listas. | Indicado por el solicitante. | 2027-01-02 |
| INV-LPR-D07 | Los cambios de estructura, incluida la eliminación del precio base, se hacen con migraciones. No se trasladan los datos existentes. Resuelve INV-LPR-P06 y P08. | El sistema todavía no se usa en producción. Se descartó ajustar las bases directamente. | 2027-01-02 |
| INV-LPR-D08 | El redondeo busca que el cliente pague un valor redondeado. | Indicado por el solicitante. | 2027-01-02 |
| INV-LPR-D09 | En esta etapa los precios se tratan como finales. El IVA por producto queda para otra feature. Resuelve INV-LPR-P05 y P07. | El sistema todavía no permite configurar el IVA de cada producto. | 2027-01-02 |
| INV-LPR-D10 | El cálculo sobre el costo del producto se documenta, pero no se implementa en esta etapa. La configuración de la lista debe permitir añadirlo después. | Indicado por el solicitante. | 2027-01-02 |
| INV-LPR-D11 | La lista principal reemplaza al precio base cuando la lista del cliente no aplica. Resuelve INV-LPR-P03. | Conserva el comportamiento actual con una lista. | 2027-01-02 |
| INV-LPR-D12 | El permiso para editar listas controla los precios en todas las vistas. Desde el producto se edita uno a uno y desde la lista, varios a la vez. Resuelve INV-LPR-P04. | Indicado por el solicitante. | 2027-01-02 |
| INV-LPR-D13 | La lista principal se elige con una casilla y marcar una desmarca la anterior. | Indicado por el solicitante como condición importante. | 2027-01-02 |
| INV-LPR-D14 | Siempre hay una lista principal desde que se crea la primera. Resuelve INV-LPR-P10. | Evita productos sin lista por defecto y clientes sin precio. | 2027-01-02 |
| INV-LPR-D15 | Se conserva la vigencia opcional, también para promociones. Ventas definirá cómo elige el sistema la lista que aplica. | Indicado por el solicitante. | 2027-01-02 |
| INV-LPR-D17 | La lista principal no se deshabilita ni vence. | Evita que los clientes sin lista se queden sin precio. | 2027-01-02 |
| INV-LPR-D18 | La lista se asigna directamente al cliente, desde el tercero o desde la lista. Se descartó hacerlo por categoría y se retiran INV-LPR-R30 a R32 y D16. Resuelve INV-LPR-P11. | La jerarquía de categorías añade complejidad innecesaria. | 2027-01-02 |
| INV-LPR-D19 | La lista asignada es un dato propio del tercero, no una relación en una tabla intermedia. | Indicado por el solicitante. Es como lo resuelve SAP Business One, donde la lista está en la ficha del socio de negocio ([OCRD](https://help.sap.com/doc/089315d8d0f8475a9fc84fb919b501a3/10.0/en-US/SDKHelp/OCRD.html), campo `ListNum`). | 2027-01-02 |
| INV-LPR-D20 | Se elimina la tabla que hoy relaciona clientes y listas, sin trasladar sus asignaciones. | La lista asignada pertenece al cliente, no al inventario, y el sistema todavía no se usa en producción. | 2027-01-02 |
| INV-LPR-D21 | Se aprueban las reglas de asignación a clientes (R38 a R40) y de cálculo (R05 a R08, R15 y R18), con el ejemplo de redondeo. | Aprobado por el solicitante. | 2027-01-02 |
| INV-LPR-D22 | Una lista de referencia no vence ni se deshabilita mientras otra dependa de ella. Se descartó que siguiera calculando deshabilitada. Resuelve INV-LPR-P13. | Indicado por el solicitante. | 2027-01-02 |
| INV-LPR-D23 | El tipo de una lista se puede cambiar con confirmación. Resuelve INV-LPR-P12. | Aprobado por el solicitante. | 2027-01-02 |
| INV-LPR-D24 | Al no conservar los precios, los productos quedan sin precio y no en $0. Resuelve INV-LPR-P14. | $0 es un precio válido y se cobraría. | 2027-01-02 |
| INV-LPR-D25 | Se aprueban las reglas R24, R41, R43 y R49, los permisos y estados actuales de listas, y los avisos accesibles. | Aprobado por el solicitante. | 2027-01-02 |
| INV-LPR-D26 | Los precios se registran en el historial del producto y la cabecera en el de la lista. Resuelve INV-LPR-P15. | Indicado por el solicitante como excepción. Cambia el acuerdo anterior de registrar las tarifas en la lista. | 2027-01-02 |
| INV-LPR-D27 | Se aprueban R42 y R51 a R54: registros por producto, sin recalculados, cabecera en la lista, asignación en el tercero y lista conservada al dejar de ser cliente. | Aprobado por el solicitante. | 2027-01-02 |
| INV-LPR-D28 | Se aprueba el documento completo, incluidos sus criterios de aceptación. | Aprobado por el solicitante. | 2027-01-02 |

### Preguntas abiertas

| ID | Pregunta | Afecta a | ¿Bloquea? | Quién responde |
| --- | --- | --- | --- | --- |
| INV-LPR-P02 | ¿Cuántos productos tiene normalmente una lista? | INV-LPR-C04 | No | Solicitante |
| INV-LPR-P09 | Para la etapa futura: ¿qué costo se usa y la ganancia mínima se mide sobre el costo o sobre el precio de venta? | INV-LPR-D10 | No | Solicitante y contabilidad |

## Datos existentes

El sistema todavía no se usa en producción. No se requiere conservar ni trasladar los precios base actuales (INV-LPR-D07) ni las listas asignadas hoy a los clientes (INV-LPR-D20). Ambos datos se vuelven a registrar.

## Efecto en otros módulos

| Módulo o feature | Qué necesita o qué cambia | ¿Existe hoy? |
| --- | --- | --- |
| Productos | Pierde el precio base. El alta, la edición, la ficha y el listado toman los precios de las listas. Este documento reemplaza lo que lo contradiga en FR-004, FR-014, FR-016 y FR-017 de su especificación, como la prohibición de porcentajes | Sí |
| Historial de cambios | Debe admitir la excepción INV-LPR-D26. Ver TRV-HIS-R15 y R20 | Definido, pendiente de implementación |
| Ventas | Usará INV-LPR-R21 para obtener el precio | No |
| Terceros | El alta, la edición y la ficha muestran la lista del cliente. Las categorías no cambian. La lista pertenece a otro módulo, por lo que ingeniería debe definir cómo comprobar que existe y está activa | La asignación existe, pero solo desde la lista |

## Informes y cálculos

Ejemplo validado por el solicitante el 2027-01-02, con factor −7 % y redondeo a la centena:

| Paso | Valor |
| --- | --- |
| Precio final en Principal | 15.990,00 |
| Con el factor −7 % | 14.870,70 |
| Precio final redondeado en la lista calculada | 14.900,00 |

## Expectativas de experiencia de uso

- En los precios del producto hay un desplegable de listas y un campo con el precio de la lista elegida.
- El solicitante sugiere mostrar el motivo de un precio faltante al pasar el cursor o intentar editar. El mensaje también debe poder consultarse con teclado y en pantallas táctiles.

## Restricciones del solicitante

- No almacenar precios en la tabla de productos (`product`) y eliminar de ella el campo `base_price`.
- Separar la lista y su configuración (`price_list`) del detalle de precios por producto (`price_list_item`), de forma similar a `OPLN` e `ITM1` en SAP Business One.
- Crear un registro en `price_list_item` al asignar un precio en una lista manual.
- Hacer los cambios de estructura, incluida la eliminación de `base_price`, con migraciones. No migrar los datos existentes.
- Guardar la lista asignada en la tabla del tercero (`third_parties.third_party`), no en una tabla intermedia.
- Eliminar `inventory.customer_price_list`, que hoy guarda esa asignación, sin migrar sus datos.
- Adaptar la excepción de precios al contrato del contenido JSON del historial (`docs/change-history.md` del repositorio backend, rama `feature/change-history`). El registro pertenece al producto e identifica la lista y el precio anterior y nuevo.

Ejemplo orientativo del contenido para un precio que pasa de 108.000 a 105.000. Ingeniería define la forma final:

```json
{
  "mode": "DIRECT",
  "header": {},
  "lines": [
    {
      "id": "<id de la lista>",
      "type": "price",
      "priceListName": "Feria",
      "operation": "UPDATE",
      "amount": { "origin": "USER", "before": "108000.00", "after": "105000.00" }
    }
  ]
}
```
