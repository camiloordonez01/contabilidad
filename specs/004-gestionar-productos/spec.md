# Feature Specification: Inventario > Productos

**Feature Branch**: `feature/branches` (rama de trabajo al especificar)

**Created**: 2026-12-29

**Status**: Draft

**Input**: [Borrador de funcionalidades del MVP, Inventario > Productos](../../borrador%20funcionalidades%20MVP.md) y precisiones del solicitante sobre catálogo general, campos personalizados, clientes, ubicación e imágenes.

Una persona en mostrador debe poder encontrar el artículo o servicio correcto, confirmar su identidad y saber qué precio ofrecer al cliente. El catálogo es común a la empresa. Todas las empresas usan la misma ficha general. Si un producto necesita información adicional, quien lo registra puede añadir campos personalizados sin configurar una industria.

## Clarifications

### Session 2026-12-29

- Q: ¿Cómo debería asignarse la referencia interna al crear un producto? → A: Es opcional. El producto puede existir sin referencia y el sistema no la genera automáticamente.
- Q: ¿Cómo deberían gestionarse las unidades de medida disponibles al crear un producto? → A: Todas las empresas eligen de un catálogo predefinido de unidades de medida que no pueden modificar.
- Q: ¿Pueden repetirse el nombre y la referencia interna? → A: Sí, juntos o por separado, incluso sin referencia. El código automático distingue las fichas.
- Q: ¿Debe ser obligatorio ingresar un precio base al crear un producto? → A: Es opcional. Si hay una tarifa aplicable se usa aunque falte el precio base. Si faltan ambos, se muestra «Sin precio definido».
- Q: ¿Cómo se definen los precios dentro de una lista? → A: Se ingresa manualmente un precio fijo por producto en cada lista, independiente del precio base.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Registrar y mantener el catálogo (Priority: P1)

Como responsable de catálogo quiero distinguir cada presentación comercial y mantener actualizada su ficha sin alterar existencias ni generar asientos.

**Por qué es prioritaria**. Identificar el producto y su unidad hace posible reutilizarlo después en compras y ventas.

**Prueba independiente**. Con una empresa vacía, dar de alta un líquido por litro, un servicio por hora y un filtro por unidad. Cerrar y volver a abrir las tres fichas.

**Escenarios de aceptación**

1. **Dado** el catálogo vacío, **cuando** registro un artículo y un servicio solo con tipo, nombre y unidad elegida del catálogo predefinido, **entonces** veo ambas fichas activas sin referencia ni código de barras y con «Sin precio definido» en el listado y la ficha. Puedo añadir o retirar la referencia después sin cambiar la identidad de la ficha. El selector de unidad solo admite opciones del catálogo y la unidad queda fija al guardar.
2. **Dado** un artículo con ubicación «Pasillo B / arriba, junto a caja», **cuando** edito el texto y cambio de sede, **entonces** veo el mismo valor actualizado y el aviso de alcance empresarial. Un servicio nunca exige ubicación.
3. **Dado** «Filtro» con referencia «FT-01», **cuando** registro otra ficha idéntica y dos sin referencia, **entonces** cada una recibe un código distinto. Puedo quitar la referencia sin cambiar el código. Repetir un código de barras informado produce un conflicto incluso si la ficha previa está deshabilitada.
4. **Dado** un producto con asociaciones, **cuando** confirmo su deshabilitación, **entonces** deja de aparecer en activos y en nuevas selecciones, sigue consultable por estado y al reactivarlo recupero la misma ficha y sus asociaciones. Si cambia el conjunto de vínculos antes de confirmar, la ficha sigue activa hasta que revise y confirme el impacto actualizado.

---

### User Story 2 - Identificar productos por código, referencia, características y fotos (Priority: P1)

Como vendedor quiero distinguir productos de nombre similar y consultar sus fotos y características antes de ofrecerlos.

**Por qué es prioritaria**. El nombre puede repetirse entre presentaciones. El código, la referencia, la imagen y los detalles de cada ficha ayudan a elegir la correcta.

