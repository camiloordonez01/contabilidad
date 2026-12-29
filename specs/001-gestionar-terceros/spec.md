# Feature Specification: Gestión de terceros con documento único

**Feature Branch**: main

**Created**: 2026-12-26

**Status**: Borrador actualizado para revisión funcional

**Input**: Modificar 001-gestionar-terceros para que cada tercero tenga un único documento de identidad compartido por todas sus clasificaciones (cliente, proveedor, empleado o socio).

La empresa necesita una sola ficha por persona o entidad. Cada ficha tendrá exactamente un documento de identidad, sin documentos adicionales ni selección de documentos por clasificación. Las clasificaciones describen la relación comercial o laboral con el tercero y todas usan el mismo documento.

Este cambio reemplaza las reglas anteriores de documento principal, documentos adicionales y asignación de documentos por clasificación. Se mantienen el resto de capacidades de la primera etapa: directorio, corrección, estados, categorías, etiquetas, importación, exportación, autorización y procesamiento en segundo plano.

## Clarifications

### Session 2026-12-26

- Q: ¿Cuántos documentos puede tener un tercero? → A: Exactamente uno por ficha, independientemente de sus clasificaciones.
- Q: ¿Puede cada clasificación elegir un documento distinto? → A: No. Cliente, proveedor, empleado y socio comparten el único documento de la ficha.
- Q: ¿Qué ocurre al corregir el documento? → A: Se reemplaza el documento único, se conserva el historial del cambio y el documento anterior queda disponible para otro tercero cuando ya no esté vigente en la ficha.
- Q: ¿Cómo se importa y exporta? → A: Solo se usa la hoja Contactos; la hoja Identificaciones adicionales deja de formar parte del formato.

## User Scenarios & Testing *(mandatory)*

Las historias se prueban por separado con admin y super-admin, que reciben concesiones explícitas, y con subconjuntos de permisos para demostrar que el rol no sustituye la autorización. Cada actor opera dentro de su empresa.

### User Story 1 - Registrar un tercero con una identidad única (Priority: P1)

Como administrador quiero registrar una persona natural o jurídica una sola vez y asociarla a una o más clasificaciones sin repetir su documento.

**Por qué tiene esta prioridad**: evita duplicados y elimina la decisión confusa de escoger un documento diferente para cada relación.

**Prueba independiente**: en una empresa vacía, registrar una persona con el mismo documento como cliente y proveedor, consultar la ficha e intentar repetir ese documento.

**Escenarios de aceptación**:

1. **Dado** un tercero natural con pasaporte AB-001, **cuando** se seleccionan Cliente y Proveedor, **entonces** se crea una sola ficha activa con un documento y las dos clasificaciones.
2. **Dado** un tercero jurídico con NIT 800.197.268, **cuando** se registra, **entonces** la ficha muestra un único número y su DV 4 por separado.
3. **Dado** que el documento ya existe en la empresa, **cuando** se intenta crear otra ficha con el mismo número normalizado, **entonces** se señala la ficha existente y su estado, sin crear ni modificar fichas.
4. **Dado** un documento usado en otra empresa, **cuando** se registra allí, **entonces** se permite la creación sin revelar datos de la primera empresa.
5. **Dado** un formulario con más de un documento o una elección de documento por clasificación, **cuando** se valida, **entonces** se rechaza esa estructura y se explica que la ficha admite un solo documento común.

### User Story 2 - Consultar, corregir y deshabilitar contactos (Priority: P1)

Como administrador quiero buscar una ficha por su único documento, reemplazarlo cuando corresponda y conservar el historial sin dejar la ficha sin identidad.

**Por qué tiene esta prioridad**: mantiene la identidad confiable durante todo el ciclo de vida del tercero.

**Prueba independiente**: partir de contactos activos y deshabilitados, buscar por documento, reemplazar uno, intentar reutilizar el documento anterior y revisar el historial.

