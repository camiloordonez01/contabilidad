# Inventario > Productos · Ejecución en chats separados

**Entrega inicial de 11 bloques y 94 tareas.** La evolución incorpora los bloques 12 a 18 y las tareas T095–T142. El primer incremento utilizable termina en el bloque 03. Los bloques 05, 08 y 10 completan los siguientes recorridos. El bloque 11 verifica la entrega inicial.

## Cómo empezar y reanudar

Abre cada chat en el mismo espacio de trabajo de Contabilidad. Espera a que termine el anterior y pega este mismo mensaje. No necesitas adjuntar su conversación.

```text
$speckit-implement
Trabaja en specs/004-gestionar-productos. Lee ejecucion-por-chats.md y continuidad.md de esa carpeta.
Ejecuta solo el primer bloque pendiente de la tabla, incluidas sus pruebas y evidencia. Si quedó a medias, retómalo. Comprueba el estado real de los repositorios y de tasks.md antes de editar.
Marca [X] solo lo completado, actualiza continuidad.md y detente al terminar ese bloque. Indica qué se verificó, qué quedó pendiente y qué bloque sigue. No avances al siguiente bloque en este chat.
```

Para elegir un bloque concreto, cambia «el primer bloque pendiente» por el número y rango de la tabla. Si hay un requisito previo sin resolver, retoma ese punto y deja constancia. El número identifica el bloque, no la cantidad de chats ya abiertos.

## Secuencia