**Prueba independiente**. Preparar dos productos llamados «Botella térmica» con referencias BT-01 y BT-02, fotos distintas y el campo personalizado Capacidad con valores «500 ml» y «750 ml». Asignar el código de barras «00127» a BT-02. Incluir un servicio sin imágenes ni campos adicionales. Buscar desde escritorio y móvil.

**Escenarios de aceptación**

1. **Dados** los dos productos, **cuando** busco «botella», **entonces** veo ambas referencias, marca si existe y miniatura. Puedo abrir cada ficha y volver a los mismos resultados. Al buscar «00127» aparece primero BT-02.
2. **Dadas** las dos capacidades, **cuando** busco «750 ml», **entonces** encuentro BT-02, veo «Capacidad · 750 ml» como coincidencia y puedo confirmarla en la ficha. BT-01 queda fuera del resultado.
3. **Dada** una ficha con dos fotos, **cuando** amplío la segunda y la elijo como principal, **entonces** veo la imagen completa sin deformación y la nueva miniatura al guardar. Si retiro esa foto, queda principal la restante.
4. **Dado** un servicio sin foto ni campos personalizados, **cuando** lo busco por nombre, **entonces** lo encuentro con un indicador de imagen ausente. Si falla una foto de un artículo puedo consultar los demás datos y reintentar verla.

---

### User Story 3 - Consultar y administrar el precio por cliente (Priority: P1)

Como responsable comercial quiero asignar una lista a varios clientes y comprobar desde la ficha del producto el importe final que corresponde a cada uno.

**Por qué es prioritaria**. Quien atiende debe poder explicar de dónde salió el precio, incluso si falta una tarifa especial.

**Prueba independiente**. Preparar un artículo de precio base 120 000 COP. Crear la lista Talleres con vigencia del 1 al 30 de junio de 2027 e ingresar manualmente 105 000 COP para ese artículo. Asignarla a dos clientes y dejar un tercero sin lista.

**Escenarios de aceptación**

1. **Dados** los tres clientes, **cuando** consulto el 1 o el 30 de junio, **entonces** los dos asociados reciben 105 000 COP con origen Talleres. El tercero y la consulta sin cliente muestran 120 000 COP como base. Todos son importes finales.
2. **Dada** la asociación a Talleres, **cuando** consulto antes o después de la vigencia, deshabilito la lista o retiro el artículo de ella, **entonces** veo 120 000 COP y el motivo correspondiente. Si la tarifa válida es cero, veo cero. Con Talleres vigente y la tarifa restablecida en 105 000 COP, cambiar la base a 130 000 COP o retirarla mantiene los 105 000 COP para el cliente asociado. El cliente sin lista ve primero 130 000 COP y después «Sin precio definido».
3. **Dado** un cliente ya asociado, **cuando** sustituyo su lista previa confirmación o retiro la asociación, **entonces** su siguiente consulta refleja la nueva regla sin afectar al otro cliente. Cancelar conserva el precio anterior. Si alguien cambia la lista de origen o destino mientras reviso la operación, esta se detiene y puedo volver a confirmar con los datos actuales.
4. **Dada** una lista en edición, **cuando** repito un producto, invierto las fechas o ingreso un importe negativo, **entonces** se indica el error y sigue vigente la última versión guardada.
5. **Dado** un cambio de cliente, **cuando** falla la consulta, **entonces** se retira el precio anterior del resultado y se ofrece reintentar sin presentar un importe como aplicable.
6. **Dada** una tarifa de 105 000 COP que hoy cambio a 125 000 COP, **cuando** vuelvo a consultar para el 15 de junio de 2027, **entonces** veo 125 000 COP de Talleres aunque supere la base. La fecha comprueba vigencia sobre los datos actuales y no recupera la tarifa anterior.

---

### User Story 4 - Organizar el catálogo según la actividad (Priority: P2)

Como responsable de catálogo quiero clasificar productos y describir características propias de mi negocio.

