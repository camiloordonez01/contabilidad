# Bodegas

## 1. Estado y fuentes

- **Estado:** Listo para ingeniería
- **Actualización:** 2026-12-31
- **Aprobación:** Felipe Ordoñez, solicitante, 2026-12-31
- **Módulo:** Inventario, todavía sin documento de módulo
- **Prefijo de identificadores:** INV-BOD
- **Fuentes:** Solicitud del 2026-12-31; [borrador MVP](../../../borrador%20funcionalidades%20MVP.md), sección «Inventario > Bodegas»; [sedes](../../../specs/003-gestionar-sedes/spec.md); [productos](../../../specs/004-gestionar-productos/spec.md)
- **Especificación de ingeniería:** Pendiente

## 2. Problema y objetivo

La empresa puede registrar sus sedes y productos, pero no los lugares donde guarda la mercancía. Sin ellos no es posible definir existencias, traslados ni entradas y salidas.

Con esta feature, la empresa mantiene un catálogo de bodegas. Cada bodega tiene un identificador elegido por la empresa y pertenece a una sola sede. Habrá funcionado cuando la empresa pueda registrar todas las bodegas de cada sede y reconocer cada una sin ambigüedad.

## 3. Alcance

### Incluye

| ID | Capacidad | Resultado esperado |
| --- | --- | --- |
| INV-BOD-C01 | Listar, buscar y filtrar bodegas | Se encuentran las bodegas de la sede elegida o de toda la empresa, con su sede y su estado |
| INV-BOD-C02 | Crear una bodega | La bodega queda registrada y activa en la sede elegida |
| INV-BOD-C03 | Ver una bodega | Se consultan todos sus datos, su estado y el estado de su sede |
| INV-BOD-C04 | Editar una bodega | Sus datos quedan actualizados dentro de los límites de INV-BOD-R06 |
| INV-BOD-C05 | Deshabilitar y reactivar una bodega | Deja de estar disponible para operaciones nuevas, o vuelve a estarlo, sin perder su información |
| INV-BOD-C06 | Eliminar una bodega sin uso | La bodega desaparece definitivamente y su identificador queda libre |

### No incluye

- Cuenta contable de la bodega: queda para cuando exista el plan de cuentas (INV-BOD-D05).
- Existencias, movimientos, traslados, entradas/salidas y re-costeo: corresponden a otras features de Inventario.
- Ubicaciones internas, como pasillos o estantes: el borrador MVP las deja para una segunda versión.
- Importación y exportación de bodegas en archivos: no hacen falta en esta entrega (INV-BOD-D15).
- Permisos distintos según la sede: hoy no existe la asignación de personas a sedes (INV-BOD-D09).

## 4. Actores y permisos

Cada acción se concede por separado. Una misma persona puede tener varios de estos permisos.

| Actor | Puede | No puede o límite |
| --- | --- | --- |
| Persona con permiso de consulta | INV-BOD-C01 y C03 | No modifica bodegas |
| Persona con permiso de creación | INV-BOD-C02 | No edita, cambia el estado ni elimina |
| Persona con permiso de edición | INV-BOD-C04 | No cambia el estado ni elimina |
| Persona con permiso de cambio de estado | INV-BOD-C05 | No edita ni elimina |
| Persona con permiso de eliminación | INV-BOD-C06 | Solo bodegas sin uso (INV-BOD-R07) |
| Persona sin permiso de consulta | Nada | No ve las bodegas, tampoco mediante un enlace directo |

Los permisos valen para todas las sedes de la empresa y nunca para bodegas de otra empresa.

## 5. Flujos

### INV-BOD-F01 — Consultar bodegas

- **Capacidades:** INV-BOD-C01, INV-BOD-C03
- **Condición inicial:** La persona tiene permiso de consulta.
- **Pasos:**
  1. Abre Bodegas dentro de Inventario.
  2. El sistema muestra las bodegas de la sede elegida en la cabecera del menú. Con «Toda la compañía», muestra las de todas las sedes y permite filtrar por sede.
  3. La persona busca por identificador o nombre, o filtra por estado.
  4. Abre una bodega para ver su ficha.
