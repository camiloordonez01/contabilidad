# Cabeceras de tablas como Kivo Members

Revisión solicitada el 2026-12-26, basada en la captura de la barra de filtros enviada por el usuario y la [referencia Members](https://nextjs-project-management-dashboard-kivo.shadcnadmin.com/members). Composición propia sobre los componentes existentes; no se incorpora código premium.

## Contrato vigente

- La cabecera de CollectionPanel contiene únicamente sus controles. No muestra título, subtítulo ni cantidad de registros; el título y la descripción opcional conservan su función de contexto accesible.
- La búsqueda muestra un placeholder; los selectores muestran su valor actual. Los labels siguen asociados a los controles, visualmente ocultos solo dentro de la barra. Los formularios y el modal avanzado conservan sus labels visibles.
- Los controles se alinean horizontalmente en escritorio y se adaptan al ancho móvil; se conserva la altura táctil y el desplazamiento local de las tablas.
- Exportar no muestra el resumen de cantidad. Sus estados de progreso, error y reintento se conservan. Las cantidades siguen en el pie de paginación.
- Directorio, categorías y etiquetas comparten la cabecera. Historial y revisión de importación, que no tienen toolbar, comienzan directamente en los resultados sin reservar una banda vacía.
- Los PageHeader de las pantallas conservan sus títulos. No se cambian las columnas, filtros, contratos HTTP ni la paginación.

Propietarios: CollectionPanel, ListFilters, TextFilter y OptionSelect; ExportThirdPartiesButton retira el resumen duplicado y TaxonomyTable deja de producir el conteo de cabecera. Stories: [CollectionPanel](../../../../frontend/src/shared/components/collection-panel.stories.tsx), incluyendo el caso sin toolbar, y [ListFilters](../../../../frontend/src/shared/components/list-filters.stories.tsx).

## Evidencia reproducible

Pruebas: [third-parties-refinements.spec.ts](../../../../frontend/e2e/third-parties-refinements.spec.ts) y [third-parties-polish.spec.ts](../../../../frontend/e2e/third-parties-polish.spec.ts). La matriz usa 1440 × 900, 768 × 1024 y 390 × 844, en claro y oscuro, con API simulado y contenido largo. Comprueba nombres accesibles, labels fuera del flujo visual, placeholders, alineación de controles, ausencia de encabezados duplicados, navegación, filtros, teclado, foco, paginación y ausencia de overflow del documento/área principal. Incluye carga, datos, vacío, error/reintento y los listados sin toolbar.

| Vista      | Escritorio claro                        | Móvil oscuro                          |
| ---------- | --------------------------------------- | ------------------------------------- |
| Directorio | [Captura](desktop-light-directory.png)  | [Captura](mobile-dark-directory.png)  |
| Categorías | [Captura](desktop-light-categorías.png) | [Captura](mobile-dark-categorías.png) |
| Etiquetas  | [Captura](desktop-light-etiquetas.png)  | [Captura](mobile-dark-etiquetas.png)  |

Otros consumidores: [historial](desktop-light-history.png) y [revisión de importación](desktop-light-import-review.png). Cada captura nueva tiene un JSON con URL, viewport y resultado de la comprobación de overflow. [Referencia Kivo capturada](reference-kivo-members.png).

Antes del cambio, conservado desde la revisión inmediatamente anterior: [directorio escritorio](before-desktop-light-directory.png), [directorio móvil](before-mobile-light-directory.png) y [categorías](before-desktop-light-categorías.png).

## Directorio de terceros

El directorio usa el mismo **Filtrar** agrupado que categorías y etiquetas. Los grupos son Estado, Tipo de persona, Clasificaciones, Categoría y Etiquetas. Las clasificaciones y etiquetas permiten selección múltiple; las opciones seleccionadas muestran marca y el contador del botón. La búsqueda permanece visible como placeholder. `Limpiar filtros` vive dentro del menú y conserva la limpieza completa de URL, página y asociaciones. Exportar queda como acción compacta junto a los filtros, sin texto de cantidad duplicado.

La captura de [directorio escritorio claro](desktop-light-directory.png) y [directorio móvil oscuro](mobile-dark-directory.png) corresponde a la composición actual. La regresión del directorio pasó en los seis tamaños/temas de `third-parties-polish.spec.ts`; la prueba de la feature cubre además el menú en escritorio ([registro](directory-refinements.log)).

## Jerarquía de categorías y filtros agrupados

La tabla de categorías ahora presenta una rama visual por fila: sangría por profundidad, línea de conexión, icono de carpeta y un control circular para expandir/colapsar cada nodo. El control global **Colapsar árbol / Expandir árbol** permite revisar rápidamente una colección extensa; las ramas colapsadas conservan el estado mientras se consulta la tabla. La vista plana se usa cuando hay búsqueda o un estado filtrado, para evitar ocultar coincidencias.

**Filtrar** abre un menú agrupado inspirado en la referencia enviada: `Filtrar por` → grupos `Estado` y `Estructura` → opciones `Todos`, `Activas`, `Deshabilitadas`, `Con subcategorías` y `Categorías hoja`, con selección visible y `Limpiar filtros` al pie. El menú queda abierto al seleccionar para permitir combinar criterios y se cierra al limpiar. El estado sigue en `organizacionEstado` y reinicia la página. El botón conserva el nombre accesible `Más filtros` para teclado y lectores de pantalla, aunque el texto visible es `Filtrar`.

Evidencia adicional: [categorías colapsadas en escritorio claro](desktop-light-categories-collapsed.png), [menú de filtros agrupados](desktop-light-categories-filter-menu.png), [contraste claro](desktop-light-categorías.png) y [contraste oscuro](desktop-dark-categorías.png).

## Verificaciones

- `pnpm test`: 12 archivos y 54 pruebas unitarias aprobadas ([registro](unit.log)).
- `pnpm exec playwright test e2e/third-parties-refinements.spec.ts e2e/third-parties-polish.spec.ts --workers=2`: 16 pruebas aprobadas ([registro](e2e.log)). Incluye los tres viewports, ambos temas, directorio, categorías, etiquetas, historial, importación, modal y estados. El recorrido específico de jerarquía y menú agrupado aprobó 1 prueba ([registro](taxonomy-e2e.log)).
- `pnpm build`: aprobado ([registro](build.log)). La mejora de jerarquía y filtros también quedó verificada en [build de taxonomy](taxonomy-build.log).
- `pnpm format:check` y `pnpm check:docs`: aprobados tras la implementación.

Pendientes de entorno: los escenarios e2e de backend real y zoom nativo siguen fuera de esta revisión; las pruebas funcionales con API simulada y el reflujo a 320 px/200 % están cubiertos en la suite existente.
