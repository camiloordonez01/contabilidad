# Segunda revisión visual de Terceros · 23 de diciembre de 2026

Esta revisión corresponde a las nueve peticiones posteriores al cierre v2. La decisión más reciente restaura expresamente el marco gris de Kivo. Las capturas anteriores permanecen históricas y no certifican esta presentación.

[Resultados y límites](results.md) · [Galería](gallery.html) · [Comparación de seis pares](review-board.jpg) · [Manifiesto](captures.json) · [Convergencia](convergence.md)

| Petición | Cambio | Tarea |
|---|---|---|
| 1. Restaurar contenedor gris | `CollectionPanel` vuelve a marco `bg-muted/50` con resultados `bg-card` inset; story `KivoInsetSurface`, catálogo y contrato Kivo actualizados en el propietario. | T078 |
| 2. Importar/Exportar | Textos cortos con iconos de carga/descarga; progreso y errores conservados como estado separado. | T079 |
| 3. Nuevo/Crear con icono | Acciones de página y envío de alta usan `Plus`; títulos de diálogos conservan el nombre del recurso para orientar al usuario. | T079 |
| 4. Nuevo junto al título | `TaxonomyView` usa `PageHeader` con la acción a la derecha; en móvil se apila sin desbordar. | T079 |
| 5. Más filtros | Composición compartida `ListFilters`: encabezado, explicación, grupos con borde, opciones seleccionadas legibles y etiquetas largas desplazables. Conserva URL, contador y limpiar. | T080 |
| 6. Ver/Editar por tercero | Acciones de fila con icono y texto, rutas actuales y formulario de edición directo. También visibles en móvil. | T081 |
| 7. Detalle organizado | Resumen con icono de persona/empresa, estado, clasificaciones y acciones; cuadrícula adaptable de documentos, organización, contacto, dirección y persona relacionada. Historial y edición conservados. | T082 |
| 8. Badges y organización | `ClassificationBadges` y `LabelBadges` compartidos entre directorio y detalle; columnas de categoría/etiquetas. En móvil se muestran junto a la identidad. | T081 |
| 9. Modal compacto | Categorías y etiquetas usan `Dialog` con nombre, padre cuando corresponde, pie de acciones, foco inicial y desplazamiento acotado. Conserva errores, conflictos y descarte del borrador. | T083 |

## Evidencia renderizada

`e2e/third-parties-polish.spec.ts` recorre directorio → filtros → Ver → ficha → Editar directo → categorías/etiquetas → modal → duplicado → corregir → cancelar/seguir → crear. Se ejecuta en 1440×900, 768×1024 y 390×844, en claro y oscuro. Comprueba atributos y acciones visibles, alineación del encabezado, URL de filtros, foco inicial/retorno, borrador tras error/descarte y ausencia de overflow global.

La suite existente vuelve a verificar alta guiada, documentos por clasificación, árbol profundo, estados transversales, permisos, historial, importación/exportación y recuperación sobre la presentación nueva. Las capturas se guardan en v3 para conservar v2 intacta. Los datos y las respuestas de navegador son sintéticos y controlados.

## Referencia y alcance técnico

Se aplicaron constitución VI, política `shadcnuikit.md`, contrato Kivo y patrones de listado/formulario. La demo remota Kivo no pudo abrirse desde la herramienta web y el host de navegador conectado estaba indisponible; esta sesión no declara una comparación nueva contra la demo remota. La comparación usa el contrato visual documentado y los consumidores locales renderizados, junto con la instrucción explícita de restaurar el marco gris.

No hay cambios de backend, contratos HTTP, migraciones ni reglas de negocio en esta revisión. Los resultados anteriores de Nest/PostgreSQL siguen siendo históricos. Excel conserva su formato y las asociaciones de documento por clasificación conservan FR-033.