- **Resultado:** Se identifica la bodega, su sede y si se puede usar en operaciones nuevas.
- **Excepciones:** Si la sede no tiene bodegas, se informa y se ofrece crear una a quien tenga permiso. Si la búsqueda no encuentra resultados, se informa y se puede limpiar. Las bodegas de una sede inactiva se consultan con «Toda la compañía» y se distingue que su sede está inactiva.

### INV-BOD-F02 — Crear una bodega

- **Capacidades:** INV-BOD-C02
- **Condición inicial:** La persona tiene permiso de creación y existe al menos una sede activa.
- **Pasos:**
  1. Inicia la creación. Si hay una sede elegida en la cabecera, el sistema la propone.
  2. Indica sede, identificador, nombre y, si lo desea, descripción.
  3. Confirma y el sistema comprueba los datos.
- **Resultado:** La bodega queda activa y aparece en el listado de su sede.
- **Excepciones:** Si falta un dato obligatorio, el formato no es válido o el identificador o el nombre ya están en uso, se señala el dato por corregir y se conserva lo escrito. Si no hay sedes activas, se explica que primero se necesita una.

### INV-BOD-F03 — Editar una bodega

- **Capacidades:** INV-BOD-C04
- **Condición inicial:** La persona tiene permiso de edición.
- **Pasos:**
  1. Abre la bodega e inicia la edición.
  2. Cambia nombre o descripción. Si la bodega no tiene movimientos, también puede cambiar sede e identificador.
  3. Confirma y el sistema comprueba los datos.
- **Resultado:** La ficha muestra los datos nuevos y sigue siendo la misma bodega.
- **Excepciones:** Si tiene movimientos, la sede y el identificador se muestran como fijos y se explica el motivo. Si recibe su primer movimiento mientras se edita, no se guarda el cambio de sede o identificador y se informa. Si el nombre ya existe en la sede de destino, no se guarda el cambio.

### INV-BOD-F04 — Deshabilitar o reactivar una bodega

- **Capacidades:** INV-BOD-C05
- **Condición inicial:** La persona tiene permiso de cambio de estado.
- **Pasos:**
  1. Elige deshabilitar o reactivar la bodega.
  2. El sistema explica el efecto y pide confirmar.
- **Resultado:** El estado cambia y se conservan los datos y el historial.
- **Excepciones:** Si tiene existencias, no se deshabilita y se indica que primero hay que vaciarla. Si se reactiva una bodega cuya sede está inactiva, queda activa, pero se advierte que no se podrá usar hasta reactivar la sede.

### INV-BOD-F05 — Eliminar una bodega

- **Capacidades:** INV-BOD-C06
- **Condición inicial:** La persona tiene permiso de eliminación.
- **Pasos:**
  1. Elige eliminar la bodega.
  2. El sistema advierte que la eliminación es definitiva y pide confirmar.
- **Resultado:** La bodega deja de existir y su identificador puede asignarse a otra.
- **Excepciones:** Si tiene movimientos, no se elimina y se explica que solo se puede deshabilitar.

## 6. Reglas de negocio

