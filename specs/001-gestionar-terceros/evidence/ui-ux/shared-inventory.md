# Inventario compartido · T052

Propietario visual: `frontend/src/shared/`. Consumidores de negocio: `frontend/src/modules/third-parties/`; la página compone sesión, empresa, consultas y navegación. No se cambió `shared/ui/` ni se instaló otra biblioteca.

| Export | Propietario | Uso en terceros | Cambio |
|---|---|---|---|
| `PageHeader` | `shared/components/page-header.tsx` | Una cabecera de página, acción principal de alta | Reutilizado |
| `ListFilters` | `shared/components/list-filters.tsx` | Estado/búsqueda y filtros avanzados contados | Reutilizado |
| `TextFilter` | `shared/components/remote-data.tsx` | Búsqueda aplicada con Enter/botón, limpieza y label persistente | Reutilizado |
| `OptionSelect` / `Choice` | `shared/components/option-select.tsx`, `remote-data.tsx` | Estado, tipo, categoría, documentos, país y padre | Opciones de 44 px en móvil; story `LongOptions`; el resto de la composición se reutiliza |
| `ListResults` | `shared/components/remote-data.tsx` | Directorio, historial y revisión | Título/descripcion/actualización configurables; conserva filas ante error transitorio y las oculta ante 401/403/404 |
| `RemoteList` | `shared/components/remote-data.tsx` | Consumidor preexistente en stories; compone `ListResults` | Hereda la corrección transversal |
| `CollectionPanel` | `shared/components/collection-panel.tsx` | Ficha por bloques, jerarquía, etiquetas, preparación | Reutilizado; sin anidar dos superficies de resultados |
| `DataTable` / `TableLoading` | `shared/components/data-table.tsx` | Listados remotos; etiquetas locales; skeleton de taxonomías | Reutilizados; sin orden local para resultados remotos |
| `Pager` | `shared/components/remote-data.tsx` | Paginación y rango del servidor | Texto de recuperación «Ir a la primera página» |
| `StatusBadge` | `shared/components/status-badge.tsx` | Tercero, categorías y etiquetas | Reutilizado con texto visible |
| `Sheet` / `FormSheetContent` | `shared/ui/sheet.tsx` | Alta, edición y taxonomías | Reutilizados mediante props; sin modificar proveedor |
| `Dialog` / `DialogContent` | `shared/ui/dialog.tsx` | Estado, borrador, cambio de tipo e importación | Reutilizados mediante props; sin modificar proveedor |
| `useModalFocus` | `shared/hooks/use-modal-focus.ts` | Paneles y confirmaciones abiertos desde URL/estado | Nuevo: recuerda disparador, foco inicial seguro y retorno/fallback al título |
| `DefinitionList` | `shared/components/definition-list.tsx` | Datos registrados por bloques | Reutilizado |
| `AreaShell` / `DashboardShell` | página / `shared/layouts` | Marco y contexto existentes | Sin cambio en la fase correctiva |

Stories del propietario modificado: `shared/components/remote-data.stories.tsx`, incluida `FailedRefreshKeepsResults`; el estado de fallo inicial no lleva datos y se diferencia del fallo de actualización. Pruebas compartidas: `remote-data.test.tsx`. `build-storybook` verifica el catálogo; no se presenta como auditoría visual o de accesibilidad.

Comparación entre consumidores a 1440 y 390 px y ambos temas: capturas `AX01-directory`, `AX04-history` y `AX08-review`. Interacción de foco: confirmación de estado, panel de edición, alta, taxonomía y confirmación de importación. Las restricciones de negocio permanecen en el módulo: elegibilidad de hojas, nombres y documentos, estado del trabajo, mensajes y transformación de DTOs.
