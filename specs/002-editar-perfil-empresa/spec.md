# Feature Specification: Editar el perfil de la empresa

**Feature Branch**: `main` (rama de trabajo actual)

**Created**: 2026-12-27

**Status**: Draft

**Input**: «Quiero incorporar una nueva feature que iría visualmente en el menú en Configuraciones → Perfil empresa. La idea acá es poder modificar los datos de la empresa». Ampliación solicitada «Añade el logo de la empresa».

**Revisión 2026-12-28**: adoptar la tarjeta Profile de Kivo Settings con edición directa, presentar «Celular o teléfono» como opcional y colocar Configuraciones al final de las secciones del menú. Véase [el contrato visual vigente](ui-ux.md#revisión-vigente-tarjeta-de-ajustes-2026-12-28).

Cada empresa tiene una sola ficha compartida. Quien la administra puede corregir los datos una vez y comprobar que las demás personas autorizadas ven la información vigente. «Mi perfil» sigue dedicado a la cuenta personal.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Encontrar y consultar la ficha de mi empresa (Priority: P1)

Como persona con permiso de consulta, quiero identificar la empresa a la que pertenece mi cuenta y saber qué datos están pendientes de completar.

**Por qué es prioritaria**. Antes de modificar información compartida necesito verificar a qué empresa corresponde.

**Prueba independiente**. Abrir desde el menú una empresa que solo tenga nombre y otra con datos completos, cada una con su propia cuenta. Repetir desde el menú móvil y mediante un enlace directo.

**Escenarios de aceptación**

1. **Dada** una cuenta con permiso de consulta, **cuando** abre «Configuraciones → Perfil empresa», **entonces** queda seleccionada esa opción y aparece la ficha de su empresa con el nombre actual.
2. **Dada** una empresa que solo tiene nombre, **cuando** termina la carga, **entonces** los campos opcionales aparecen vacíos en el formulario integrado o indican «Sin registrar» en la consulta sin permiso de edición; la ficha sigue siendo utilizable.
3. **Dada** una consulta en curso, **cuando** todavía no hay respuesta, **entonces** se anuncia la carga sin mostrar valores de otra empresa ni ofrecer edición. Si falla, «Reintentar» vuelve a consultar sin abandonar la pantalla.
4. **Dada** una cuenta con permiso solo de consulta, **cuando** abre la ficha, **entonces** puede leerla sin formulario editable y cualquier intento de modificación se rechaza.
5. **Dada** una cuenta sin permiso de consulta, **cuando** navega por el menú o abre un enlace directo, **entonces** la opción está oculta y el acceso directo informa que no tiene permiso, sin revelar datos, con una salida a «Inicio».

### User Story 2 - Corregir y guardar los datos compartidos (Priority: P1)

Como administrador con permiso de edición, quiero corregir los datos de mi empresa y comprobar el resultado sin modificar mi perfil personal.

**Por qué es prioritaria**. Es la operación principal solicitada y permite mantener al día una empresa existente.

**Prueba independiente**. Partir de una ficha con solo nombre, corregirlo y completar los campos opcionales. Verificar los datos desde otra cuenta autorizada de la misma empresa y comparar con la ficha de otra empresa.

**Escenarios de aceptación**

1. **Dada** una cuenta con permiso de edición y una ficha cargada, **cuando** entro en Perfil empresa, **entonces** aparece directamente la tarjeta de ajustes con los valores actuales en filas, logo compacto y «Descartar» y «Guardar cambios» inactivos hasta que haya cambios efectivos. Configuraciones aparece después de las secciones de negocio autorizadas.
2. **Dado** un nombre corregido y un NIT como «800.197.268», **cuando** completo los datos de contacto y guardo, **entonces** veo el dígito de verificación 4 por separado, se anuncia el guardado y la tarjeta permanece abierta con los datos confirmados. Otra cuenta autorizada de la misma empresa ve los cambios al volver a consultar.
3. **Dados** un nombre en blanco, un NIT con letras, un correo incompleto o un teléfono sin números, **cuando** intento guardar, **entonces** se explica cada error junto al campo, el foco va al primero y se conserva el resto de lo escrito. Ningún cambio queda aplicado hasta corregir y guardar.
4. **Dado** un campo opcional con valor, incluido «Celular o teléfono», **cuando** lo vacío y guardo, **entonces** permanece vacío en la tarjeta editable y aparece «Sin registrar» en la consulta sin edición, incluso al volver a entrar. Se persiste como null y los demás datos permanecen intactos. Al borrar el NIT también se retira su dígito.
5. **Dados** cambios pendientes, **cuando** elijo «Descartar» o navego a otra sección, **entonces** puedo seguir editando o descartar los cambios mediante un diálogo. Al descartar se respeta el destino elegido y la empresa conserva los datos guardados. Escape cancela el diálogo sin cerrar el formulario integrado.
6. **Dado** un guardado en curso, **cuando** vuelvo a pulsar el botón o presiono Intro varias veces, **entonces** se anuncia el progreso y solo se aplica una actualización.
7. **Dada** una pantalla estrecha o la navegación por teclado, **cuando** recorro el formulario, **entonces** puedo leer textos largos, corregir errores y llegar a ambas acciones sin desplazamiento horizontal. Al confirmar un descarte y permanecer en la ficha, el foco vuelve al primer campo.

### User Story 3 - Administrar el logo de la empresa (Priority: P1)

Como administrador con permiso de edición, quiero reconocer la empresa por su logo y comprobar cómo se verá antes de guardar.

**Por qué es prioritaria**. El logo forma parte de la identificación de la empresa solicitada y se comparte con todas las cuentas que pueden consultar la ficha.

**Prueba independiente**. Desde una empresa sin logo, cargar una imagen horizontal, sustituirla por una vertical y quitarla. Comprobar cada resultado desde otra cuenta autorizada. Repetir cancelando y con un archivo inválido.

**Escenarios de aceptación**

1. **Dada** una ficha sin imagen, **cuando** abro la edición, **entonces** veo «Sin logo», «Añadir logo» y los formatos y tamaño admitidos antes de seleccionar un archivo.
2. **Dada** una imagen válida, **cuando** la selecciono, **entonces** veo una vista previa completa, proporcionada y marcada como pendiente. Otra cuenta sigue viendo la ficha anterior hasta que guardo. Tras guardar, el nuevo logo aparece junto al nombre de la empresa.
3. **Dado** un logo guardado, **cuando** elijo «Cambiar logo» o «Quitar logo», **entonces** puedo deshacer la propuesta sin perder otros cambios. Si cancelo y descarto, se conserva el logo anterior. Si guardo la eliminación, aparece «Sin logo» al volver a entrar.
4. **Dado** un archivo dañado, de otro formato o que supera el límite de tamaño o de píxeles, **cuando** lo selecciono, **entonces** se indica el motivo junto al selector, se conserva la última imagen válida y puedo elegir otra o continuar sin el archivo rechazado.
5. **Dados** cambios de texto y logo, **cuando** se confirma que falló la preparación de la imagen antes de guardar, **entonces** no se publica ningún cambio y puedo reintentar o retirar la propuesta de logo sin perder las correcciones de texto.

### User Story 4 - Recuperarme de un fallo sin sobrescribir otro cambio (Priority: P2)

Como responsable del perfil, quiero saber si mis cambios se guardaron y poder resolver una interrupción sin borrar el trabajo de otra persona.

**Por qué tiene esta prioridad**. Protege las correcciones en situaciones menos frecuentes que la consulta y la edición habituales.

**Prueba independiente**. Con dos cuentas autorizadas de la misma empresa, abrir la ficha a la vez y guardar dos nombres distintos en orden. En otra edición, interrumpir la conexión al guardar.

**Escenarios de aceptación**

1. **Dado** un rechazo confirmado del guardado por un fallo temporal, **cuando** vuelve a estar disponible el servicio, **entonces** el formulario conserva los valores propuestos y permite reintentar sin volver a escribirlos.
2. **Dada** una actualización previa de otra persona, **cuando** intento guardar una ficha desactualizada, **entonces** se conserva la versión más reciente, se identifican los valores vigentes y los propuestos y puedo revisar y volver a aplicar mis correcciones antes de confirmar un nuevo guardado.
3. **Dada** una interrupción sin confirmación, **cuando** recupero la conexión, **entonces** puedo comprobar los datos vigentes sin perder mi propuesta. Si coinciden, se muestra la ficha actualizada. Si difieren, puedo revisarlos antes de volver a guardar.

### Edge Cases

- Si no se puede cargar un logo existente, se muestra «No se pudo cargar el logo» con reintento. El resto de la ficha permanece disponible y guardar solo texto conserva la imagen.
- Aceptar una imagen válida de exactamente 2 MiB y hasta 16 000 000 de píxeles, incluso si alcanza ambos límites. Rechazar un byte adicional o una imagen que exceda el límite de píxeles aunque pese menos de 2 MiB. Cerrar el selector sin elegir un archivo mantiene la propuesta anterior.
- Si cambia la cuenta o se cierra la sesión durante la edición, se retiran la ficha y el borrador. Ningún valor pasa a la siguiente cuenta.
- Si se revoca la edición antes de guardar, se rechaza el cambio y se vuelve a la consulta vigente con un aviso. Si también se pierde la consulta, se ocultan los datos.
- Un enlace que intente apuntar a otra empresa no permite leer ni cambiar esa ficha, incluso para administradores. La respuesta no indica si esa empresa existe.
- Si la empresa asociada no está disponible, la pantalla ofrece reintentar o volver a Inicio. Desde aquí no se crea ni se selecciona otra empresa.
- Si se restablecen todos los valores originales, desaparece el aviso de cambios pendientes y «Guardar cambios» vuelve a quedar inactivo.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001** (US1) Mostrar «Perfil empresa» dentro de «Configuraciones», como última sección de la navegación principal de escritorio y móvil, para cuentas con permiso de consulta. Mantener la selección al recargar y el acceso independiente a «Mi perfil».
- **FR-002** (US1–US4) Comprobar en cada consulta y guardado los permisos vigentes y la pertenencia a la empresa de la cuenta. Exigir consulta para leer y consulta más edición para guardar. Denegar cualquier otra operación, incluso con un enlace directo o tras perder los permisos.
- **FR-003** (US1) Mostrar una única ficha titulada «Perfil empresa», con los campos de la tabla siguiente y edición directa en la tarjeta de ajustes solo para quien pueda editar. Distinguir carga, dato sin registrar, error recuperable, empresa no disponible y acceso denegado según US1 y los casos límite.
- **FR-004** (US2) Presentar el formulario integrado en una tarjeta inspirada en Kivo Settings, sin título ni subtítulo internos: logo compacto, filas con etiquetas en español, campos precargados, indicación de obligatoriedad y un pie con estado, «Guardar cambios» como acción principal y «Descartar» como secundaria. Mantener el encabezado de la página fuera de la tarjeta.
- **FR-005** (US2) Aplicar las siguientes reglas a los campos de texto tanto al editar como al guardar. Quitar espacios exteriores, conservar tildes y ceros iniciales y tratar los opcionales vacíos como datos sin registrar.

| Sección        | Campo                  | Regla de aceptación                                                                                                                                                                             |
| -------------- | ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Identificación | Nombre de la empresa   | Único dato obligatorio. Usar el nombre existente, de 1 a 120 caracteres tras quitar espacios exteriores. Rechazar 121 caracteres y valores solo con espacios.                                   |
| Identificación | NIT                    | Opcional. Aceptar de 1 a 15 dígitos sin incluir el dígito de verificación. Permitir puntos y espacios entre grupos de cifras. Rechazar letras, guiones y más de 15 dígitos.                     |
| Identificación | Dígito de verificación | Calcularlo a partir del NIT colombiano con la misma regla que en Terceros. Mostrarlo aparte, sin edición manual, y recalcularlo al cambiar el número.                                           |
| Ubicación      | Dirección y ciudad     | Dos textos opcionales independientes, de hasta 200 y 100 caracteres respectivamente.                                                                                                            |
| Contacto       | Celular o teléfono     | Opcional y señalado como tal en la interfaz. Si se informa un valor, admitir dígitos, espacios, signo + inicial, guiones y paréntesis y exigir al menos un dígito. Vacío se persiste como null. |
| Contacto       | Correo electrónico     | Opcional. Una sola dirección sin espacios, con una arroba, texto antes de ella y dominio con al menos dos partes no vacías separadas por punto.                                                 |

- **FR-006** (US2) Indicar todos los errores de validación junto a sus campos, explicar cómo corregirlos y llevar el foco al primer error al enviar. Conservar lo escrito sin aplicar cambios parciales.
- **FR-007** (US2) Ante cambios pendientes, confirmar el descarte en un diálogo centrado al elegir «Descartar» o navegar dentro de la aplicación. Dar prioridad a «Seguir editando», que devuelve el foco al formulario. Al confirmar y permanecer en la ficha, restablecer los valores guardados y enfocar el primer campo. Sin cambios, permitir salir directamente.
- **FR-008** (US2) Habilitar el guardado solo con cambios efectivos. Durante el envío, mostrar «Guardando…» e impedir envíos repetidos. Tras confirmación, anunciar «Perfil de empresa actualizado» y mantener la tarjeta visible con los valores confirmados y las acciones inactivas. Reflejar el nombre actualizado donde se identifica a la empresa al volver a consultar.
- **FR-009** (US4) Conservar la propuesta mientras haya autorización. Ofrecer «Reintentar» si el servicio confirma que un fallo temporal impidió aplicar los cambios. Si falta esa confirmación, ofrecer «Comprobar cambios» y consultar la ficha antes de permitir otro envío. Si falla la consulta, conservar la propuesta y permitir repetir la comprobación. Nunca reenviar automáticamente.
- **FR-010** (US4) Impedir que una edición anterior sustituya cambios posteriores. Mostrar las diferencias, permitir descartar la propuesta o retomar la edición desde los datos vigentes y exigir un nuevo guardado explícito para aplicar correcciones.
- **FR-011** (US1–US4) Seguir la [referencia visual del proyecto](../../frontend/docs/design-system/kivo.md) y la tarjeta Kivo Settings definida en [UI/UX](ui-ux.md) en navegación, jerarquía de la ficha, espaciado, tipografía y acciones. En móvil, apilar los campos en una columna y mantener accesibles las acciones al desplazarse. En ambos temas, permitir operar por teclado con foco visible, contenido dentro del ancho disponible y mensajes perceptibles sin depender solo del color. La tarjeta admite navegación normal de teclado; mientras esté abierto un diálogo modal, mantener el foco en él y devolverlo al control de origen al cancelar.
- **FR-012** (US1, US3) Mostrar un único logo opcional junto al nombre, con una descripción accesible que identifique a la empresa. Ajustarlo al espacio disponible sin recortar ni deformar. Su consulta y modificación requieren los mismos permisos y ámbito que la ficha, incluso al acceder directamente a la imagen.
- **FR-013** (US3) Permitir añadir, sustituir o quitar el logo desde «Editar perfil». Aceptar una imagen JPEG o PNG legible de hasta 2 MiB y hasta 16 millones de píxeles (ancho × alto). Informar ambos límites antes de elegir el archivo. Comprobar el contenido real aunque el nombre indique un formato permitido. Explicar el rechazo y descartar solo el archivo inválido.
- **FR-014** (US2–US4) Permitir guardar solo el logo o combinarlo con otros cambios en una única operación. Aplicar a la vista previa, sustitución y eliminación las mismas reglas de descarte, confirmación de guardado, recuperación y conflicto que a los textos. Una modificación del logo nunca cambia la foto personal.

### Key Entities

- **Empresa**. Entidad a la que pertenece cada cuenta. Conserva su identidad y sus relaciones aunque se modifiquen el nombre o el NIT.
- **Perfil de empresa**. Conjunto único de datos de identificación, logo, ubicación y contacto compartido por las cuentas autorizadas de una empresa. La ficha distingue los valores guardados de los cambios pendientes.
- **Acceso de la cuenta**. Determina qué empresa puede consultar la persona y si puede modificar su perfil. Los permisos sobre la cuenta personal son independientes.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001** (US1, US2) Al menos 9 de 10 personas autorizadas encuentran la opción desde Inicio, corrigen el teléfono y verifican el resultado en menos de 90 segundos sin ayuda. Participan cinco personas en móvil y cinco en escritorio.
- **SC-002** (US1, US2) Al menos 9 de 10 participantes identifican correctamente a quién afecta la edición y distinguen, sin ayuda, un guardado confirmado de un cambio pendiente.
- **SC-003** (US2, US3) En el 100 % de las pruebas de incorporación, corrección y borrado de datos opcionales, una nueva consulta desde otra cuenta autorizada de la empresa coincide con lo confirmado, incluidos el dígito del NIT y el estado del logo. El perfil personal y las demás empresas permanecen intactos.
- **SC-004** (US1–US4) En todas las pruebas de acceso denegado, cambio de cuenta, pérdida de permisos, validación fallida y edición simultánea se registran cero lecturas indebidas, cero cambios parciales y cero sobrescrituras sin revisión.
- **SC-005** (US1–US4) En escritorio, tableta y móvil de 390 px, en claro y oscuro, se completan los recorridos de consulta, edición de datos, gestión del logo, cancelación y recuperación sin controles inaccesibles, texto esencial cortado ni desplazamiento horizontal de la página. Todos se pueden completar también con teclado.

Para acreditar SC-005 se registrarán por historia las capturas antes y después, tamaño de pantalla, tema, datos representativos, estado, acciones, foco y resultado. Se comparará cada vista con la referencia al mismo tamaño y tema, justificando las diferencias. Incluir logos horizontales y verticales, ausencia de imagen, nombres largos, campos vacíos, carga, errores, éxito, conflicto y acceso restringido, conforme a la [guía de verificación](../../frontend/docs/engineering/verification.md).

## Assumptions

- **Alcance confirmado**. El menú se llama «Configuraciones → Perfil empresa». Los datos incluidos son logo, nombre, NIT con dígito de verificación, dirección, ciudad, teléfono y correo electrónico.
- **Datos existentes**. Se conserva un solo nombre. Como las empresas actuales pueden tener únicamente ese dato, los demás son opcionales. Los límites de dirección y ciudad son supuestos de esta primera versión. Se adopta el cálculo automático del dígito ya usado en Terceros.
- **Logo**. La vista previa muestra la imagen completa sobre blanco. El logo guardado se ajusta a un área de 512 × 512 píxeles sin ampliar ni recortar, conserva sus proporciones y muestra las zonas transparentes en blanco. Solo se presenta en «Perfil empresa». La navegación, informes, facturas y demás documentos quedan fuera de esta versión.
- **Permisos iniciales**. Se propone asignar consulta y edición del perfil empresarial a los administradores y superadministradores de su propia empresa. El acceso depende de concesiones vigentes y de la asociación de la cuenta con esa empresa. El permiso para editar «Mi perfil» por sí solo no concede acceso.
- **Dependencias**. Se parte de una empresa existente, una sesión con empresa asociada y la posibilidad de distinguir permisos efectivos de consulta y edición empresarial.
- **Fuera de alcance**. Crear, seleccionar o eliminar empresas, gestionar sedes, usuarios, roles o datos tributarios adicionales, validar el NIT ante entidades externas y modificar documentos históricos. El correo de contacto no cambia las credenciales de acceso.
