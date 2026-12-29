# UI/UX: Gestión de sedes

## Navegación

Agregar “Sedes” en Configuraciones. La pantalla `/settings/branches` usa `PageHeader`, listado remoto y formulario lateral.

## Selector

El selector se inserta en la cabecera existente de `PanelSidebar`. Incluye Toda la compañía y sedes activas. Tiene estados de carga, vacío, error con reintento, búsqueda, foco, teclado, móvil y nombres largos.

## Consistencia del listado con Terceros

El directorio de sedes usa `ListResults` y su `DataTable`, igual que el directorio de terceros. Conserva Instrument Sans heredada, texto de celdas `text-sm` de 14 px, nombres `font-medium`, cabeceras, superficie y espaciados compartidos. El estado usa `StatusBadge` y la búsqueda usa `ListFilters` con `TextFilter`. El listado anterior utilizaba artículos con nombres de 16 px y etiquetas de estado propias.

Las columnas son Sede, Dirección, Estado y Acciones. La dirección admite varias líneas con ancho mínimo para evitar cortes excesivos en tablet. En móvil se usa la composición apilada de `DataTable`, con el estado junto al nombre y las acciones debajo. La paginación remota usa `Pager` y los metadatos del servidor, y vuelve a la primera página al cambiar búsqueda o tamaño.

El catálogo incluye historias de contenido habitual y largo, solo lectura, vacío, carga y fallo en `frontend/src/modules/organizations/branches/components/branch-directory.stories.tsx`.

## Evidencia de la comparación del listado, 2026-12-29

Revisión ejecutada en Chrome local sobre las pantallas Sedes y Directorio de terceros, con la sesión existente. Las capturas se registraron en las llamadas CUA de esta conversación y no se exportaron como archivos al repositorio.

| Recorrido | Viewport y tema | Resultado |
|---|---|---|
| Comparar nombres, cabeceras, tabla, estado y paginación | Escritorio, ventana de 1920 × 1032, claro y oscuro | Ambas pantallas usan la misma composición y escala tipográfica. La fila de terceros contiene más información y requiere más altura. |
| Comparar composición apilada y legibilidad | 390 × 824, claro y oscuro | Las dos pantallas conservan nombres y acciones legibles. Sedes presenta dirección y estado sin desbordar el documento. |
| Comparar composición tabular | 768 × 824, claro | La tabla conserva desplazamiento interno, cabeceras y paginación compartidas. Se añadió ancho mínimo a la dirección y se verificó con una segunda captura que el texto deja de cortarse excesivamente. |
| Buscar por teclado y limpiar | Escritorio, claro | Introducir una búsqueda inexistente y pulsar Enter muestra el estado filtrado vacío. Limpiar filtros recupera la sede. |

Se restauró el tema claro y se desactivó la emulación móvil al terminar. Esta revisión acredita el cambio de listado. Los formularios y otros recorridos de la feature conservan sus verificaciones pendientes.

Verificaciones del cambio aprobadas mediante los ejecutables locales invocados con npm, por el problema previo del lanzador pnpm. Tipos, lint sin advertencias, formato, documentación, 118 pruebas de frontend, build y build de Storybook. Se añadieron dos pruebas del directorio para paginación remota, edición del registro seleccionado y vista de solo lectura. La suite e2e automatizada completa no se ejecutó en esta revisión.

## Alcance no soportado

Cuando se elige una sede en una pantalla que aún opera a nivel de compañía, mostrar un aviso en español indicando que esa pantalla todavía presenta información transversal.

## Verificación visual

Revisar sidebar abierto y colapsado, viewport de 390 px, claro y oscuro, cierre del menú móvil, foco tras seleccionar y contenido largo.