**Por qué tiene esta prioridad**. Las clasificaciones mejoran la búsqueda y pueden incorporarse después del alta básica.

**Prueba independiente**. En una empresa de textiles crear la categoría Telas y las etiquetas Lavable y Exterior. Registrar «Ancho = 150 cm» y «Composición = algodón» en una ficha.

**Escenarios de aceptación**

1. **Dada** la ficha, **cuando** guardo la clasificación y los campos personalizados y filtro por Telas y Lavable, **entonces** encuentro el producto y veo Ancho y Composición con sus valores.
2. **Dada** una etiqueta en uso, **cuando** cambio su nombre y la deshabilito, **entonces** la asociación conserva el nuevo nombre y su estado. Puedo retirarla, pero solo volver a asignarla tras reactivarla. La misma regla aplica a categorías. Si otra persona sustituye un producto vinculado por otro antes de la confirmación, debo revisar el impacto de nuevo aunque el total sea idéntico.
3. **Dado** el campo personalizado Ancho, **cuando** agrego « ancho » en la misma ficha, **entonces** debo corregir la repetición. Otra ficha puede usar Ancho con un valor diferente.
5. **Dada** la rama Textiles / Telas, **cuando** asigno Telas a un producto y filtro por Textiles, **entonces** encuentro la ficha. Al mover Telas se actualiza la ruta. Al deshabilitar el nuevo padre se muestra el impacto de toda la rama y se conservan las asignaciones.
4. **Dado** un servicio sin campos personalizados, **cuando** añado «Duración = 45 minutos», lo cambio a «60 minutos» y finalmente lo retiro, **entonces** cada guardado se refleja al reabrir la ficha. Al retirar el último campo desaparece la sección de la vista de consulta y las demás fichas quedan intactas.

### Edge Cases

- Las altas simultáneas con nombre y referencia iguales reciben códigos diferentes. Si comparten código de barras informado solo se guarda una.
- Si otra persona cambia el producto, la lista o la asignación antes de guardar, se conserva la versión vigente y se ofrece revisar el conflicto. Reintentar un guardado ya aplicado no duplica registros. Revisar y confirmar una propuesta actualizada constituye una operación nueva.
- Si se rechaza la sexta foto o falla una carga, se identifica la imagen afectada. Se puede reintentar o retirarla antes de guardar sin perder las demás ni publicar cambios parciales.
- Si el contacto deja de ser cliente activo, su asociación queda sin efecto. Si recupera esa condición, se vuelve a evaluar la lista conservada. El cambio de estado por sí solo nunca borra el vínculo.
- Si se pierde el acceso o cambia la empresa, se retiran datos, fotos y precios del contexto anterior y se bloquea todo envío pendiente de ese contexto.
- Si se añade un campo personalizado con nombre o valor en blanco, se puede completar o retirar antes de guardar. No se exigen campos adicionales a otros productos de la misma categoría.

## Requirements *(mandatory)*

### Functional Requirements

#### Empresa y acceso

- **FR-001**. Limitar productos, fotos, clasificaciones, listas y asociaciones a la empresa autorizada en cada consulta y cambio, incluso por enlace directo. Una sede seleccionada muestra «El catálogo y los precios aplican a toda la compañía». Cambiar de sede no duplica ni filtra el catálogo.
- **FR-002**. Exigir lectura del área correspondiente y permiso explícito vigente para cada acción de creación, edición o cambio de estado de productos, clasificaciones y listas. La edición de producto incluye imágenes y campos personalizados. Consultar el precio por cliente exige lectura de productos y clientes y permiso de consulta comercial. Gestionar asociaciones exige lectura de clientes y listas y permiso de asignación. El vendedor autorizado puede consultar el resultado sin administrar listas. Denegar por defecto, sin revelar registros ajenos.
- **FR-003**. Al confirmar, volver a comprobar permisos, pertenencia, vigencia de las relaciones y conflictos. Aplicar cada guardado completo una sola vez o conservar el estado anterior. Identificar quién realizó el último cambio y cuándo en productos y listas.