| Bloque | Tareas | Cantidad | Área | Resultado esperado |
| --- | --- | ---: | --- | --- |
| 01 | [T001–T016](tasks.md#L19) | 16 | Preparación y fundamentos | Entorno aislado, permisos, migraciones y transacciones |
| 02 | [T017–T027](tasks.md#L51) | 11 | Catálogo · backend | API de productos, unidades y ciclo de vida |
| 03 | [T028–T034](tasks.md#L65) | 7 | Catálogo · interfaz y MVP | Primer recorrido utilizable de extremo a extremo |
| 04 | [T035–T046](tasks.md#L83) | 12 | Identificación · backend | Campos personalizados, búsqueda y fotografías privadas |
| 05 | [T047–T051](tasks.md#L98) | 5 | Identificación · interfaz | Búsqueda por características y galería completa |
| 06 | [T052–T060](tasks.md#L114) | 9 | Precios · datos y Terceros | Capacidad pública de clientes y esquema comercial |
| 07 | [T061–T065](tasks.md#L126) | 5 | Precios · operación y API | Tarifas, asignación y consulta comercial transaccional |
| 08 | [T066–T072](tasks.md#L131) | 7 | Precios · interfaz | Listas y consulta para quien atiende al cliente |
| 09 | [T073–T081](tasks.md#L149) | 9 | Clasificación · backend | Categorías, etiquetas y vínculos por empresa |
| 10 | [T082–T085 y T083a](tasks.md#L162) | 5 | Clasificación · interfaz | Organización del catálogo y validación de la última historia |
| 11 | [T086–T094](tasks.md#L172) | 9 | Verificación conjunta | Integridad de la entrega, rendimiento, operación y experiencia de uso |

Los bloques siguen el orden de [tasks.md](tasks.md) y las siete fases del [plan](plan.md#secuencia-de-implementación-y-trazabilidad). Se separan por entregas y riesgo. Una sesión de cinco tareas que integra precios puede costar tanto como una con más tareas de preparación. Se preservan los [14 grupos de tareas paralelizables](tasks.md#ejemplos-de-trabajo-paralelo) dentro de sus bloques. Trabajar en un solo chat a la vez evita escrituras simultáneas sobre archivos compartidos.

## Reglas para cada sesión

1. **Ubicar la feature.** Aplicar el flujo de `$speckit-implement`, incluyendo hooks, prerrequisitos y revisión de checklists. Confirmar que la carpeta activa es `specs/004-gestionar-productos`. Si el puntero local quedó en otra feature, usar `SPECIFY_FEATURE_DIRECTORY` para esta sesión y verificar la ruta resuelta antes de editar. No regenerar la especificación, el plan ni la lista de tareas.
2. **Reconstruir el estado.** Consultar [continuidad.md](continuidad.md), las casillas de [tasks.md](tasks.md) y los cambios y pruebas reales. Las casillas son la fuente de progreso. Si una sesión se interrumpió, revisar el trabajo parcial antes de repetirlo. Si hay discrepancias, reconciliarlas con evidencia y conservar el trabajo ajeno.
3. **Elegir el alcance.** Retomar primero un bloque con un fallo de cierre pendiente. En otro caso, tomar el que contiene la primera tarea abierta. Dentro de ese rango ejecutar solo las pendientes y sus verificaciones, respetando las dependencias. Si todo está cerrado, informar el estado y no iniciar otro flujo automáticamente.
4. **Cuidar el contexto.** Aplicar la [constitución](../../.specify/memory/constitution.md) y las guías del área. Localizar primero la fase, sus requisitos y los contratos pertinentes con búsquedas dirigidas. Consultar el resto del diseño según la skill. Mantener logs grandes y capturas fuera de la conversación. En el traspaso basta con ruta, resultado y causa de cualquier fallo.
5. **Validar sin mezclar hitos.** Marcar `[X]` en `tasks.md` cuando la tarea se haya realizado. En tareas destinadas a escribir pruebas antes de la implementación, verificar que se descubren y que el fallo inicial corresponde a la funcionalidad pendiente. Registrar ese caso y el bloque que deberá dejarlo en verde. Un error de entorno o una regresión imprevista no cuentan como ese resultado esperado. No adelantar la implementación de otra fase para ocultarlos.
6. **Cerrar el bloque.** Aplicar los controles del área y los puntos de control que correspondan. Ejecutar en serie las suites que comparten base `_test`. Un fallo pendiente en una tarea secuencial impide ejecutar sus dependientes. En un grupo `[P]` conservar lo que sí se pudo terminar. Completar el traspaso incluso si el bloque queda abierto. El cierre del bloque no equivale al cierre de la feature.

### Repositorios y continuidad

La raíz, `backend/`, `frontend/` e `infrastructure/` tienen estados Git independientes. Comparar las ramas y los cambios de la raíz y de cada área afectada antes y después. Al preparar esta guía, la raíz, backend y frontend estaban en `feature/branches`, infraestructura en `staging` con una modificación previa de `README.md`. Verificar el estado actual en lugar de asumir que sigue igual.

Los artefactos de la feature estaban sin seguimiento en Git al preparar el plan. Abrir un chat nuevo en el mismo directorio conserva esos archivos. Si se cambia de clon o worktree, comprobar que estén disponibles tanto los documentos como los cambios de cada repositorio. No ejecutar commits, cambios de rama ni publicaciones como parte del traspaso salvo petición expresa.

### Evidencia común

Los archivos de evidencia nombrados en los bloques se guardan bajo `specs/004-gestionar-productos/evidence/`. En los bloques de interfaz aplicar [UI/UX](ui-ux.md#evidencia-exigida-al-implementar) y la [guía de verificación](../../frontend/docs/engineering/verification.md). Registrar capturas comparables con Kivo en 1440 × 900, 768 × 1024 y 390 × 844, claro y oscuro, teclado, foco, tacto, contenido largo, estados alternativos y diferencias justificadas. Si no se puede verificar un recorrido, mantener su tarea de evidencia pendiente.

## Alcance de cada bloque

### 01 · Preparación y fundamentos · T001–T016

Fases 1 y 2. Cerrar T001–T004 antes de T005. Preparar datos, referencia visual y esquema. Integrar Identity, permisos en la sesión, pool, recibos, reglas compartidas, validación de versiones e impacto.

**Validación del bloque.** Probar instalación y arranque, límites entre contextos, revocación, reintento sin duplicación y rollback con T005–T007. Conservar la referencia visual previa a cualquier cambio compartido.

**Referencias.** [Acceso](contracts/access.md), [modelo transaccional](data-model.md#estado-y-cambios-simultáneos), [preparación](quickstart.md#2-preparar-entornos-aislados).

**Traspaso.** entorno.md, esquema.md, referencia-ui.md y fundamentos.md.

### 02 · Catálogo · backend · T017–T027

Preparar T017–T020, incluido el caso de navegador que se completará al integrar la interfaz. Implementar la semilla de unidades, identidad, ficha, directorio paginado, edición, auditoría y estado. Exponer los contratos iniciales.

**Validación del bloque.** Ejecutar T017–T019 contra el backend. Verificar ambos órdenes de alta con y sin referencia, quitar una referencia en conflicto, código repetido, unidad fija y distinción entre base ausente y cero. Dejar identificado el caso T020 para el bloque 03.

**Referencias.** [Unicidad](data-model.md#unicidad-y-recuperación-del-producto), [catálogo HTTP](contracts/http.md#catálogo), [confirmaciones](contracts/http.md#confirmaciones-y-conflictos).

**Traspaso.** Pruebas del catálogo y nombres definitivos de rutas, DTO y migraciones.

### 03 · Catálogo · interfaz y MVP · T028–T034

Integrar dinero exacto sin alterar otros consumidores, consultas, aviso de empresa, directorio, ficha, panel, permisos, ruta y retorno al listado. Usar las respuestas reales del bloque 02.

**Validación del bloque.** Repetir T017–T020 y V1 con la parte aplicable de V7. Crear un artículo y un servicio, editar, deshabilitar, reactivar y volver al listado con su contexto. Probar conflictos y alcance por empresa. Revisar H1 en los dos temas y los tres tamaños.

**Referencias.** [UI/UX H1](ui-ux.md#h1--registrar-y-mantener--fr-001-a-fr-006-fr-009-fr-020-a-fr-027), [recorridos](quickstart.md#4-recorridos-de-aceptación).

**Traspaso.** us1-catalogo.md y sus capturas.

### 04 · Identificación · backend · T035–T046

Preparar T035–T038. Implementar campos, galería, migraciones, coincidencias por valor, perfiles de Storage, WebP limitado a Productos, miniaturas, descargas y limpieza de objetos. Coordinar el guardado con los recibos de T014.

**Validación del bloque.** Ejecutar T035–T037 con PostgreSQL y Garage. Comprobar principal, límites de FR-012, aislamiento de binarios, rollback, commit incierto y limpieza sin pérdida de referencias. Dejar T038 preparado para el bloque 05.

**Referencias.** [Ciclo de fotos](data-model.md#ciclo-de-fotos), [multipart](contracts/http.md#ficha-y-fotos), [decisiones](research.md).

**Traspaso.** Resultados de almacenamiento, formato del manifiesto y pruebas de búsqueda.

### 05 · Identificación · interfaz · T047–T051

Conectar el editor de campos, la selección múltiple, el cambio de principal y la galería privada con ficha y directorio. Gestionar cambios de empresa, cancelación y liberación de imágenes temporales.

**Validación del bloque.** Ejecutar T035–T038 y V2/V3 más binarios de V7. Distinguir las botellas por «750 ml», verificar un resultado por ficha, ampliación, archivo inválido, reintento y descarte. Revisar H2 en móvil y escritorio. La medición completa de SC-002 queda en T088/T092.

**Referencias.** [UI/UX H2](ui-ux.md#h2--identificación-e-imágenes--fr-010-a-fr-013-fr-021-a-fr-023), [V2 y V3](quickstart.md#4-recorridos-de-aceptación).

**Traspaso.** us2-identificacion.md y sus capturas.

### 06 · Precios · datos y Terceros · T052–T060

Preparar T052–T055. Incorporar la capacidad autorizada de Terceros y los modelos y migraciones de listas, importes y asignaciones. Preservar la independencia entre esquemas.

**Validación del bloque.** Probar acceso parcial, clientes elegibles y suspendidos, creación de esquema, FK internas y claves de tarifa y vínculo. Registrar por separado los casos de resolución, API y navegador que esperan implementación en 07 y 08.

**Referencias.** [Contrato de Terceros](contracts/access.md#contrato-nuevo-de-terceros), [precios](data-model.md#precios-y-asociación--h3).

**Traspaso.** Contrato público definitivo, migración y pruebas pendientes por consumidor.

### 07 · Precios · operación y API · T061–T065

Implementar repositorios, mappers, lecturas por lote, validación de elegibilidad, asociación, tarifas y resolución comercial. Exponer la API y sus errores. Incluir todas las versiones de la propuesta y el impacto al deshabilitar.

**Validación del bloque.** Ejecutar T052–T054. Probar sustitución concurrente, base modificada durante un retiro, vigencia inclusiva, tarifa superior, cero y ausencia de precio. Un fallo de Terceros debe impedir confirmar un importe. Preparar los datos para T055.

**Referencias.** [Listas y clientes](contracts/http.md#listas-y-clientes), [tabla de decisión](contracts/http.md#consulta-comercial), [impacto](data-model.md#impacto-de-deshabilitar).

**Traspaso.** Matriz de respuestas, estados HTTP, versiones y resultado de las carreras.

### 08 · Precios · interfaz · T066–T072

Construir directorio, edición de listas, tarifas por lote, asignación, sustitución, desvinculación y consulta desde Productos. Separar los avisos de retiro de tarifa y desvinculación.

**Validación del bloque.** Ejecutar T052–T055 y V4/V5. Comprobar las tres consultas con y sin lista, el perfil sin administración, respuestas tardías y nueva confirmación tras conflicto. Revisar H3 con ambas apariencias.

**Referencias.** [UI/UX H3](ui-ux.md#h3--listas-y-consulta-comercial--fr-014-a-fr-019), [acceso](contracts/access.md).

**Traspaso.** us3-precios.md, matriz de precios y capturas.

### 09 · Clasificación · backend · T073–T081

Preparar T073–T075. Migrar el catálogo existente. Implementar clasificaciones, conteos, relaciones, reglas de asociación y filtros combinados con los campos del bloque 04.

**Validación del bloque.** Ejecutar T073–T074. Probar empresas distintas, renombrado, asociaciones inactivas, edición sin permiso de clasificación y cambio de vínculos con igual total. Verificar que deshabilitar exige volver a confirmar. Reservar la ejecución completa de T075 para 10.

**Referencias.** [Integridad](data-model.md#impacto-de-deshabilitar), [catálogo](contracts/http.md#catálogo), [permisos](contracts/access.md).

**Traspaso.** Resultados de migración, filtros y conflictos de impacto.

### 10 · Clasificación · interfaz · T082–T085

Completar directorios, asociación, control de permisos y filtros. Integrar los campos personalizados ya creados en 05 y preservar la navegación y las ediciones previas.

La corrección de prerrequisito T083a pertenece a este mismo bloque: restablecer los estilos del formulario común y filtros, envolver nombres largos y presentar en español el selector de fotos, con regresión de galería y matriz visual.

**Validación del bloque.** Ejecutar T073–T075 y V6. Verificar Telas, Lavable, Exterior y Duración, filtros combinados y vínculos inactivos. Volver a probar que editar sin acceso a clasificación no elimina asociaciones. Revisar H4 y regresiones en la ficha común.

**Referencias.** [UI/UX H4](ui-ux.md#h4--organización--fr-007-a-fr-009-fr-022), [recorridos](quickstart.md#4-recorridos-de-aceptación).

**Traspaso.** us4-clasificacion.md y sus capturas.

### 11 · Verificación conjunta · T086–T094

Preparar T086–T089 y validar límites de entrada, almacenamiento y recuperación en T090. Regenerar OpenAPI sobre la base preparada antes de verificar en T091. Ejecutar los controles de frontend y las mediciones de T092–T094.

**Validación del bloque.** Verificar V1–V7 y SC-001–SC-006. Registrar los 40 tiempos, las pruebas con participantes reales y la revisión visual integrada. Informar resultados pendientes con su tarea exacta. Solo declarar la entrega completa si se satisfacen todos los criterios.

**Referencias.** [Controles](quickstart.md#3-ejecutar-controles-automáticos), [SC-002](quickstart.md#medición-de-sc-002), [evidencia visual](ui-ux.md#evidencia-exigida-al-implementar).

**Traspaso.** operacion.md, backend.md, frontend.md, aceptacion.md y revision-visual.md.

## Cómo dividir una sesión exigente

Si queda poco contexto, guarda el último avance coherente en la [bitácora](continuidad.md) y continúa el mismo bloque en otro chat. Estos cortes son opcionales y evitan separar un grupo de trabajo simultáneo.

| Bloque | Corte alternativo | Reanudar con |
| --- | --- | --- |
| 01 | Tras T009, una vez preparada la composición del contexto | T010–T016, acceso y consistencia |
| 04 | Tras T043, con modelos y búsqueda listos | T044–T046, almacenamiento, limpieza y HTTP |
| 11 | Tras T092, con los controles automáticos registrados | T093–T094, aceptación y revisión final |

T093 necesita mediciones reales de diez participantes. Preparar la muestra y los casos con antelación. Si faltan resultados, conservar T093 abierta e indicar qué datos faltan. No inventar participantes, tiempos ni valoraciones. Mantener las revisiones de cada historia desde su propio bloque.

## Revisión final opcional en un chat nuevo

Cuando estén completas las tareas y su evidencia, revisar el conjunto siguiendo el [flujo del proyecto](../../flujo%20spec%20kit.md). Mensaje sugerido:

```text
$speckit-converge
Revisa specs/004-gestionar-productos contra la implementación real y la evidencia de los 11 bloques. Verifica los 27 requisitos, los seis criterios de éxito, los contratos y los recorridos V1–V7. Informa pendientes y regresiones por prioridad.
```

Si la revisión identifica trabajo adicional, conservar las tareas terminadas y añadir las correcciones trazables al final de `tasks.md` y a la bitácora.

## Evolución de la 004

T093 conserva su estado de aceptación con participantes. Continuar con los siguientes bloques.

- Bloque 12 · T095–T100 · Actualizar requisitos y criterios.
- Bloque 13 · T101–T107 · Probar migración con registros.
- Bloque 14 · T108–T114 · Probar altas y reintentos.
- Bloque 15 · T115–T122 · Probar restricciones del árbol.
- Bloque 16 · T123–T128 · Probar identificación.
- Bloque 17 · T129–T135 · Probar árbol.
- Bloque 18 · T136–T142 · Verificar backend y OpenAPI.