**Escenarios de aceptación**:

1. **Dado** un documento vigente, **cuando** se busca por cualquier formato equivalente, **entonces** aparece una sola ficha.
2. **Dado** un reemplazo de documento que no está usado por otra ficha, **cuando** se confirma, **entonces** se conserva el tercero y sus clasificaciones, se muestra el nuevo documento y se registra el cambio.
3. **Dado** un reemplazo cuyo documento ya pertenece a otra ficha, **cuando** se confirma, **entonces** se informa el conflicto y no cambia ninguna ficha.
4. **Dado** una ficha con un único documento, **cuando** se intenta retirarlo sin reemplazo, **entonces** se rechaza el cambio y la ficha permanece intacta.
5. **Dado** un documento reemplazado, **cuando** se registra posteriormente en otra ficha, **entonces** se permite y el historial de la ficha original conserva quién, cuándo y qué cambió.
6. **Dado** un contacto deshabilitado, **cuando** se consulta o corrige, **entonces** conserva su documento y clasificaciones; reactivarlo sigue siendo necesario para agregar clasificaciones o nuevas asociaciones operativas.

### User Story 3 - Organizar contactos con categorías y etiquetas (Priority: P2)

Como administrador quiero organizar fichas que ya tienen un documento único sin que categorías ni etiquetas alteren su identidad.

**Por qué tiene esta prioridad**: permite trabajar con el directorio después de registrar una identidad consistente.

**Prueba independiente**: crear categorías y etiquetas, asignarlas a contactos con varias clasificaciones y comprobar que el documento no cambia.

**Escenarios de aceptación**:

1. **Dado** un contacto activo, **cuando** se asigna una categoría y varias etiquetas, **entonces** se conservan el único documento y todas sus clasificaciones.
2. **Dado** una categoría o etiqueta deshabilitada, **cuando** se consulta una ficha, **entonces** se muestra la asociación conservada y se bloquean nuevas asignaciones hasta reactivar el elemento.
3. **Dado** un cambio rechazado de categoría o etiqueta, **cuando** termina la operación, **entonces** no cambia la identidad ni las clasificaciones del contacto.

### User Story 4 - Incorporar contactos desde Excel (Priority: P3)

Como administrador quiero importar lotes con las mismas reglas del alta individual, usando un solo documento por fila.

**Por qué tiene esta prioridad**: permite cargar volumen sin reintroducir documentos múltiples o selecciones por relación.

**Prueba independiente**: preparar una plantilla con seis filas en Contactos, dos válidas, un duplicado, un DV incorrecto, una categoría inválida y una etiqueta desconocida.

**Escenarios de aceptación**:

1. **Dado** un archivo con seis filas, **cuando** se revisa, **entonces** informa dos válidas y cuatro rechazadas sin crear contactos.
2. **Dado** una confirmación de la revisión, **cuando** se procesa, **entonces** se crean solo las filas válidas y el archivo de errores conserva cada fila, campo y motivo.
3. **Dado** dos filas nuevas con el mismo documento normalizado, **cuando** se valida, **entonces** ambas se marcan en conflicto y ninguna crea una segunda ficha.
4. **Dado** un libro con la hoja Identificaciones adicionales o con más de un documento por contacto, **cuando** se valida, **entonces** se rechaza la estructura y se solicita usar únicamente Contactos.
5. **Dado** un archivo de 5.000 filas válidas, **cuando** el usuario sale y vuelve, **entonces** recupera la misma revisión; antes de confirmar no existe ninguna alta y después se crean 5.000 fichas únicas.
6. **Dado** un archivo de 5.001 filas, **cuando** se revisa, **entonces** se rechaza completo y se muestra el límite sin procesar un subconjunto.

### User Story 5 - Exportar una selección de contactos (Priority: P3)

Como administrador quiero exportar el directorio que estoy consultando con una fila por tercero y su único documento.