#### Ficha y clasificación

- **FR-004**. Permitir listar, ver, crear, editar, deshabilitar y reactivar artículos y servicios. Exigir nombre, tipo y una unidad de medida. Permitir omitir, añadir, modificar o retirar el precio base sin alterar las tarifas de lista. Rechazar blancos como valores obligatorios. Permitir referencia interna opcional, descripción, marca, fabricante, un código de barras y una ubicación de texto libre por producto. Conservar signos, espacios interiores y ceros iniciales. No imponer formato de estantería.
- **FR-005**. Permitir nombres y referencias repetidos en altas y ediciones, incluso en fichas sin referencia. Tratar la referencia en blanco como ausente. Exigir unicidad del código de barras informado por empresa entre ambos tipos y todos los estados, ignorando espacios exteriores y diferencias de mayúsculas.
- **FR-006**. Al crear un artículo o servicio, exigir la selección de una sola unidad del catálogo predefinido común a todas las empresas, que incluye unidad, litro, metro, kilogramo y hora. Rechazar valores ajenos al catálogo. Ninguna empresa puede crear, editar ni retirar unidades. Mantener fijos el tipo y la unidad tras el alta y usar esa misma unidad en todos los precios del producto. Cada presentación vendida por separado tiene su propia ficha. Un servicio nunca representa existencias.
- **FR-007**. Gestionar categorías en árbol y etiquetas planas independientes de Terceros. Exigir nombres únicos entre hermanos, incluidas raíces, y por empresa para etiquetas, incluso si están deshabilitadas. Admitir cero o una categoría y varias etiquetas distintas por producto.
- **FR-008**. Permitir añadir, editar y retirar campos personalizados opcionales en cada artículo o servicio. Cada campo consta de un nombre y un valor de texto, ambos obligatorios cuando se añade. El nombre no se repite en la misma ficha al ignorar mayúsculas y espacios exteriores. Conservar el valor escrito, incluidas unidades, signos y ceros iniciales. Los cambios solo afectan a esa ficha.
- **FR-009**. Usar deshabilitación reversible en lugar de borrado definitivo para productos, categorías, etiquetas y listas. Mostrar el impacto antes de confirmar según los permisos vigentes. Si cambia el conjunto de relaciones afectadas desde la vista previa, detener la deshabilitación sin cambios y solicitar otra confirmación con el impacto actualizado. Conservar sus relaciones identificadas como inactivas, permitir quitarlas e impedir nuevas asignaciones del elemento deshabilitado. La reactivación conserva la identidad y vuelve a evaluar las condiciones actuales.

#### Búsqueda e imágenes

- **FR-010**. Buscar en el catálogo por código automático exacto con o sin ceros iniciales y por nombre, referencia interna, código de barras, marca, fabricante y valores de campos personalizados. Admitir coincidencia parcial de texto sin distinguir mayúsculas ni tildes. Los campos personalizados se consultan como texto libre, sin interpretar su significado.
- **FR-011**. Priorizar código automático exacto, después referencia interna o código de barras exactos y finalmente coincidencias parciales. Incluir una sola vez cada producto coincidente aunque coincidan varios campos. Si coincide un valor personalizado, mostrar junto al resultado su nombre y valor.
- **FR-012**. Permitir de cero a cinco fotos estáticas por producto en JPEG, PNG o WebP. Cada archivo admite hasta 5 MB (5 000 000 bytes) y 25 megapíxeles (25 000 000 de píxeles, ancho por alto), ambos límites inclusive. Mostrar formatos y límites antes de seleccionar. Ofrecer selección múltiple, vista previa, ampliación sin recortes, elección de principal y retirada. Rechazar por archivo las animaciones, imágenes ilegibles, formatos distintos y excesos, explicando el motivo y conservando las demás selecciones. Un cambio descartado mantiene las fotos guardadas.
- **FR-013**. La primera foto añadida es principal hasta que se elija otra. Al retirar la principal pasa a serlo la primera restante por orden de incorporación. Mostrar solo una principal en listado y destacarla en ficha junto a las demás miniaturas. Identificar cada foto por producto y posición, permitir recorrerlas con teclado y tacto y distinguir «Sin imagen» de «Imagen no disponible».