| ID | Regla | Estado |
| --- | --- | --- |
| INV-BOD-R01 | Toda bodega pertenece a una sola sede de la misma empresa. | Acordado |
| INV-BOD-R02 | Una sede puede tener ninguna, una o muchas bodegas. | Acordado |
| INV-BOD-R03 | La empresa asigna el identificador según su criterio; el sistema no lo genera. | Acordado |
| INV-BOD-R04 | El identificador admite solo letras, números y guion, sin espacios. | Acordado |
| INV-BOD-R05 | El identificador no se repite en toda la empresa, aunque las bodegas sean de sedes distintas o estén deshabilitadas. Mayúsculas y minúsculas se consideran iguales. | Acordado |
| INV-BOD-R06 | La sede y el identificador se pueden cambiar solo mientras la bodega no tenga movimientos de inventario. | Acordado |
| INV-BOD-R07 | Una bodega sin movimientos se puede eliminar definitivamente y su identificador queda libre. Con movimientos, solo se puede deshabilitar. | Acordado |
| INV-BOD-R08 | Desactivar o reactivar una sede no cambia el estado de sus bodegas. | Acordado |
| INV-BOD-R09 | Mientras la sede esté inactiva, no se pueden hacer operaciones de inventario con sus bodegas, aunque estén activas. | Acordado |
| INV-BOD-R10 | La ficha de una bodega se puede editar, deshabilitar, reactivar o eliminar aunque su sede esté inactiva, con las demás reglas de este documento. | Acordado |
| INV-BOD-R11 | Una bodega deshabilitada no se puede usar en operaciones de inventario nuevas. | Acordado |
| INV-BOD-R12 | No se puede deshabilitar una bodega con existencias. | Acordado |
| INV-BOD-R13 | El nombre no se repite dentro de la misma sede, pero sí puede repetirse en sedes distintas. | Acordado |
| INV-BOD-R14 | El listado muestra las bodegas de la sede elegida en la cabecera o, con «Toda la compañía», las de todas las sedes. | Acordado |
| INV-BOD-R15 | Al crear una bodega o cambiarla de sede, solo se puede elegir una sede activa. | Acordado |
| INV-BOD-R16 | Al comparar nombres no se distinguen mayúsculas de minúsculas y se cuentan las bodegas deshabilitadas. | Acordado |
| INV-BOD-R17 | El identificador debe tener al menos una letra o un número; no admite tildes ni «ñ». | Acordado |
| INV-BOD-R18 | Una bodega deshabilitada se puede editar sin reactivarla. | Acordado |

## 7. Información requerida

| Dato | Obligatorio | Condiciones o validaciones de negocio |
| --- | --- | --- |
| Sede | Sí | Una sola, de la misma empresa. Cambio limitado por INV-BOD-R06 |
| Identificador | Sí | Lo define la empresa. Hasta 10 caracteres: letras, números y guion. Único en la empresa. Ejemplo: «BOD-01». Cambio limitado por INV-BOD-R06 |
| Nombre | Sí | Hasta 60 caracteres. Único dentro de la sede. Se puede cambiar siempre. Ejemplo: «Principal» |
| Descripción | No | Hasta 250 caracteres. Se puede cambiar siempre. Ejemplo: «Repuestos de alta rotación, segundo piso» |
| Estado | Sí | Activa o deshabilitada. Toda bodega nueva comienza activa |

## 8. Criterios de aceptación