**Por qué tiene esta prioridad**: permite revisar y compartir el directorio sin duplicar identidades.

**Prueba independiente**: filtrar contactos activos y deshabilitados en una empresa y comparar el archivo con todos los resultados.

**Escenarios de aceptación**:

1. **Dado** un resultado paginado, **cuando** se exporta, **entonces** se obtiene un .xlsx con una fila por contacto, su único documento, clasificaciones, estado, categorías y etiquetas.
2. **Dado** que una ficha tiene varias clasificaciones, **cuando** se exporta, **entonces** sus clasificaciones aparecen en la misma fila y no generan documentos ni filas adicionales.
3. **Dado** una búsqueda sin coincidencias, **cuando** se exporta, **entonces** se informa que no hay contactos y no se descarga información ajena.

### Edge Cases

- Dos altas simultáneas con el mismo documento solo permiten una ficha; la otra recibe un conflicto sin datos parciales.
- El DV de un NIT incorrecto es un error de datos y no activa reintentos técnicos.
- La pérdida de permisos durante una importación detiene nuevas altas y conserva el progreso.
- Una ficha existente con varios documentos requiere elegir un único documento vigente antes de quedar habilitada bajo esta regla; no se elimina información sin registrar el cambio.
- Intentar dejar una ficha sin clasificaciones o sin documento se rechaza con el campo y la causa visibles.
- Se deniega el acceso sin revelar datos de otra empresa, incluso al buscar un documento que allí existe.

## Requirements *(mandatory)*

### Functional Requirements

#### Acceso e integridad

- **FR-001**: Exigir sesión vigente, autorización sobre la empresa y permisos explícitos vigentes en cada consulta, alta, corrección, cambio de estado, importación, exportación, historial y reanudación. Todas las operaciones requieren lectura y las acciones adicionales su concesión específica según la [matriz de permisos](permissions.md). Importación es independiente del alta y edición manual; el nombre del rol no concede acceso.
- **FR-002**: Guardar cada cambio de ficha o cada alta importada de forma completa o no aplicar ningún cambio. Ante datos obsoletos, informar el conflicto y conservar los valores vigentes.

#### Ficha e identidad

- **FR-003**: Crear cada contacto con exactamente un documento de identidad, un tipo de persona y al menos una clasificación entre Cliente, Proveedor, Empleado y Socio. Permitir cualquier combinación de clasificaciones sin repetirlas.
- **FR-004**: Exigir tipo de persona, clasificaciones, país emisor, tipo de documento y número. Exigir nombres para personas naturales y razón social para personas jurídicas; permitir apellidos opcionales y los demás datos de contacto definidos por la ficha.
- **FR-005**: Validar correos, teléfonos y datos de dirección según las reglas vigentes de la ficha y señalar cada campo inválido sin crear el contacto.
- **FR-006**: Validar el documento según país, tipo y persona. Conservar el número original como texto, incluidos ceros iniciales; para comparar ignorar separadores permitidos y diferencias de mayúsculas.
- **FR-007**: Calcular el DV de los NIT colombianos y mostrarlo por separado. Admitir DV vacío o coincidente en importaciones y rechazar cualquier valor diferente; los demás tipos no usan DV.
- **FR-008**: Impedir que dos fichas de la misma empresa compartan país emisor, tipo y número normalizado, estén activas o deshabilitadas. Rechazar también documentos repetidos dentro de una misma ficha.
- **FR-009**: No permitir documentos adicionales ni una selección de documento por clasificación. Cliente, Proveedor, Empleado y Socio siempre comparten el único documento de la ficha.
- **FR-010**: Permitir reemplazar el documento único por otro válido y libre, sin permitir dejar la ficha sin documento. Liberar el documento anterior solo cuando deje de estar vigente y registrar el cambio en el historial.
- **FR-011**: Mostrar el documento único, sus clasificaciones, estado y asociaciones en la ficha y en el directorio. Buscar por fragmentos del número normalizado, nombres, razón social o nombre comercial sin distinguir mayúsculas ni tildes.
- **FR-012**: Solicitar confirmación para deshabilitar o reactivar. Conservar documento, clasificaciones y asociaciones; excluir eliminación definitiva y exigir reactivación para nuevas asociaciones operativas.