#### Listas y precio aplicable

- **FR-014**. Permitir listar, consultar, crear, editar, deshabilitar y reactivar listas. Exigir nombre único por empresa con la misma comparación que las etiquetas. Mostrar estado, vigencia, productos con sus importes y clientes vinculados según permisos. Admitir listas vacías. En cada lista, permitir ingresar manualmente, modificar o retirar un único precio fijo por producto, incluso si carece de precio base. La tarifa es independiente del precio base y de las demás listas. Cambiar uno de estos valores no modifica los otros. No aplicar porcentajes ni recalcular tarifas al cambiar la base.
- **FR-015**. Permitir fechas de inicio y fin opcionales, inclusivas, sin límite por el extremo omitido. Rechazar fin anterior al inicio. Distinguir lista deshabilitada, futura, vigente y vencida. Una lista habilitada admite asignaciones con independencia de sus fechas. Mostrar una advertencia si aún no aplica o ya venció. Las únicas condiciones de aplicación son asociación, habilitación, vigencia y presencia del producto.
- **FR-016**. Desde la lista, buscar por nombre o documento a terceros activos con clasificación Cliente de la misma empresa. Permitir consultar la asociación, asignar, reemplazar previa confirmación que identifique ambas listas y desvincular. Al retirar una tarifa, identificar el producto y mostrar su precio base exacto o «Sin precio definido» antes de confirmar. Al desvincular al cliente, identificar cliente y lista y advertir que cada producto volverá a su propia base o quedará sin precio si carece de ella. Ambas acciones requieren confirmación y admiten cancelación. Si cambian el vínculo, las listas involucradas o la base mostrada durante la revisión, detener el cambio y solicitar una nueva confirmación. Cada cliente tiene como máximo una lista, compartible por varios clientes. No crear fichas de terceros ni precios individuales por cliente.
- **FR-017**. En la ficha, mostrar el precio base o «Sin precio definido» en su lugar. Para productos activos, permitir consultar el importe unitario final para un cliente y una fecha, por defecto hoy en la zona de negocio. Indicar unidad, fecha y motivo. Si hay importe, identificar moneda y origen. Al cambiar cliente, producto o fecha actualizar el resultado. Evaluar las reglas siguientes en orden y detenerse en la primera coincidencia.

| Situación | Resultado mostrado |
| --- | --- |
| Producto deshabilitado, cliente seleccionado no elegible, acceso denegado o consulta fallida | Sin precio aplicable. Explicar la causa permitida y ofrecer recuperación cuando proceda. |
| Cliente con lista habilitada, vigente y con tarifa para el producto | Importe y nombre de la lista, incluso si la tarifa es cero, supera la base o falta el precio base. |
| Sin tarifa aplicable y con precio base informado | Precio base, incluso si es cero. Indicar el motivo concreto entre consulta sin cliente, cliente sin asociación, lista deshabilitada, futura o vencida, o producto sin tarifa en la lista. |
| Sin tarifa aplicable y sin precio base informado | «Sin precio definido» y motivo por el que no aplica una tarifa de lista. Dejar el importe vacío. |

- **FR-018**. Todo importe informado, de base o de lista, es un precio final con impuestos incluidos. Una tarifa de lista requiere un importe explícito. Para esta etapa aceptar de 0 a 999 999 999 999,99 COP con hasta dos decimales. Nunca convertir un precio base vacío en cero. Rechazar cifras fuera del rango o de la precisión admitida, sin redondeo, conversión, desglose ni adición de impuestos. Conservar y mostrar el importe exacto.
- **FR-019**. Una consulta usa los valores guardados actuales y la fecha indicada solo para evaluar la vigencia. Al guardar cambios de precio, vigencia o asociación, aplicarlos en la siguiente consulta. Junto a la fecha aclarar «Evalúa la vigencia con los precios actuales». No ofrecer reconstrucción de precios históricos ni alterar documentos emitidos.