| ID | Relacionado con | Dado | Cuando | Entonces |
| --- | --- | --- | --- | --- |
| INV-BOD-CA01 | C02, R01, R02, R03 | La sede Norte ya tiene la bodega «BOD-01» | Creo «BOD-02», llamada «Repuestos», en Norte y sin descripción | Queda activa y Norte tiene dos bodegas |
| INV-BOD-CA02 | C02, R05 | Existe «BOD-01» en Norte | Intento crear «bod-01» en Sur | No se crea y se indica que el identificador ya está en uso, incluso si la primera está deshabilitada |
| INV-BOD-CA03 | C02, R04 | Estoy creando una bodega | Escribo «BOD 01», «BOD/01» o un identificador de 11 caracteres | No se crea y se indica el formato o la longitud permitida |
| INV-BOD-CA04 | C02, R13 | Norte tiene una bodega «Principal» | Creo otra «Principal» en Sur y después intento crear otra en Norte | La de Sur se crea y la de Norte se rechaza |
| INV-BOD-CA05 | C04, R06 | «BOD-01» no tiene movimientos | Cambio su sede a Sur y su identificador a «SUR-01» | La misma bodega aparece en Sur con el nuevo identificador |
| INV-BOD-CA06 | C04, R06 | «BOD-01» tiene movimientos | La edito | Puedo cambiar nombre y descripción, pero no sede ni identificador, y veo el motivo |
| INV-BOD-CA07 | C06, R07 | «BOD-03» no tiene movimientos | Confirmo su eliminación | Desaparece y puedo crear otra bodega con «BOD-03» |
| INV-BOD-CA08 | C06, R07 | «BOD-01» tiene movimientos | Intento eliminarla | No se elimina y se indica que solo se puede deshabilitar |
| INV-BOD-CA09 | C05, R12 | «BOD-01» tiene 20 unidades de un producto | Intento deshabilitarla | Sigue activa y se indica que primero hay que vaciarla |
| INV-BOD-CA10 | C05, R11 | «BOD-02» está activa y no tiene existencias | La deshabilito y luego la reactivo | Deja de ofrecerse para operaciones nuevas y después vuelve a ofrecerse con los mismos datos |
| INV-BOD-CA11 | R08, R09 | Norte tiene «BOD-01» activa y «BOD-02» deshabilitada | Se desactiva y luego se reactiva Norte | Mientras está inactiva, ninguna se puede usar en operaciones. Ambas conservan siempre su estado y, al reactivar Norte, solo «BOD-01» vuelve a poder usarse |
| INV-BOD-CA12 | C04, R10 | Norte está inactiva y «BOD-03» no tiene movimientos | Cambio «BOD-03» a Sur, que está activa | El cambio se guarda y la bodega se puede usar en operaciones |
| INV-BOD-CA13 | C01, R14 | Norte y Sur tienen bodegas | Elijo Norte y después «Toda la compañía» | Primero veo solo las de Norte y después las de ambas, con su sede |
| INV-BOD-CA14 | C01, C03 | Tengo solo permiso de consulta | Abro el listado y una ficha | Veo los datos, pero no puedo crear, editar, cambiar el estado ni eliminar |
| INV-BOD-CA15 | C01, C03 | Existe una bodega de otra empresa | Intento abrirla con un enlace directo | No obtengo ninguno de sus datos |
| INV-BOD-CA16 | C02, C04, R15 | Sur está inactiva | Creo una bodega o cambio una de sede | Sur no se puede elegir |
| INV-BOD-CA17 | C02, R16 | Norte tiene deshabilitada la bodega «Principal» | Intento crear «principal» en Norte | No se crea y se indica que el nombre ya está en uso |
| INV-BOD-CA18 | C02, R17 | Estoy creando una bodega | Escribo «---» o «BODEGÓN» como identificador | No se crea y se indica el formato permitido |
| INV-BOD-CA19 | C04, R18 | «BOD-02» está deshabilitada | Cambio su descripción | El cambio se guarda y sigue deshabilitada |

## 9. Decisiones y preguntas

### Decisiones