#### Organización

- **FR-013**: Permitir crear, consultar y renombrar categorías jerárquicas y etiquetas, con nombres no vacíos y únicos según su ámbito, incluso si están deshabilitados.
- **FR-014**: Permitir asignar, reemplazar o retirar una categoría y cualquier cantidad de etiquetas en contactos activos, sin cambiar su documento ni sus clasificaciones.
- **FR-015**: Permitir crear y mover ramas de categorías sin ciclos ni colisiones y conservar las asociaciones existentes.
- **FR-016**: Deshabilitar y reactivar categorías y etiquetas según las reglas vigentes, conservando sus vínculos y bloqueando nuevas asignaciones mientras estén deshabilitadas.
- **FR-017**: Permitir eliminar solo elementos nunca utilizados y explicar por qué se conserva cualquier elemento con historial de uso.

#### Intercambio por Excel

- **FR-018**: Ofrecer una plantilla .xlsx con una única hoja obligatoria Contactos. Cada fila representa un tercero y contiene exactamente un conjunto de país emisor, tipo de identificación, número y DV cuando aplique. No incluir ni aceptar la hoja Identificaciones adicionales.
- **FR-019**: Exigir una sola aparición de cada encabezado admitido, rechazar columnas o hojas desconocidas e ignorar filas completamente vacías. Los valores de clasificaciones se separan por punto y coma y no pueden repetirse.
- **FR-020**: Antes de guardar, mostrar filas válidas y rechazadas con hoja, fila, campo y motivo. Un documento duplicado en el archivo o en el directorio invalida la fila afectada sin modificar fichas existentes.
- **FR-021**: Verificar autorización, unicidad y referencias de categoría o etiqueta al confirmar y de nuevo al crear cada fila. Crear solo contactos nuevos activos y hacer idempotente la repetición del mismo trabajo.
- **FR-022**: Entregar un archivo de errores con la hoja Contactos corregible y una hoja Errores; no generar hojas de documentos adicionales.
- **FR-023**: Exportar todos los contactos que cumplan la consulta vigente a un .xlsx con una fila por contacto, su único documento, clasificaciones, estado y asociaciones. No exportar historial ni crear una segunda hoja de documentos.
- **FR-024**: Mostrar desde cada ficha el historial de reemplazos del documento con responsable, fecha, hora, acción, valor anterior y valor resultante; excluir cambios rechazados o cancelados.
- **FR-025**: Admitir hasta 5.000 filas de Contactos por archivo y rechazar el archivo completo si se supera el límite.
- **FR-026**: Procesar validación y altas en segundo plano, permitir salir y volver, y distinguir recepción, validación, revisión, procesamiento, reintento, espera de reanudación, finalización, cancelación y fallo definitivo.
- **FR-027**: Conservar progreso y resultados por fila; realizar hasta tres reintentos automáticos ante fallos técnicos temporales y no reintentar errores de datos o permisos.
- **FR-028**: Permitir una sola reanudación manual a la vez, continuar solo con filas pendientes y conservar las altas completadas.

#### Contrato UI/UX