#### Recorridos y aceptación de interfaz

- **FR-020**. Entrar por **Inventario → Productos** al listado de activos con **Nuevo producto** como acción principal. Ofrecer acceso secundario a **Categorías y etiquetas** y **Listas de precios**, cada uno con listado, detalle y acción principal propia. Mostrar solo acciones autorizadas. Abrir la ficha desde el nombre y volver conservando consulta, orden, página y foco.
- **FR-021**. Encabezar cada fila de producto con miniatura, código, nombre y referencia si existe. Mostrar marca, tipo, unidad, ubicación, precio base con moneda o «Sin precio definido» y estado en texto.
- **FR-022**. Mantener visibles búsqueda y estado. En el diálogo **Más filtros** agrupar tipo, categoría, etiqueta y marca. Combinar los filtros y la búsqueda por intersección. Al cerrar el diálogo devolver el foco al disparador. Mostrar el número de filtros adicionales activos y **Limpiar filtros** solo si hay cambios respecto al inicio.
- **FR-023**. En los directorios permitir buscar por nombre y filtrar por estado. Dentro de cada grupo de coincidencias, ordenar por nombre y luego por referencia, dejando al final del empate las fichas sin referencia. Resolver empates restantes por código numérico en productos y por identidad estable en los demás directorios. Conservar filtros y página en el enlace compartible. Reiniciar en la primera página al cambiar filtros o tamaño. Mostrar rango, total y navegación sin duplicar acciones durante la carga.
- **FR-024**. Diferenciar carga inicial, actualización, colección vacía, búsqueda sin resultados, página fuera de rango, fallo recuperable, registro inexistente y permiso insuficiente. Indicar la carga en el área de resultados. Durante la actualización solo conservar datos aún autorizados del mismo contexto. En un catálogo vacío ofrecer el alta si está permitida, ante una búsqueda vacía permitir limpiar filtros, ante una página fuera de rango volver a la primera y ante un fallo recuperable ofrecer reintentar. Si falta el registro o el permiso, ofrecer volver a un destino autorizado sin revelar información restringida.
- **FR-025**. En la ficha priorizar galería, identificación, ubicación y precio. Agrupar por separado clasificación y campos personalizados. Ofrecer **Añadir campo** en alta y edición sin filas obligatorias ni plantillas predefinidas. En la vista de consulta ocultar la sección si no hay campos personalizados. Abrir altas y ediciones en panel lateral con título, contenido desplazable y acciones accesibles de cancelar y guardar. Usar diálogos centrados para confirmar acciones puntuales. Ante cambios sin guardar, confirmar el descarte al cerrar o navegar. Cancelar el descarte mantiene lo digitado.
- **FR-026**. Asociar cada campo a su etiqueta y a su error, enfocar el primer error y conservar las entradas ante un fallo corregible. Impedir envíos repetidos durante el guardado. Al terminar, comunicar el éxito, actualizar la vista de origen y devolver el foco al disparador o al encabezado si aquel desapareció. Contener el foco en paneles y diálogos mientras estén abiertos.
- **FR-027**. Reutilizar la presentación y los controles compartidos de Balance según Kivo en claro y oscuro. Alinear importes a la derecha con cifras tabulares. En anchos inferiores a 640 px apilar identificación, datos secundarios y acciones de directorio. Mantener rango y tamaño sobre la navegación, controles principales de al menos 44 × 44 px, foco visible, nombres accesibles y manejo por teclado y tacto. A 390 px ninguna ficha, tabla, imagen o texto largo provoca desbordamiento horizontal de la página.
- **FR-028**. Asignar al guardar un código entero positivo, permanente y único por empresa, compartido entre artículos y servicios. Mostrarlo con al menos seis dígitos desde 000001, incluido en móvil, ficha, edición y selectores. En alta indicar «Se genera automáticamente». Tras 999999 continuar con 1000000. Repetir una operación confirmada conserva el código.
- **FR-029**. Crear raíces e hijos sin límite de niveles, renombrar y mover ramas entre padres activos de la misma empresa sin ciclos. Solo admitir nuevas asignaciones a hojas activas con antecesores activos. Bloquear hijos bajo categorías con productos, incluidos los deshabilitados. Deshabilitar toda la rama previa confirmación de impacto y reactivar individualmente desde los antecesores. Mostrar rutas y antecesores en búsquedas. Filtrar por una categoría incluye todos sus descendientes.
- **FR-030**. Preservar identificadores y vínculos existentes. Migrar categorías como raíces y numerar productos por empresa según el primer recibo de alta, con UUID como desempate y los registros sin recibo al final.


