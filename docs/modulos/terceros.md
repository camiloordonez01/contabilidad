# Módulo de terceros

## 1. Estado y fuentes

- **Estado del documento:** Preliminar con acuerdos funcionales; entrada para spec-kit.
- **Etapa documentada:** Primera etapa; actualización del 2026-12-20.
- **Prefijo de identificadores:** `TER`.
- **Fuente inicial:** [Borrador de funcionalidades MVP, sección Terceros](../../borrador%20funcionalidades%20MVP.md#terceros), líneas 5–28.
- **Fuente de los acuerdos:** respuestas explícitas de la persona responsable del producto durante la sesión de definición funcional, consolidadas en la sección 8.
- **Referencias del proyecto:** [Constitución](../../.specify/memory/constitution.md) y [fundamentos contables](../../frontend/docs/domain/accounting-foundations.md).
- **Artefactos de spec-kit (2026-12-21)**. [Especificación de la primera etapa](../../specs/001-gestionar-terceros/spec.md) y [lista de verificación de requisitos](../../specs/001-gestionar-terceros/checklists/requirements.md). Las [propuestas para revisión](../../specs/001-gestionar-terceros/spec.md#assumptions) complementan los acuerdos de la sección 8.

Las marcas siguen las [convenciones de documentación](../README.md#cómo-interpretar-los-documentos). **Acordado** significa confirmado funcionalmente, no implementado. Las propuestas complementarias están identificadas; las capacidades diferidas conservan sus IDs para mantener la trazabilidad.

Para la propuesta de datos se consultaron las guías de [terceros de Siigo](https://siigonube.portaldeclientes.siigo.com/crear-terceros-clientes-proveedores/) y [contactos de Alegra](https://ayuda.alegra.com/int/crea-e-importa-contactos-en-alegra-int), que describen identificación, nombres o razón social, ubicación y medios de contacto. Se usan como referencia de producto, no como requisitos normativos. El [instructivo del RUT de la DIAN](https://www.dian.gov.co/atencionciudadano/LMDP/Cercania-al-Ciudadano/Asistencia-al-Usuario/Instructivos/IN-CAC-0237.pdf) distingue el dígito de verificación del número del NIT; en esta definición se manejan por separado.

## 2. Objetivo y necesidades

Centralizar la identificación y los datos de los terceros con los que se relaciona el negocio, permitir su mantenimiento y organizarlos mediante clasificaciones, categorías y etiquetas.

En la primera etapa, el resultado esperado es un registro de terceros utilizable por la empresa, con información diferenciada para personas naturales y jurídicas, control de duplicados e intercambio mediante Excel. Las consultas financieras y de operaciones se reservan para etapas posteriores.

## 3. Alcance funcional

### Incluido en la etapa actual

- Listar, crear, consultar y editar contactos, incluidos Colombia y terceros extranjeros.
- Clasificar un mismo contacto simultáneamente como cliente, proveedor, empleado o socio, usando esos cuatro valores fijos.
- Diferenciar datos comunes, de persona natural y de persona jurídica.
- Deshabilitar y reactivar contactos; los deshabilitados pueden consultarse y corregirse.
- Bloquear duplicados dentro de cada empresa por país emisor, tipo y número de identificación.
- Administrar categorías jerárquicas padre/hija y etiquetas.
- Asignar una categoría opcional sin hijos y varias etiquetas opcionales a cada contacto.
- Importar contactos nuevos y exportar contactos en Excel `.xlsx`, con plantilla descargable para importar.
- Revisar una importación antes de confirmarla, importar las filas válidas y entregar un archivo con los errores.
- Autorizar las acciones únicamente a `admin` y `super-admin`, dentro de su empresa.

### Límites de esta definición

Esta etapa gestiona datos de terceros. Clasificar como empleado o socio no incorpora nómina ni procesos societarios. Calcular el DV no implica consultar ni certificar la inscripción del tercero ante la DIAN.

Los flujos no fijan pantallas, APIs, modelos de almacenamiento ni tareas técnicas. La especificación deberá convertir los acuerdos y propuestas seleccionadas en requisitos verificables.

### Fuera de la etapa actual

- **Resumen o estado de cuenta:** CxC, CxP y préstamos (`TER-C10`).
- **Historial de operaciones y documentos** (`TER-C11`).
- **Asociación de cuentas contables a categorías** y demás mecanismo contable que se hubiera inferido de esa mención (`TER-C13`).
- Responsabilidades tributarias, condición frente al IVA y demás configuración fiscal, aparte de la identificación básica.
- Eliminación definitiva de contactos.
- **Configuración general** (`TER-C14`): se conserva únicamente como mención futura, sin opciones ni requisitos en esta etapa.

Estas exclusiones son decisiones de alcance y no bloquean la especificación de la primera etapa.

## 4. Actores y acceso

| Actor | Acciones de la primera etapa | Alcance |
| --- | --- | --- |
| `admin` | Consultar, crear y editar contactos; deshabilitar y reactivar; importar y exportar; administrar categorías y etiquetas y sus asignaciones. | Su empresa. |
| `super-admin` | Las mismas acciones funcionales del módulo. | Su empresa; este documento no concede acceso a terceros de otras empresas. |
| Usuarios sin esos roles y personas sin autenticar | Sin acceso a las acciones del módulo en esta etapa. | Denegado. |

La política concreta es el acuerdo `TER-D17` y debe aplicarse conforme a las políticas vigentes del proyecto. La exportación y la revisión de una importación están sujetas al mismo alcance que las demás acciones. No se debe revelar un contacto ajeno al señalar un duplicado.

## 5. Conceptos del negocio

| Concepto | Significado en este módulo |
| --- | --- |
| Tercero / contacto | Registro de una persona natural o jurídica con la que se relaciona la empresa. En este documento ambos términos refieren al registro administrado. |
| Clasificación | Una o varias relaciones entre el tercero y la empresa: cliente, proveedor, empleado y socio. Es un catálogo fijo en esta etapa. |
| Tipo de persona | Natural o jurídica; determina los datos específicos requeridos. Es independiente de la clasificación. |
| Categoría | Agrupación definida por la empresa, organizada en una jerarquía padre/hija. El contacto puede tener una o ninguna. |
| Categoría sin hijos / hoja | Categoría que no tiene hijos, activos ni deshabilitados. Solo una hoja activa, con sus ancestros activos, admite nuevas asignaciones. |
| Etiqueta | Marca definida por la empresa, sin jerarquía, para identificar características. Un contacto puede tener varias o ninguna. |
| Deshabilitación | Retiro del uso operativo sin eliminar el registro ni sus asociaciones existentes. |
| País emisor | País que emitió el documento de identificación; es distinto del país de la dirección del contacto. |
| DV | Dígito de verificación del NIT colombiano. Se maneja separado del número y no participa en la clave para detectar duplicados. |
| Ruta de categoría | Secuencia de nombres desde la raíz hasta la categoría, por ejemplo `Comerciales / Mayoristas / Nacionales`; permite identificarla en los archivos. |

## 6. Capacidades y trazabilidad

Las líneas de fuente corresponden a la sección Terceros del borrador MVP. Los acuerdos detallados se encuentran en la sección 8.

| ID | Capacidad | Resultado funcional esperado | Estado y alcance | Fuente |
| --- | --- | --- | --- | --- |
| TER-C01 | Listar contactos | Consultar contactos activos por defecto y filtrar para incluir deshabilitados. | Acordado; etapa 1 | MVP L7–8; TER-D12 |
| TER-C02 | Crear contacto | Registrar su identidad y datos según el tipo de persona, sin duplicados en la empresa. | Acordado; etapa 1 | MVP L10; TER-D03 a TER-D05 |
| TER-C03 | Editar contacto | Corregir datos, identificación y tipo de persona, validando la información resultante y los duplicados. | Acordado; etapa 1 | MVP L11; TER-D18 |
| TER-C04 | Consultar contacto | Ver sus datos, clasificaciones, categoría, etiquetas y estado, aunque esté deshabilitado. | Acordado; etapa 1 | MVP L13 y L15; TER-D06, TER-D12 |
| TER-C05 | Deshabilitar y reactivar contacto | Conservar el registro y sus asociaciones; exigir reactivación para nuevos usos operativos. No eliminar definitivamente. | Acordado; etapa 1 | MVP L12; TER-D11, TER-D12 |
| TER-C06 | Importar contactos | Crear contactos nuevos desde una plantilla `.xlsx`, con revisión previa, bloqueo de duplicados, importación de filas válidas y archivo de errores. | Acordado; etapa 1 | MVP L9; TER-D02, TER-D15, TER-D16 |
| TER-C07 | Exportar contactos | Obtener un archivo `.xlsx` que incluya los datos y las asignaciones de categoría y etiquetas. | Acordado; etapa 1 | MVP L9; TER-D02, TER-D16 |
| TER-C08 | Clasificar contactos | Asignar varias de las cuatro clasificaciones fijas a un contacto. | Acordado; etapa 1 | MVP L18; TER-D03 |
| TER-C09 | Identificar tipo de persona | Diferenciar natural y jurídica y exigir los datos correspondientes. | Acordado; etapa 1 | MVP L19; TER-D04, TER-D18 |
| TER-C10 | Consultar resumen de cuenta | Intención conservada para una etapa posterior; sin reglas de saldos en esta definición. | Acordado: fuera de etapa 1 | MVP L14; TER-D01 |
| TER-C11 | Consultar historial | Intención conservada para una etapa posterior; sin cobertura documental definida ahora. | Acordado: fuera de etapa 1 | MVP L16; TER-D01 |
| TER-C12 | Administrar categorías y etiquetas | Mantener la jerarquía y etiquetas; asignar solo hojas activas, mover ramas, deshabilitar/reactivar y eliminar únicamente en los casos permitidos. | Acordado; etapa 1 | MVP L20–25; TER-D06 a TER-D10, TER-D13, TER-D14 |
| TER-C13 | Relacionar cuentas contables | Mención del borrador conservada como alcance futuro; no asociar cuentas en esta etapa. | Acordado: fuera de etapa 1 | MVP L26–27; TER-D01 |
| TER-C14 | Configuración general | Solo mención futura; sin opciones ni flujos actuales. | Acordado: fuera de etapa 1 | MVP L28; TER-D20 |

## 7. Flujos funcionales

Los flujos desarrollan los acuerdos para facilitar su uso con spec-kit. Su secuencia es funcional y no impone una navegación de interfaz.

### TER-F01 — Registrar un tercero

- **Capacidades:** `TER-C02`, `TER-C08`, `TER-C09`.
- **Condición inicial:** actor autorizado en su empresa.
- **Secuencia:**
  1. Seleccionar tipo de persona y completar identificación, datos específicos y clasificación o clasificaciones.
  2. Elegir, si se desea, una categoría activa sin hijos y etiquetas activas.
  3. Solicitar el registro.
  4. Validar datos y duplicados y, cuando corresponda, calcular el DV del NIT.
  5. Confirmar el registro y permitir su consulta.
- **Alternativas:** rechazar datos inválidos, duplicados o asignaciones no permitidas, indicando el motivo. Un duplicado debe señalar el contacto existente de la misma empresa.

### TER-F02 — Consultar y actualizar un tercero

- **Capacidades:** `TER-C01`, `TER-C03`, `TER-C04`.
- **Condición inicial:** actor autorizado; contacto de su empresa.
- **Secuencia:**
  1. Localizar y consultar el contacto; incluir deshabilitados mediante el filtro si hace falta.
  2. Corregir los datos necesarios, incluso tipo de persona o identificación.
  3. Validar los datos resultantes, los duplicados y las nuevas asignaciones.
  4. Guardar y consultar el resultado.
- **Alternativas:** la edición del contacto deshabilitado no lo reactiva. Cambiar el tipo de persona exige completar los datos correspondientes; el tratamiento de campos anteriores se concretará en la especificación sin presentarlos como datos vigentes del nuevo tipo.

### TER-F03 — Consulta comercial y contable diferida

**Fuera de etapa 1.** Se conserva este identificador para el futuro flujo de `TER-C10` y `TER-C11`. No genera pantallas, criterios de entrega ni tareas actuales.

### TER-F04 — Deshabilitar o reactivar un contacto

- **Capacidad:** `TER-C05`.
- **Condición inicial:** actor autorizado; contacto de su empresa.
- **Secuencia:**
  1. Consultar el contacto y solicitar deshabilitarlo o reactivarlo.
  2. Confirmar el cambio de estado conservando sus datos y asociaciones.
  3. Permitir su consulta y edición en ambos estados.
- **Resultado:** el deshabilitado queda excluido de nuevos usos operativos y nuevas asignaciones; el activo recupera su disponibilidad, con las restricciones propias de categorías y etiquetas.
- **Alternativa:** no existe acción de eliminación definitiva de contactos en esta etapa.

### TER-F05 — Organizar contactos con categorías y etiquetas

- **Capacidades:** `TER-C04`, `TER-C12`.
- **Condición inicial:** actor autorizado en su empresa.
- **Secuencia:**
  1. Crear o mantener categorías padre/hija y etiquetas.
  2. Para agregar hijos a una categoría asignada, retirar o reasignar primero todos sus contactos, incluidos los deshabilitados.
  3. Asignar como máximo una hoja activa y las etiquetas activas que correspondan a un contacto activo.
  4. Permitir mover categorías o ramas conservando las asociaciones, sin ciclos, sin ubicarlas bajo padres deshabilitados y sin convertir una categoría asignada en padre.
  5. Aplicar las reglas de deshabilitación, reactivación o eliminación de la sección 8.
- **Alternativas:** bloquear la asignación de categorías con hijos o de elementos deshabilitados. Una deshabilitación conserva las asociaciones previas; no se considera una nueva asignación.

### TER-F06 — Importar y exportar contactos

- **Capacidades:** `TER-C06`, `TER-C07`.
- **Condición inicial:** actor autorizado en su empresa.
- **Importación:**
  1. Descargar la plantilla `.xlsx` y completarla con contactos nuevos.
  2. Informar categoría por su ruta completa y etiquetas existentes cuando se requieran esas asignaciones.
  3. Cargar el archivo y revisar filas válidas e inválidas con sus motivos. Validar identidad, duplicados, datos por tipo, referencias y DV informado.
  4. Confirmar la importación de las filas válidas.
  5. Informar los registros incorporados y entregar un archivo con los errores de las filas no importadas.
- **Exportación:** obtener un `.xlsx` con datos de los contactos y sus asignaciones, dentro de la empresa autorizada.
- **Alternativas:** la importación no actualiza contactos existentes ni crea categorías o etiquetas. La revisión previa no autoriza incorporar un duplicado o una referencia que se haya vuelto inválida antes de confirmar.

## 8. Reglas de negocio y decisiones

### Acuerdos registrados

Todos los acuerdos siguientes fueron confirmados mediante respuestas explícitas de la persona responsable del producto en esta sesión de definición funcional. **Fecha de consolidación: 2026-12-20.** Las políticas transversales del proyecto continúan vigentes.

| ID | Decisión acordada | Capacidades relacionadas |
| --- | --- | --- |
| TER-D01 | Dejar fuera de esta etapa el resumen de cuenta, el historial de operaciones/documentos y la asociación de cuentas contables a categorías. | TER-C10, TER-C11, TER-C13 |
| TER-D02 | Incluir importación y exportación exclusivamente en Excel `.xlsx`, con plantilla descargable para importar. | TER-C06, TER-C07 |
| TER-D03 | Permitir varias clasificaciones simultáneas entre cliente, proveedor, empleado y socio; no crear clasificaciones nuevas en esta etapa. | TER-C08 |
| TER-D04 | Diseñar para Colombia e incluir terceros extranjeros. Registrar identificación básica y DV del NIT cuando corresponda; diferir los demás datos tributarios. | TER-C02, TER-C03, TER-C09 |
| TER-D05 | Bloquear duplicados por país emisor, tipo y número de identificación dentro de cada empresa, al crear, editar e importar; señalar el contacto existente. El DV no integra esta clave. | TER-C02, TER-C03, TER-C06 |
| TER-D06 | Permitir una categoría opcional y varias etiquetas opcionales por contacto; son independientes de las cuatro clasificaciones. | TER-C04, TER-C12 |
| TER-D07 | Organizar categorías en jerarquía padre/hija, sin códigos consecutivos; solo las categorías sin hijos pueden asignarse. | TER-C12 |
| TER-D08 | Bloquear la creación o incorporación de hijos bajo una categoría asignada hasta retirar o reasignar todos sus contactos. | TER-C12 |
| TER-D09 | Deshabilitar un padre deshabilita toda su rama y conserva las asociaciones existentes con contactos. Deshabilitar una etiqueta también conserva sus asociaciones y bloquea nuevas asignaciones. | TER-C12 |
| TER-D10 | Reactivar solo la categoría seleccionada, con sus ancestros activos; los descendientes requieren reactivación explícita. | TER-C12 |
| TER-D11 | Permitir deshabilitar y reactivar contactos, sin eliminación definitiva en esta etapa. | TER-C05 |
| TER-D12 | Mostrar contactos activos por defecto y ofrecer filtro de deshabilitados. Permitir consultar y corregir deshabilitados; exigir reactivación para nuevas asignaciones y usos operativos. | TER-C01, TER-C03, TER-C04, TER-C05 |
| TER-D13 | Permitir eliminar categorías sin hijos y etiquetas únicamente si nunca fueron asignadas. Retirar una asignación no vuelve eliminable un elemento que ya fue usado. | TER-C12 |
| TER-D14 | Permitir cambiar nombres y mover categorías o ramas conservando asociaciones; impedir ciclos, destinos deshabilitados y convertir una categoría asignada en padre. | TER-C12 |
| TER-D15 | Mostrar revisión previa de importación, incorporar las filas válidas al confirmar y entregar un archivo con errores. Crear contactos nuevos y bloquear duplicados, sin actualizar existentes. | TER-C06 |
| TER-D16 | Incluir categoría y etiquetas en importación y exportación. Para importar deben existir en la empresa: categoría activa sin hijos, identificada por ruta completa, y etiquetas activas; referencias inválidas generan error. | TER-C06, TER-C07, TER-C12 |
| TER-D17 | Solo `admin` y `super-admin` realizan las acciones del módulo, dentro de su empresa. | Todas las capacidades de etapa 1 |
| TER-D18 | Permitir corregir tipo de persona e identificación después de crear, exigiendo los datos del nuevo tipo y manteniendo el bloqueo de duplicados. | TER-C03, TER-C09 |
| TER-D19 | Calcular automáticamente el DV del NIT; si la importación lo informa, comprobarlo y rechazar la fila ante una diferencia. Manejarlo separado del número del documento. | TER-C02, TER-C03, TER-C06 |
| TER-D20 | Conservar configuración general solo como mención futura; todavía no se conocen sus opciones. | TER-C14 |

### Aplicación conjunta de las reglas

- Una categoría con hijos deshabilitados sigue teniendo hijos y no se convierte en hoja asignable.
- Conservar asociaciones tras deshabilitar no habilita nuevas asignaciones a ese elemento. La reactivación de un contacto no reactiva automáticamente su categoría o etiquetas.
- Los contactos deshabilitados participan en la detección de duplicados y en las restricciones para agregar hijos a su categoría.
- Mover una rama no cambia sus asociaciones ni convierte por sí mismo sus elementos deshabilitados en activos.
- El rechazo de una fila importada debe permitir reconocer la fila y la causa para corregirla y volver a importarla. No se deben incorporar otra vez las filas ya creadas.

### Propuestas complementarias para especificar

Estas propuestas desarrollan detalles no consultados individualmente; no se presentan como acuerdos explícitos:

- Buscar contactos por identificación y nombre; filtrar por estado, tipo de persona, clasificación, categoría y etiquetas.
- Exigir nombres de categorías únicos entre hermanas y nombres de etiquetas únicos en la empresa, ignorando espacios extremos y diferencias entre mayúsculas y minúsculas.
- No establecer un máximo funcional fijo de niveles de categorías; cualquier límite operativo deberá explicitarse durante la especificación.
- Crear contactos, categorías y etiquetas activos por defecto. Exportar el conjunto resultante de los filtros elegidos, incluyendo su estado y las asociaciones conservadas aunque sus elementos estén deshabilitados.

## 9. Información requerida

**Definición funcional propuesta por encargo de la persona responsable del producto**, quien delegó la selección de datos tomando como referencia otros sistemas contables. La obligatoriedad siguiente es una propuesta del producto, no una afirmación de exigencia fiscal. Los acuerdos explícitos sobre tipo de persona, identidad, categoría y etiquetas se mantienen.

### Datos comunes

| Dato | Obligatoriedad propuesta | Uso o condición |
| --- | --- | --- |
| Tipo de persona | Obligatorio | Natural o jurídica. |
| Clasificaciones | Al menos una | Una o varias entre cliente, proveedor, empleado y socio. |
| País emisor de identificación | Obligatorio | Parte de la identidad; no se deriva de la dirección ni de la nacionalidad. |
| Tipo de identificación | Obligatorio | Selección de un catálogo acorde con el documento y país emisor. |
| Número de identificación | Obligatorio | Conservar como identificador, incluidos ceros iniciales o letras cuando correspondan; el DV se informa por separado. |
| DV | Calculado, cuando corresponda al NIT colombiano | Si viene en una importación debe coincidir. Otros tipos de documento no usan este campo. |
| Correo electrónico | Opcional | Un correo principal; validar su formato si se informa. |
| Teléfono | Opcional | Teléfono de contacto con indicativo cuando corresponda. |
| Celular | Opcional | Número móvil de contacto. |
| País, departamento/estado/provincia y ciudad | Opcionales | Ubicación de la dirección, diferenciada del país emisor del documento; admitir equivalentes para extranjeros. |
| Dirección | Opcional | Dirección principal del contacto. |
| Código postal | Opcional | Complemento de la dirección. |
| Observaciones | Opcional | Información adicional del contacto. |
| Categoría | Opcional; como máximo una | Para nuevas asignaciones: hoja activa con todos sus ancestros activos. |
| Etiquetas | Opcionales; varias | Para nuevas asignaciones: existentes y activas. |
| Estado | Administrado por el sistema | Activo o deshabilitado; cambia mediante las acciones previstas. |

### Datos propios de persona natural

| Dato | Obligatoriedad propuesta | Uso o condición |
| --- | --- | --- |
| Nombres | Obligatorio | Nombres de la persona según su identificación. |
| Apellidos | Obligatorio cuando consten en el documento | Admitir personas extranjeras cuyo documento no distinga apellidos. |
| Nombre comercial | Opcional | Nombre con el que desarrolla su actividad, si lo utiliza. |

### Datos propios de persona jurídica

| Dato | Obligatoriedad propuesta | Uso o condición |
| --- | --- | --- |
| Razón social | Obligatorio | Denominación legal de la entidad. |
| Nombre comercial | Opcional | Denominación comercial, si difiere de la razón social. |
| Persona de contacto: nombre, cargo, correo y teléfono | Opcional | Una persona principal para comunicación con la entidad; no implica registrar representante legal ni otro tercero. |

El nombre mostrado se obtiene de nombres y apellidos para personas naturales, y de razón social para personas jurídicas. La clasificación no exige campos adicionales de nómina, contratación o participación societaria en esta etapa.

### Tipos de identificación

Como base por validar en spec-kit se propone contemplar NIT colombiano, cédula de ciudadanía, cédula de extranjería, tarjeta de identidad, registro civil, pasaporte, permiso por protección temporal e identificación fiscal o documento de identidad extranjero. No se asignan aquí códigos de reportes tributarios ni se afirma que todos sean válidos para cualquier proceso fiscal.

La especificación debe concretar catálogo, compatibilidad con tipo de persona y país, formatos y normalización para evitar duplicados equivalentes. El NIT colombiano debe separarse de su DV; las identificaciones extranjeras deben admitir sus formatos propios. Estos detalles no amplían el alcance hacia facturación electrónica o reportes fiscales.

## 10. Dependencias y límites con otros módulos

| Módulo o capacidad relacionada | Relación funcional | Alcance actual |
| --- | --- | --- |
| Identidad, acceso y empresa | Determinar actor, rol y empresa de los datos administrados. | Dependencia de etapa 1; respetar políticas existentes. |
| Catálogos de identificación y ubicación | Reconocer tipos de documento y países y registrar ubicación nacional o extranjera. | Concretar catálogo y validaciones durante la especificación. |
| Categorías y etiquetas de terceros | Organizar contactos y resolver las referencias incluidas en archivos. | Incluidas en este módulo; deben existir para importar asignaciones. |
| Ventas, compras y otros usos operativos | Utilizar posteriormente los contactos activos, respetando su estado. | Esta etapa no implementa operaciones de esos módulos. |
| Cartera, préstamos y contabilidad | Aportar en el futuro saldos, historial o relaciones contables. | Sin dependencia de entrega para esta etapa: TER-C10, TER-C11 y TER-C13 están diferidas. |

## 11. Escenarios de aceptación preliminares

Los escenarios vigentes se derivan de los acuerdos. Los detalles de datos propuestos deberán validarse al especificar. No representan pruebas técnicas ya implementadas. Se conservan los IDs de los escenarios diferidos.

| ID | Capacidades | Dado / cuando | Resultado observable esperado |
| --- | --- | --- | --- |
| TER-CA01 | TER-C01, TER-C02, TER-C04, TER-C08, TER-C09 | Un administrador registra una persona natural o jurídica con datos válidos y varias clasificaciones. | Puede consultar un único contacto con las clasificaciones y los datos correspondientes. |
| TER-CA02 | TER-C03, TER-C04, TER-C09 | Se corrige el tipo de persona o la identificación de un contacto. | Se exigen los datos del tipo resultante, se comprueban duplicados y la consulta refleja el cambio aceptado. |
| TER-CA03 | TER-C02, TER-C03, TER-C06 | Se intenta crear, modificar o importar un contacto cuya clave de identidad ya existe en la empresa, incluso deshabilitado. | Se bloquea el duplicado y se señala el contacto existente sin revelar datos de otras empresas. |
| TER-CA04 | TER-C10 | Consulta de resumen de cuenta. | Fuera de etapa 1; no genera criterio de entrega actual. |
| TER-CA05 | TER-C11 | Consulta de historial. | Fuera de etapa 1; no genera criterio de entrega actual. |
| TER-CA06 | TER-C05 | Se deshabilita y luego reactiva un contacto. | Se conserva el registro y sus asociaciones; no existe eliminación definitiva. |
| TER-CA07 | TER-C13 | Relación con cuentas contables. | Fuera de etapa 1; no genera criterio de entrega actual. |
| TER-CA08 | TER-C06 | Un Excel contiene filas válidas e inválidas y se confirma tras la revisión. | Se incorporan solo las válidas y se informa el resultado con archivo de errores; no se actualizan contactos existentes. |
| TER-CA09 | TER-C07 | Se exportan contactos de la empresa autorizada. | Se obtiene un `.xlsx` con los datos y las asignaciones de categoría y etiquetas correspondientes. |
| TER-CA10 | TER-C01 | Hay contactos activos y deshabilitados. | Se muestran activos por defecto y el filtro permite consultar los deshabilitados. |
| TER-CA11 | TER-C12 | Se intenta asignar una categoría con hijos, deshabilitada o con un ancestro deshabilitado. | Se rechaza la nueva asignación; una hoja activa con ancestros activos sí puede asignarse. |
| TER-CA12 | TER-C12 | Se intenta agregar un hijo a una categoría asignada a contactos activos o deshabilitados. | Se bloquea hasta retirar o reasignar todas las asignaciones actuales. |
| TER-CA13 | TER-C12 | Se deshabilita una categoría padre con descendientes y contactos asociados. | Toda la rama queda deshabilitada y se conservan las asociaciones. |
| TER-CA14 | TER-C12 | Se reactiva una categoría. | Solo cambia la seleccionada y se exige que sus ancestros estén activos; los descendientes mantienen su estado. |
| TER-CA15 | TER-C12 | Se solicita eliminar una categoría o etiqueta. | Solo se permite si nunca fue asignada y, para categorías, no tiene hijos; haber retirado asignaciones previas no habilita la eliminación. |
| TER-CA16 | TER-C12 | Se mueve una categoría o rama. | Se conservan asociaciones; se bloquean ciclos, padres deshabilitados y destinos que convertirían una categoría asignada en padre. |
| TER-CA17 | TER-C03, TER-C05, TER-C12 | Se consulta o corrige un contacto deshabilitado o se intenta darle una nueva asignación. | Consulta y corrección permitidas; nueva asignación o uso operativo exige reactivación. |
| TER-CA18 | TER-C01, TER-C03, TER-C06, TER-C07, TER-C12 | Un actor sin los roles admitidos o fuera de la empresa intenta una acción. | Se deniega la acción y se mantiene el aislamiento de datos. |
| TER-CA19 | TER-C02, TER-C03, TER-C06 | Se registra un NIT o se importa una fila con un DV informado que no coincide. | Se calcula el DV automáticamente; la fila con DV incorrecto se marca como inválida. |
| TER-CA20 | TER-C06, TER-C12 | Una fila referencia una categoría inexistente, con hijos o inactiva, o una etiqueta inexistente o inactiva. | La fila se marca con error y la importación no crea categorías ni etiquetas. |
| TER-CA21 | TER-C12 | Se deshabilita una etiqueta asignada y después se reactiva. | Se conservan las asociaciones; se bloquean nuevas asignaciones mientras esté deshabilitada y se permiten al reactivarla. |
| TER-CA22 | TER-C06 | Tras revisar un archivo, cambia una referencia o aparece un contacto duplicado antes de confirmar. | No se incorpora un registro que incumpla las reglas en el momento de confirmación y se informa el resultado. |

## 12. Preguntas pendientes y preparación para spec-kit

Se conservan los identificadores de las preguntas iniciales para mostrar su resolución. Las preguntas de capacidades diferidas no deben reabrirse como condiciones para entregar esta etapa.

| ID | Pregunta inicial | Estado y resolución o siguiente paso |
| --- | --- | --- |
| TER-P01 | Datos por tipo de persona, obligatoriedad, validaciones y cambios permitidos. | La selección de datos fue delegada; propuesta en sección 9. Identificación básica y correcciones acordadas en TER-D04, TER-D18 y TER-D19. Validar catálogo y formatos durante la especificación. |
| TER-P02 | Identidad única, duplicados y alcance. | Resuelta: TER-D05; concretar normalización por tipo de documento al especificar. |
| TER-P03 | Clasificaciones simultáneas o ampliables. | Resuelta: TER-D03; cuatro valores fijos y simultáneos. |
| TER-P04 | Eliminar, deshabilitar, reactivar y efectos sobre relaciones. | Resuelta para esta etapa: TER-D11 y TER-D12; sin eliminación de contactos. |
| TER-P05 | Diferencia y asignación de categorías y etiquetas, jerarquía y retiro. | Resuelta mediante TER-D06 a TER-D10, TER-D13 y TER-D14. Los detalles complementarios sobre nombres están marcados como propuestas en sección 8. |
| TER-P06 | Asignación y efectos de cuentas contables. | Diferida junto con TER-C13 por TER-D01; no bloquea esta etapa. |
| TER-P07 | Composición del resumen de cuenta y préstamos. | Diferida junto con TER-C10 por TER-D01; no bloquea esta etapa. |
| TER-P08 | Cobertura de documentos e historial. | Diferida junto con TER-C11 por TER-D01; no bloquea esta etapa. |
| TER-P09 | Formatos, errores, duplicados y actualización en importación/exportación. | Resuelta funcionalmente: TER-D02, TER-D05, TER-D15, TER-D16 y TER-D19. Concretar columnas y representación de valores durante la especificación. |
| TER-P10 | Actores, permisos y pertenencia por empresa. | Resuelta: TER-D17; ambos roles limitados a su empresa. |
| TER-P11 | Contenido de configuración. | Diferida por TER-D20: mención futura sin requisitos actuales. |
| TER-P12 | Búsqueda, filtros, consultas vacías y conflictos de edición. | Activos por defecto y filtro de deshabilitados acordados en TER-D12. Resto de filtros propuesto en sección 8; concretar ausencia de resultados y conflictos de edición al especificar. |

### Preparación de la primera etapa

1. Tomar como alcance vigente `TER-C01` a `TER-C09` y `TER-C12`, respetando los acuerdos `TER-D01` a `TER-D20`.
2. Validar las propuestas de datos y detalles complementarios al redactar la especificación. Definir catálogo y formatos de identificación, columnas de Excel, representación de clasificaciones/etiquetas y tratamiento de cambios durante una edición o importación.
3. Transformar los escenarios vigentes en historias, requisitos y criterios de éxito verificables. Excluir TER-CA04, TER-CA05 y TER-CA07 de la entrega actual.
4. Separar, si conviene, gestión de contactos, categorías/etiquetas e intercambio de archivos; estas agrupaciones no son prioridades aprobadas.
5. Registrar aquí los enlaces a los artefactos de spec-kit cuando se generen.

No es necesario decidir saldos, préstamos, documentos, cuentas contables ni opciones futuras de configuración para comenzar esta etapa.