- **FR-029**: Componer directorio, alta, detalle, edición, historial, categorías, etiquetas, importación y exportación con la referencia visual Kivo, componentes compartidos y textos en español.
- **FR-030**: Mantener filtros, paginación, vista, ficha e importación recuperables en URL. El formulario de alta y edición debe presentar un único bloque Documento de identidad, sin selector de documento por clasificación.
- **FR-031**: Mostrar estados de carga, vacío, error, validación, conflicto, permisos y éxito; conservar entradas ante errores y no repetir mutaciones automáticamente.
- **FR-032**: Mantener uso en móvil, tablet, escritorio, ambos temas, teclado y foco. Verificar cada recorrido renderizado y registrar evidencia visual e interacción conforme a la guía del proyecto.
- **FR-033**: Tratar la clasificación como relación independiente del documento: todas las clasificaciones elegidas en una ficha apuntan al mismo documento único y nunca pueden tener documentos distintos.
- **FR-034**: Al migrar fichas existentes con varios documentos, exigir la selección explícita de un único documento vigente, conservar un registro auditable de la decisión y bloquear la ficha si la ambigüedad no se resuelve.

### Key Entities *(include if feature involves data)*

- **Empresa y administrador**: delimitan los contactos y autorizaciones.
- **Tercero o contacto**: ficha de persona natural o jurídica con exactamente un documento, una o más clasificaciones y un estado.
- **Documento de identidad**: combinación de país emisor, tipo, número normalizado y DV cuando corresponda; pertenece a como máximo un tercero por empresa.
- **Clasificación**: relación Cliente, Proveedor, Empleado o Socio, independiente del documento porque usa el documento único de su ficha.
- **Historial de documento**: registro de reemplazos con responsable, fecha, valores anterior y nuevo; no reserva documentos retirados.
- **Categoría, etiqueta y asignación**: organización del directorio sin modificar la identidad.
- **Importación**: trabajo de una empresa con una hoja Contactos, revisión, confirmación, progreso, reintentos y resultados por fila.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Al menos 9 de 10 administradores registran una ficha con dos clasificaciones y un documento único en menos de tres minutos, sin ayuda.
- **SC-002**: En un directorio de 1.000 contactos, al menos 9 de 10 participantes localizan una ficha por su documento y corrigen un teléfono en menos de un minuto.
- **SC-003**: En el 100 % de las altas, correcciones e importaciones, cada ficha tiene exactamente un documento y ninguna clasificación presenta un documento distinto.
- **SC-004**: El 100 % de los conflictos de documento deja intactas las fichas involucradas y muestra una causa comprensible.
- **SC-005**: En un archivo de 100 filas, 80 válidas y 20 inválidas, se crean exactamente 80 fichas y se identifican los 20 rechazos por fila y causa; no se crean fichas antes de confirmar.
- **SC-006**: La exportación coincide en el 100 % con la selección consultada, con una fila por contacto y un solo documento por fila.
- **SC-007**: Con 5.000 filas válidas se recupera el mismo trabajo al volver, se crean cero fichas antes de confirmar y exactamente 5.000 después. Con 5.001 filas se crean cero fichas.
- **SC-008**: Tras una interrupción temporal, los tres reintentos automáticos y una reanudación manual completan las filas pendientes sin duplicar altas; los errores de datos generan cero reintentos.
- **SC-009**: El 100 % de los recorridos UI definidos dispone de resultado reproducible, revisión visual en escritorio, tablet y móvil, ambos temas, teclado y foco, con evidencia registrada según la constitución.

## Assumptions

- La autenticación, los permisos, la empresa activa y los catálogos de países ya existen y se reutilizan.
- Cliente, Proveedor, Empleado y Socio son clasificaciones acumulables; ninguna clasificación cambia el documento de la ficha.
- El documento se conserva como texto para no perder ceros iniciales y el DV del NIT se trata como dato separado.
- Las fichas existentes con varios documentos no se resuelven escogiendo uno automáticamente: la migración debe seleccionar uno de forma explícita y auditable antes de aplicar la regla nueva.
- Las categorías, etiquetas, operaciones contables, nómina, impuestos, facturación electrónica y eliminación definitiva de contactos permanecen fuera de esta etapa.
- El límite de 5.000 filas y el procesamiento en segundo plano se mantienen como acuerdos de la primera etapa.