### Key Entities *(include if feature involves data)*

| Concepto | Datos y relación |
| --- | --- |
| Producto | Ficha de artículo o servicio de una empresa con identidad estable y código automático, referencia interna opcional, unidad, ubicación, precio base opcional y estado. |
| Unidad de medida | Opción del catálogo predefinido común a todas las empresas. Cada producto tiene una sola unidad fija. |
| Categoría y etiqueta | Clasificaciones compartidas en el catálogo de la empresa. |
| Imagen | Fotografía de un producto, con posición y condición de principal. |
| Campo personalizado | Par de nombre y valor de texto asociado a una sola ficha de artículo o servicio. |
| Lista y tarifa | La lista agrupa precios finales y define vigencia y estado. La tarifa es el importe fijo ingresado manualmente para un producto en esa lista, por su unidad de medida. |
| Asociación comercial | Vínculo opcional de un tercero clasificado como cliente con una única lista de la empresa. |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**. Al menos 9 de 10 participantes crean sin ayuda un artículo y un servicio en menos de tres minutos por ficha con los datos disponibles. Las fichas conservan el 100 % de los datos al reabrirse.
- **SC-002**. Sobre 10 000 productos, ejecutar 20 búsquedas en escritorio y 20 en móvil. En al menos 38 de 40, transcurren como máximo 2 000 ms desde la última entrada que activa la búsqueda, incluida la espera automática, hasta que la primera página correcta se ve, permite identificar los productos y abrir una ficha. No esperar la descarga de miniaturas. Ninguna búsqueda presenta filas duplicadas. Aplicar el [protocolo de medición](quickstart.md#medición-de-sc-002).
- **SC-003**. Al menos 9 de 10 participantes identifican en menos de un minuto la presentación solicitada entre dos productos del mismo nombre consultando las fotos y los campos personalizados. Al menos 8 califican la facilidad de identificación con 4 o 5 sobre 5.
- **SC-004**. El 100 % de los casos de la tabla de FR-017 devuelve el resultado y origen esperados, incluidos límites de vigencia, precio cero, ausencia de base con y sin tarifa válida, tarifa superior a la base, sustitución y retiro de asociación. Ningún fallo se presenta como precio confirmado.
- **SC-005**. En pruebas con dos empresas, dos sedes y perfiles de consulta y gestión, se observan cero exposiciones ajenas, escrituras sin autorización, registros duplicados por reintento o pérdidas de relaciones al reactivar.
- **SC-006**. Los cuatro recorridos se completan por teclado en escritorio y por tacto en móvil, en ambos temas, sin pérdida de datos al corregir errores, controles inaccesibles ni desbordamiento de página.

### Trazabilidad de aceptación

| Recorrido | Requisitos específicos | Evidencia esperada al implementar | Criterios |
| --- | --- | --- | --- |
| H1 · Alta y mantenimiento | FR-004 a FR-006, FR-009, FR-028, FR-030 | Alta de ambos tipos, edición, duplicado, conflicto y reactivación con cambio de sede | SC-001, SC-005, SC-006 |
| H2 · Identificación | FR-010 a FR-013, FR-021 a FR-023, FR-028 | Búsqueda por código, referencia, código de barras y valor personalizado, filtros combinados, galería con y sin foto, error de carga y retorno | SC-002, SC-003, SC-006 |
| H3 · Precios | FR-014 a FR-019 | Lista, asignación, sustitución, retiro y todos los resultados de la tabla | SC-004, SC-005, SC-006 |
| H4 · Clasificación | FR-007 a FR-009, FR-022, FR-029, FR-030 | Alta, asociación y deshabilitación de clasificaciones, filtrado, edición, repetición y retiro de campos personalizados | SC-001, SC-005, SC-006 |
| Transversal | FR-001 a FR-003, FR-020 a FR-027 | Acceso directo, navegación, carga, vacíos, error, reintento, éxito, descarte, foco y contenido largo | SC-005, SC-006 |

El plan y las tareas deben vincular estos recorridos con el contrato de interfaz y su verificación. Al implementar, registrar por recorrido datos de prueba, estados, acciones, capturas del resultado y del estado anterior si existía, tamaño de pantalla, tema, resultado y diferencias justificadas frente a Kivo en condiciones equivalentes. Cubrir escritorio, tableta y móvil de 390 px, claro y oscuro, teclado, foco, tacto y paginación. Comparar dos usos del patrón compartido. La verificación visual y de interacción queda pendiente hasta disponer de la interfaz.

## Assumptions

### Decisiones propuestas para acotar el MVP

- El consecutivo pertenece a la empresa. La referencia interna es opcional y el código de barras informado sigue siendo único por empresa.
- **Ficha general**. Se proponen hasta cinco fotos opcionales para mostrar el producto desde varios ángulos y documentar detalles. Los campos personalizados se definen al editar cada ficha. El MVP prescinde de la selección de industria, las plantillas sectoriales y las validaciones o filtros específicos por sector.
- **Precios**. Se propone la misma convención de precio final para base y lista, una moneda comercial inicial (COP), hasta dos decimales y zona de negocio América/Bogotá para determinar hoy. Son supuestos del catálogo sujetos a validación comercial, sin fijar política fiscal ni redondeo contable. Se admite precio cero explícito. El precio base es opcional. Cada lista usa tarifas fijas por producto y una vigencia para toda la lista.
- **Dependencias**. Se reutilizan [clientes de Terceros](../001-gestionar-terceros/spec.md), [contexto de sedes](../003-gestionar-sedes/spec.md), empresa, permisos vigentes y [fundamentos monetarios](../../frontend/docs/domain/accounting-foundations.md). La administración de la asociación se concentra en Listas de precios. La consulta desde Productos permite probarla antes de implementar Ventas.

### Límites y evolución

- **Contabilidad posterior**. Conservar la identidad de producto y categoría para relacionarlas después con cuentas de ingresos y costos y coordinar con Bodegas la cuenta de inventario. La definición de prioridades entre categoría, producto y bodega, los asientos, costos, valorización, impuestos y reglas de contabilización quedan fuera. Ninguna cuenta bloquea el alta ni se muestra una configuración contable sin uso.
- **Operaciones separadas**. La ficha no crea saldos, entradas, salidas ni movimientos. Bodegas, existencias, traslados, ajustes, compras, ventas y facturación son alcances propios. Cuando existan documentos, deberán conservar el precio aplicado y su origen al emitirlos.
- **Posibles ampliaciones**. Importación y actualización masiva, conversiones de unidades, variantes agrupadas, lotes y series, funciones especializadas por industria, descuentos por volumen, promociones y multimoneda quedan para necesidades posteriores.

### Referencias de experiencia de uso

Aplican el [principio VI](../../.specify/memory/constitution.md), la [política visual](../../frontend/docs/design-system/shadcnuikit.md), el [contrato Kivo](../../frontend/docs/design-system/kivo.md), los patrones de [listado](../../frontend/docs/patterns/list-page.md) y [formulario](../../frontend/docs/patterns/form-page.md) y la [guía de verificación](../../frontend/docs/engineering/verification.md).