| ID | Decisión | Motivo | Fecha |
| --- | --- | --- | --- |
| INV-BOD-D01 | Una bodega pertenece a una sola sede. | Indicado por el solicitante. | 2026-12-31 |
| INV-BOD-D02 | La bodega tiene identificador, nombre y descripción como datos separados. | El solicitante prefirió un nombre corto y una descripción aparte. | 2026-12-31 |
| INV-BOD-D03 | El identificador es único en toda la empresa. | Señala una sola bodega en traslados e informes entre sedes. Se descartó la unicidad por sede. | 2026-12-31 |
| INV-BOD-D04 | El identificador admite letras, números y guion, sin distinguir mayúsculas. | Permite códigos como «BOD-01» y evita variantes casi iguales. | 2026-12-31 |
| INV-BOD-D05 | La cuenta contable queda fuera de esta entrega. | El plan de cuentas no está definido. | 2026-12-31 |
| INV-BOD-D06 | La sede y el identificador quedan fijos cuando la bodega tiene movimientos. | Permite corregir errores iniciales sin alterar informes por sede ni documentos emitidos. | 2026-12-31 |
| INV-BOD-D07 | Se puede eliminar una bodega que nunca se usó. | El solicitante lo prefirió a permitir solo deshabilitarla, como ocurre en Productos. | 2026-12-31 |
| INV-BOD-D08 | La desactivación de la sede no modifica el estado de sus bodegas. | La sede inactiva ya impide usar lo que depende de ella; no hace falta cambiar cada bodega. | 2026-12-31 |
| INV-BOD-D09 | Hay un permiso por acción, válido para todas las sedes. | Sigue el modelo de Productos y permite reservar la eliminación. Se descartó limitar por sede. | 2026-12-31 |
| INV-BOD-D10 | Una bodega con existencias no se puede deshabilitar. | Evita dejar mercancía inmovilizada. Se descartó permitirlo con advertencia. | 2026-12-31 |
| INV-BOD-D11 | El nombre es único dentro de la sede. | Permite nombres habituales, como «Principal», en varias sedes. | 2026-12-31 |
| INV-BOD-D12 | El listado sigue la sede elegida en la cabecera. | Las bodegas dependen de una sede, a diferencia del catálogo de productos. | 2026-12-31 |
| INV-BOD-D13 | La ficha se puede modificar con la sede inactiva. | La restricción solo alcanza a las operaciones de inventario; permite pasar una bodega sin movimientos a otra sede. | 2026-12-31 |
| INV-BOD-D14 | Los máximos son 10 caracteres para el identificador, 60 para el nombre y 250 para la descripción, que es opcional. | El solicitante prefirió límites compactos. | 2026-12-31 |
| INV-BOD-D15 | No se importan ni exportan bodegas en esta entrega. | Suelen ser pocas y el borrador MVP no lo pide. | 2026-12-31 |
| INV-BOD-D16 | Se aprueban las reglas INV-BOD-R15 a INV-BOD-R18, propuestas durante la definición. | Completan los casos de sede inactiva, comparación de nombres, formato del identificador y edición de bodegas deshabilitadas. | 2026-12-31 |

### Preguntas abiertas

No hay preguntas abiertas.

## Estados y transiciones

| Desde | Acción | Hacia | Quién y condiciones | Efectos |
| --- | --- | --- | --- | --- |
| — | Crear | Activa | Permiso de creación | Disponible para operaciones si su sede está activa |
| Activa | Deshabilitar | Deshabilitada | Permiso de cambio de estado; sin existencias | No disponible para operaciones nuevas |
| Deshabilitada | Reactivar | Activa | Permiso de cambio de estado | Disponible para operaciones si su sede está activa |
| Activa o deshabilitada | Eliminar | Eliminada, sin retorno | Permiso de eliminación; sin movimientos | El identificador queda libre |

Una bodega se puede usar en operaciones nuevas solo si ella y su sede están activas.

## Efecto en otros módulos

| Módulo o feature | Qué necesita o qué cambia | ¿Existe hoy? |
| --- | --- | --- |
| Sedes | Aporta las sedes y su estado. Su comportamiento al desactivarse no cambia | Sí |
| Productos | Sin cambios: el catálogo sigue siendo común a la empresa y no guarda bodega ni cantidades | Sí |
| Existencias y movimientos | Deben permitir saber si una bodega tiene existencias o movimientos y respetar INV-BOD-R09 y R11. Hasta entonces, ninguna bodega tiene existencias ni movimientos; los criterios CA06, CA08 y CA09 se podrán comprobar de extremo a extremo cuando existan | No |
| Traslados, entradas/salidas, compras y ventas | Usarán bodegas activas de sedes activas | No |
| Contabilidad | Cuando exista el plan de cuentas, se definirá la cuenta de inventario de la bodega | No |
