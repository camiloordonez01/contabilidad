# Revisión visual integrada · T094

## Modales de listas y catálogo móvil

Crear y editar listas usa Dialog con título, descripción, nombre y fechas. Se conserva la validación, el reintento del mismo guardado y la revisión de versión. Al cancelar, el foco vuelve al botón de apertura.

En móvil el catálogo muestra pestañas en una sola fila desplazable, mantiene visible la selección al regresar y reúne búsqueda y Filtrar en una fila. Productos agrupa miniatura, nombre, tipo, referencia, precio y estado en la celda principal. Listas de precios reúne vigencia, fechas y estado bajo el nombre. Las acciones conservan sus áreas táctiles de 44 px.

Se extendió TableIconAction a los directorios de Terceros y Sedes, las categorías y etiquetas de Terceros y su vista agrupada. Los nombres accesibles, permisos y restricciones de edición, estado y eliminación se conservan. Historial e importación mantienen su composición de consulta.

| Vista | Evidencia |
| --- | --- |
| Nueva lista en modal | [Escritorio](ui/precios/h3-desktop-light-form.png) · [Móvil](ui/precios/h3-mobile-dark-form.png) |
| Catálogo compacto | [Productos](ui/clasificacion/h4-mobile-dark-products-after.png) · [Listas](ui/precios/h3-mobile-dark-directory.png) |
| Catálogo a 320 px y selección al regresar | [Productos oscuro](ui/clasificacion/catalog-320-dark-products.png) · [Listas claro](ui/clasificacion/catalog-320-light-lists.png) |
| Terceros con acciones de iconos | [Escritorio](ui/clasificacion/h4-desktop-light-third-parties-after.png) · [Móvil](ui/clasificacion/h4-mobile-dark-third-parties-after.png) |
| Sedes con tooltip y foco de edición | [Escritorio](ui/branches-icons-1440-light.png) · [Móvil](ui/branches-icons-390-dark.png) |

Se revisaron las capturas renderizadas del catálogo a 320 px y de Sedes a 390 px: pestañas en una fila, controles sin desbordamiento, foco visible y acciones táctiles. Los recorridos de navegador verifican ambos temas, navegación con Atrás y devolución del foco al cerrar la edición. Se corrigió la restauración de foco de Sedes cuando se reconstruye la fila de origen.

Pasaron las 77 pruebas de navegador de navegación, precios, clasificación, jerarquías y adaptación móvil de Terceros. `pnpm check` pasó (formato, lint, tipos, 166 pruebas unitarias y documentación), al igual que la compilación de producción. La verificación de esta revisión usa API simulada; no se ejecutaron recorridos contra el backend real.

## Asignar cliente en diálogo

Asignar cliente abre un diálogo centrado con el estilo compartido de Kivo y foco inicial en la búsqueda. Cancelar devuelve el foco al botón. La selección consulta el vínculo y sustituye la búsqueda por la confirmación de asignación o reemplazo. Los errores de preparación aparecen dentro del diálogo y los controles se bloquean mientras se consulta.

Pasaron ocho pruebas de navegador con API simulada. Los seis recorridos visuales cubren 1440 × 900, 768 × 1024 y 390 × 844 en ambos temas, apertura por teclado, cancelación, foco, búsqueda y transición a la confirmación. Los otros dos verifican cancelación del reemplazo y revisión tras conflicto. Se comparó el diálogo con los de Añadir tarifa y Consulta de precio.

[Escritorio claro](ui/precios/h3-desktop-light-assign-client.png) · [Móvil oscuro](ui/precios/h3-mobile-dark-assign-client.png). Los JSON adyacentes registran fuente, foco, ruta y ausencia de desbordamiento.

## Lista en dos columnas, diálogos de tarifas y acciones compactas

La información de la lista ocupa la columna izquierda y las pestañas Productos y Clientes la derecha en escritorio. En pantallas estrechas se apilan. Añadir tarifa abre un diálogo con búsqueda, elección de producto e importe válido antes de incorporar el cambio. Guardar tarifas permite revisar el lote, cancelar conservando el borrador y confirmar el envío. Retirar tarifa agrupa la identidad del producto y la lista y destaca el precio que se aplicará.

Las acciones del catálogo usan el componente compartido `TableIconAction`, con icono, nombre accesible y tooltip. En Productos y Listas de precios, las opciones de estado se agrupan bajo los tres puntos. Se comprobó la apertura con teclado y el regreso del foco al cerrar la confirmación. La referencia de disposición de acciones fue [AdminCN Users](https://preview.themewagon.com/admincn/apps/users/list/), consultada en Chromium. Se adaptó ese patrón a los tokens de Kivo.

| Recorrido | Evidencia |
| --- | --- |
| Información a la izquierda y tarifas a la derecha | [Escritorio](ui/precios/h3-desktop-light-detail.png) · [Móvil](ui/precios/h3-mobile-dark-detail.png) |
| Añadir tarifa con importe y producto seleccionados | [Escritorio](ui/precios/h3-desktop-light-add-tariff.png) · [Móvil](ui/precios/h3-mobile-dark-add-tariff.png) |
| Revisión antes de guardar y cancelación del lote | [Escritorio](ui/precios/h3-desktop-light-save-tariffs.png) · [Móvil](ui/precios/h3-mobile-dark-save-tariffs.png) |
| Retiro con precio base e identificación del producto | [Escritorio](ui/precios/h3-desktop-light-withdraw.png) · [Móvil](ui/precios/h3-mobile-dark-withdraw.png) |
| Iconos, tooltip y menú de opciones | [Menú](ui/precios/h3-row-menu.png) · [Productos](ui/clasificacion/h4-desktop-light-products-after.png) |

Pasaron 52 pruebas de navegador y siete comprobaciones finales de adición, revisión y acciones por fila. La prueba de los nuevos diálogos cubre 1440 × 900, 768 × 1024 y 390 × 844 en claro y oscuro. Se verificó que un importe inválido bloquea la incorporación y que cancelar la revisión conserva el borrador y evita escribir. Los recorridos mantienen las pruebas de conflicto, versiones e idempotencia. Las capturas y sus JSON comprueban fuente, foco y desbordamiento con datos de API simulada.

## Fichas de producto y listas de precios · revisión posterior

La ficha de producto coloca la galería a la izquierda en escritorio y antes de los datos en móvil. Precio base, consulta, estado e información comparten una tarjeta. Se muestran tipo y unidad también entre los datos para mantener una composición útil cuando faltan referencia o marca. Consultar precio abre un diálogo que contiene cliente, fecha y resultado, devuelve el foco al cerrar y descarta respuestas pendientes de una consulta cerrada.

La ficha de listas usa Volver a listas sobre la cabecera, un solo título y acciones, seguida de un resumen de estado, vigencia y fechas. Productos y Clientes tienen selección visible. El listado permite Ver, Editar y Deshabilitar o Reactivar según permisos. Las acciones de edición y estado conservan la ruta y los filtros. El cambio de estado vuelve a consultar el impacto autorizado.

| Recorrido | Evidencia |
| --- | --- |
| Producto con foto, información y clasificación, a 1440 px y 390 px | [Escritorio](ui/clasificacion/h4-desktop-light-product-detail.png) · [Móvil](ui/clasificacion/h4-mobile-dark-product-detail.png) |
| Consulta comercial en diálogo, resultado y foco al cerrar | [Escritorio claro](ui/precios/h3-desktop-light-quote.png) · [Móvil oscuro](ui/precios/h3-mobile-dark-quote.png) |
| Lista con nombre largo, fechas, pestañas y tarifas | [Escritorio](ui/precios/h3-desktop-light-detail.png) · [Móvil](ui/precios/h3-mobile-light-detail.png) |
| Listado con acciones por fila | [Acciones autorizadas](ui/precios/h3-row-actions.png) · [Escritorio](ui/precios/h3-desktop-light-directory.png) · [Móvil](ui/precios/h3-mobile-dark-directory.png) |

Las capturas se contrastaron con las superficies y acciones de Kivo y Terceros ya registradas. Los recorridos H3 y H4 cubren claro y oscuro a 1440 × 900, 768 × 1024 y 390 × 844. Se verificaron teclado, toque, desplazamiento de la galería, permisos, filtros, confirmaciones con conflicto de versión y respuestas tardías de consulta. Los JSON adyacentes registran viewport, fuente, ruta y ausencia de desbordamiento global y de diálogos. Las pruebas de esta revisión utilizan API simulada.

Verificación de esta revisión completada con 51 pruebas de navegador de precios y clasificación, siete comprobaciones finales de las vistas de precios y una de cierre y reapertura de la consulta sin retener el cliente anterior. `pnpm check` pasó con 166 pruebas unitarias. La compilación de producción pasó. La prueba de respuestas tardías conserva el resultado de la consulta vigente. Los escenarios con backend real no se ejecutaron en esta revisión.

## Catálogo con pestañas, acciones por fila y ficha de producto

La revisión usa datos simulados en Chromium a 1440 × 900, 768 × 1024 y 390 × 844, en claro y oscuro. Cada captura de Inventario tiene un JSON con ruta, tema, tamaño, foco y métricas de desbordamiento. Las pruebas usan la API simulada del repositorio y el archivo de foto de prueba.

| Recorrido | Evidencia |
| --- | --- |
| Catálogo › Categorías. Pestañas con icono, selección visible, foco, flechas y regreso con Atrás. Acciones de fila con nombre largo y estado visible. | [Escritorio claro](ui/clasificacion/h4-desktop-light-catalog.png) · [Tablet claro](ui/clasificacion/h4-tablet-light-catalog.png) · [Móvil oscuro](ui/clasificacion/h4-mobile-dark-catalog.png) |
| Categorías y Etiquetas. Alta sin subtítulo, verificación de duplicado, restauración del foco, edición y cambio de estado con impacto autorizado. | [Alta](ui/clasificacion/h4-desktop-light-new-category.png) · [Etiquetas](ui/clasificacion/h4-mobile-dark-labels.png) · [Confirmación](ui/clasificacion/h4-desktop-light-confirmation.png) |
| Productos. Acciones Ver, Editar y Deshabilitar desde la fila. La ficha agrupa información, clasificación, precio y fotos. | [Listado](ui/clasificacion/h4-desktop-light-products-after.png) · [Ficha de escritorio](ui/clasificacion/h4-desktop-light-product-detail.png) · [Ficha móvil](ui/clasificacion/h4-mobile-dark-product-detail.png) · [Foto móvil](ui/clasificacion/h4-mobile-dark-product-gallery.png) |
| Formulario de producto. Descripción rectangular y etiquetas con tarjeta seleccionable, foco y estado comprobable. | [Descripción](ui/clasificacion/h4-mobile-dark-description.png) · [Etiquetas](ui/clasificacion/h4-mobile-dark-associations.png) |

Se contrastaron las superficies, radios y botones con [Kivo](ui/kivo-desktop-light.png), la disposición de acciones con [Terceros](ui/terceros-desktop-light-directory-focus.png) y la selección por tarjeta con [Shadcn Admin Checkbox](https://shadcnadmin.com/components/checkbox). Las pestañas usan una retícula de dos columnas en móvil para mostrar todos los destinos autorizados sin desplazamiento lateral. Se utilizó la historia `PanelSidebar / Catalog` para documentar la entrada única. Las pruebas verifican que el enlace heredado de clasificación lleva al listado y que deshabilitar desde una fila conserva el filtro y transmite la versión y el impacto.

## Ajustes de formularios, filtros y navegación · 30 de diciembre de 2026

Se compararon los campos con la imagen aportada por el usuario. El fondo tenue, el contorno violeta al enfocar y los selectores redondeados se aplican a los formularios compartidos. Los controles táctiles tienen 44 px de alto en móvil. La alta de producto conserva el panel lateral con acciones fijas y la de categoría usa un diálogo centrado. La barra de resultados contiene búsqueda y Filtrar. El subtítulo y Nuevo aparecen en la cabecera de página.

| Recorrido | Escritorio claro | Móvil oscuro |
| --- | --- | --- |
| H1 · Nombre y unidad, foco y cancelación | [Producto](ui/clasificacion/h4-desktop-light-new-product.png) | [Producto](ui/clasificacion/h4-mobile-dark-new-product.png) |
| H4 · Alta, validación y retorno del foco | [Categoría](ui/clasificacion/h4-desktop-light-new-category.png) | [Categoría](ui/clasificacion/h4-mobile-dark-new-category.png) |
| H4 · Menú, combinación y limpieza | [Filtros](ui/clasificacion/h4-desktop-light-filter-menu.png) | [Filtros](ui/clasificacion/h4-mobile-dark-filter-menu.png) |
| AX-01 · Ubicación y cabecera del directorio | [Terceros](ui/terceros-desktop-light-directory-focus.png) | [Terceros](ui/terceros-mobile-dark-directory-focus.png) |

Los recorridos de Playwright con datos simulados cubren los dos temas en escritorio, tablet y móvil. Se verificaron el nombre largo, el foco por teclado, el toque y los estados de error. Cada captura de Inventario tiene un JSON con ruta, fuente, viewport y comprobación de desbordamiento. La [lista de precios en tablet](ui/precios/h3-tablet-light-form.png) muestra los campos de fecha. Las historias de referencia son `UI/Dialog`, `Sistema/Formularios/OptionSelect` y `Sistema/Datos/FilterMenu / Advanced`. En Terceros se reprodujo el retorno involuntario al directorio y se verificó la salida a Sedes y el regreso a Categorías con Atrás en 1440 y 390 px.

## Revisión de navegación y listados · 30 de diciembre de 2026

Los recorridos H1, H3 y H4 usan datos simulados de Playwright. Se verificaron las cuatro páginas a 1440 × 900, 768 × 1024 y 390 × 844 en claro y oscuro. Los archivos JSON junto a cada captura registran ruta, foco, fuente, dimensiones y desbordamiento. Las pruebas comprobaron que el documento y los diálogos caben en la ventana.

| Recorrido | Comprobación | Capturas |
| --- | --- | --- |
| H1 · FR-020 a FR-024 | Encabezado único, acción de alta, filtros, retorno al directorio y limpieza de criterios. En móvil se agrupan tipo, unidad y referencia, y se identifica el precio base. | [Escritorio](ui/clasificacion/h4-desktop-light-products-after.png) · [Móvil](ui/clasificacion/h4-mobile-light-products-after.png) |
| H3 · FR-014 a FR-019 | Búsqueda, estado, vigencia, paginación, alta y regreso a la fila. El menú con solo permiso de precios abre directamente los destinos autorizados. | [Escritorio](ui/precios/h3-desktop-light-directory.png) · [Móvil](ui/precios/h3-mobile-dark-directory.png) |
| H4 · FR-007 a FR-009 y FR-022 | Abrir la flecha de Productos, comprobar el destino actual, entrar en Etiquetas y regresar con el navegador. Se probaron teclado, toque, menú plegado, error, reintento, detalle y retorno del foco. | [Submenú](ui/clasificacion/h4-desktop-light-submenu.png) · [Móvil](ui/clasificacion/h4-mobile-dark-submenu.png) · [Etiquetas](ui/clasificacion/h4-tablet-light-labels.png) |

Se compararon la cabecera, los márgenes, los botones redondeados y el marco de resultados con [Kivo en escritorio](ui/kivo-desktop-light.png), [Kivo en móvil](ui/kivo-mobile-light.png) y [Terceros](ui/terceros-desktop-light-directory-focus.png). Los listados de Inventario usan la misma superficie, cabecera de tabla y paginación que Terceros. El botón de alta ocupa una segunda línea en móvil para mantener un área táctil de 44 px.

La historia `PanelSidebar / NestedMenu` reproduce el tercer nivel. Las pruebas `product-taxonomy-ui.spec.ts`, `product-pricing-ui.spec.ts`, `inventory-access.spec.ts` y `navigation.spec.ts` cubren los recorridos. Se verificaron también Configuraciones › Sedes, los enlaces antiguos con filtros y el acceso tras iniciar sesión. Pasaron 68 pruebas de navegador y dos comprobaciones adicionales de navegación. La revisión de esta corrección utilizó respuestas simuladas, sin ejecutar los escenarios con backend real.

## Alcance y trazabilidad

Se contrastan T034/H1, T051/H2, T072/H3 y T085/H4 con `ui-ux.md`, la política
visual de Balance/Kivo y las guías de listados, formularios y verificación.
La primera inspección encontró capturas prematuras de Terceros y fotos aún
cargando. Se corrigió el instrumento para esperar contenido, fuentes y red,
y desplazar miniaturas lazy antes de la captura final. No se usa aquel
contact sheet como prueba de conformidad final.

La suite `product-integrated-real.spec.ts` repite los cuatro recorridos con
backend real, PostgreSQL y Garage en 1440×900, 768×1024 y 390×844, claro y
oscuro. Las acciones de escritorio recorren Tab y Enter hasta el control;
tablet y móvil usan tacto. Los campos mantienen etiquetas y errores
asociados, y la corrección conserva valores. Se comprueba que la página
no desborda horizontalmente, la foto persiste al reactivar y cancelar una
confirmación devuelve el foco a su disparador.

| Recorrido | Evidencia del conjunto |
| --- | --- |
| H1 · FR-004–FR-009 | Alta inválida y corrección, formulario y ficha, artículo/servicio, identidad inmutable y ciclo de estado. |
| H2 · FR-010–FR-013, FR-021–FR-023 | Coincidencia personalizada visible, búsqueda, galería JPEG autenticada, miniaturas, error de foto conservando ficha y retorno. |
| H3 · FR-014–FR-019 | Formulario y listado de precios integrados; la suite H3 real y sintética conserva asignación, cancelación, retiro, importes y conflictos de la evidencia de T072. |
| H4 · FR-020–FR-027 | Formulario de clasificación y nombre largo en directorio/detalle; V6 repite filtros, campos y cambio de impacto. |
| Transversal · V7 | Acceso, sesión, recuperación de página, enlace directo y cambio de compañía; tablas, carga, vacío, errores, acceso revocado y caducidad en Storybook. |
| Consumidores | Terceros antes y después en las seis combinaciones, perfil de compañía, logo, edición en línea y zoom nativo. |

## Comparación y diferencias justificadas

La referencia son las capturas Kivo registradas en los mismos tamaños y
temas en `ui/kivo-*.png`. La composición conserva Instrument Sans, superficies
semánticas, marcos suaves, jerarquía, anillo de foco y áreas de navegación.
Los directorios operativos muestran filas, filtros y formularios de negocio;
no reproducen las métricas del dashboard de referencia. En móvil, el
directorio se apila y los formularios ocupan el ancho disponible para
mantener lectura y controles utilizables. Los errores conservan mensajes
textuales y no dependen solo del color.

La galería compara Productos y Terceros junto a Kivo; las láminas reúnen
los originales para revisión. `integrated-manifest.json` conserva URL
sintética, tamaño, tema real, entrada, fuente, foco y fecha. La galería
`bloque-11-visual.html` permite abrir cada captura a resolución completa.
Las historias compartidas suman 54 capturas de nueve estados en seis
combinaciones. El conjunto integrado final debe contener 66 capturas:
once estados, tres tamaños y dos temas.

## Defectos encontrados y resolución

| Hallazgo | Corrección y verificación |
| --- | --- |
| Etiquetas del formulario cambiaban al aparecer el error | Labels explícitos y `aria-describedby`; foco al primer inválido y corrección sin perder contenido. |
| Galería/miniaturas sin autorización | API autenticada, URLs temporales asociadas al blob, carga lazy y liberación; JPEG servido y error sin perder ficha. |
| Confirmación de estado no devolvía foco | `useModalFocus` y disparador identificado; cancelación comprobada por teclado y tacto. |
| Cambio de estado confirmado permanecía como error | Recibo mínimo seguido de GET; V1 real y prueba unitaria. |
| Logo transparente de compañía sobre gris | Lienzo blanco al mostrar imagen, como exige la feature 002; el vacío conserva superficie semántica. Las seis variantes reales del logo vuelven a ejecutarse. |
| Prueba de perfil esperaba cerrar una edición en línea | Comprueba ahora éxito, botón deshabilitado y formulario conservado, según el diseño vigente. |

## Resultado final

La repetición integrada final pasó 7/7, con 66 capturas y 54 de historias compartidas. Se inspeccionó `bloque-11-review-2.jpg` frente a Kivo: ficha y galería cargada, error de foto, lista, clasificación con texto largo, Terceros antes/después y estados compartidos, en las seis combinaciones. No se observaron defectos visuales bloqueantes en los estados mostrados. El estado de carga de tarifas capturado en H3 escritorio claro forma parte de la cobertura de carga; las otras variantes y la evidencia previa T072 cubren la lista disponible para operar. Se conservaron foco visible, jerarquía, superficies y contenido sin desbordar la página.

SC-006 cuenta con la evidencia automatizada de teclado/tacto de H1–H4, foco y corrección de errores, más las matrices previas de T034/T051/T072/T085 y las regresiones conjuntas. T094 completa. La suite real global pasó 61/61 y se registra en `frontend.md`; T092 cerrada. Esta inspección acredita las vistas y estados documentados, no una auditoría exhaustiva de todas las pantallas del sistema. SC-001 y SC-003 necesitan los diez participantes reales diferidos por el usuario y constan en `aceptacion.md`.
