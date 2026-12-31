# H4 · Clasificación · Cierre del bloque 10

Fecha: 2026-12-30. Alcance: **T082–T085 y T083a**. FR-007 a FR-009 y FR-020 a FR-027, con comprobaciones de SC-001, SC-005 y SC-006 aplicables a H4. La aceptación conjunta y las mediciones con participantes pertenecen a T093–T094, bloque 11; no se ejecutaron aquí.

## Entrega y trazabilidad

- **T082 / FR-007, FR-009, FR-020, FR-023 a FR-027.** Categorías y etiquetas tienen navegación propia en Inventario, directorio por nombre/estado, paginación, detalle, alta, renombrado y estado reversible. Se usan `PageHeader`, `ListResults`, `Input`, `FormSheetContent`, `Dialog` y `StatusBadge`. Las claves de consulta incluyen compañía y permisos. El perfil exclusivo de clasificación no consulta productos ni unidades. El detalle conserva el token de impacto presentado; un 409 recarga el detalle autorizado, avisa y exige una segunda confirmación con operación nueva. Cancelar conserva el estado. Un resultado de guardado desconocido mantiene la operación y congela la propuesta hasta reintentar; los errores corregibles conservan el nombre y su relación accesible con el error.
- **T083 / FR-008, FR-009, FR-025, FR-026.** La ficha integra una categoría y varias etiquetas, distingue asociaciones inactivas y permite retirarlas. Solo ofrece clasificaciones activas para nuevas asociaciones y recorre todas las páginas de opciones. Si falta lectura de clasificación, omite ambos campos al guardar: no envía `null` ni `[]` para destruir relaciones ocultas. Campos personalizados existentes: repetición normalizada, conservación de valores y retirada del último campo de servicio en V6; las secciones vacías no aparecen en consulta.
- **T083a / prerrequisito visual de la ficha común.** La revisión inicial descubrió la clase `field` sin definición, controles nativos sin superficie y recorte de nombres largos. Se reemplazaron los campos de texto por `Input`, se aplicaron tokens existentes a selectores/textarea, se acotó el contenido del diálogo y se envolvieron los nombres de clasificación. El selector de fotos conserva el input accesible y presenta el botón «Seleccionar fotos». La regresión real de galería pasa. Se conservaron las [láminas anteriores](us4-clasificacion-overview-antes.png) y el [detalle anterior](us4-clasificacion-details-antes.png).
- **T084 / FR-022.** «Más filtros» es un diálogo con borrador, aplicación explícita, cierre y retorno del foco. Tipo, categoría, etiqueta y marca cuentan una vez cada uno. Búsqueda y estado permanecen visibles. Los criterios se conservan en URL, se combinan por intersección y reinician página. Limpiar elimina explícitamente las claves anteriores. `products-queries.ts` ya incluye el objeto completo de filtros en la clave: se reutilizó ese contrato, ampliando `ProductFilters` y la serialización HTTP, sin duplicar estado de consulta. `parseProductSearch` valida vistas, UUID, paginación y valores cerrados.

## Verificaciones ejecutadas

| Control | Resultado | Evidencia |
| --- | --- | --- |
| T073 · HTTP real | 11/11 | [Log HTTP](bloque-10-http.log) |
| T074 · integración PostgreSQL | 11/11 | [Log integración](bloque-10-integration.log) |
| T075 / V6 + regresión de galería | 5/5: cuatro recorridos V6 y una regresión H2 | [Log real final](bloque-10-v6-green.log) |
| UI H4 y consumidores | 19/19 | [Log UI final](bloque-10-ui-green.log) |
| `pnpm check` | Formato, lint sin advertencias, tipos, 29 suites / 165 pruebas y documentación: OK | [Log check](bloque-10-check.log) |
| `pnpm build` | OK | [Log build](bloque-10-build.log) |
| Revisión visual comparativa final | Sin defectos bloqueantes en los estados capturados | [Galería](us4-clasificacion-visual.html), [resumen](us4-clasificacion-overview.png), [detalle](us4-clasificacion-details.png), [revisión](us4-clasificacion-revision.md) |

V6 real crea Telas, Lavable y Exterior; combina categoría, etiqueta, marca y el valor personalizado «algodón»; comprueba contador, primera página, URL, recarga y limpieza; conserva Ancho/Composición al corregir repetición; añade y retira Duración en servicio; cancela y vuelve a confirmar deshabilitación tras intercambiar productos sin cambiar el total de vínculos. Los tests HTTP/integración comprueban aislamiento, permisos, omisión parcial, asociaciones inactivas, concurrencia e impacto en ambas clasificaciones.

La UI adicional verifica edición sin lectura de clasificación, navegación de solo consulta, impacto sin conteos no autorizados, carga, colección vacía, búsqueda vacía, página fuera de rango y recuperación; renombrado, deshabilitación y reactivación tras recargar; propuesta congelada tras error de red; nombres largos, teclado, contención y restauración del foco, tacto y consumidores existentes. No se inventa un conteo cero cuando la API omite ese dato por permisos.

## Comparación visual e interacción

Referencia: capturas Kivo de T004 ya disponibles en `evidence/ui/kivo-{tamaño}-{tema}.png`, con sus metadatos y URL de origen. El acceso web directo a Kivo no estuvo disponible durante este chat; se utilizó esta referencia local identificada. Se consultó el [catálogo Dashboard UI](https://shadcnuikit.com/blocks/dashboard-ui) para tablas, formularios y diálogos; la composición es propia y reutiliza las piezas de Balance, sin atribuir código premium.

La [galería comparativa](us4-clasificacion-visual.html) permite abrir originales y variar el ancho de comparación. Incluye Productos y Terceros antes (H3) y después, y las referencias existentes de `DataTable`, `ListResults` y `MoneyDisplay`. El [manifiesto](us4-clasificacion-manifest.json) registra 42 capturas de matriz y 8 estados auxiliares, con URL sintética, tamaño, tema, fuente y foco. Todos los documentos y diálogos capturados pasan las comprobaciones de desbordamiento horizontal; los controles de filtros tienen una altura renderizada de al menos 40 px. Los tokens nativos de formulario establecen un mínimo de 44 px.

| Tamaño | Temas | Revisión y evidencia |
| --- | --- | --- |
| 1440 × 900 | Claro y oscuro | [Directorio claro](ui/clasificacion/h4-desktop-light-directory.png), [oscuro](ui/clasificacion/h4-desktop-dark-directory.png): carcasa inset, jerarquía, tabla, nombre largo y foco. Panel de error, confirmación, asociaciones, filtros, Productos y Terceros en la misma matriz. Activación por foco/Enter, selección nativa por teclado, tabulación contenida, Escape y retorno al disparador/registro. |
| 768 × 1024 | Claro y oscuro | [Directorio claro](ui/clasificacion/h4-tablet-light-directory.png), [oscuro](ui/clasificacion/h4-tablet-dark-directory.png): se conserva el sidebar de Balance, el nombre se envuelve y los paneles tienen desplazamiento propio. Se comprueban acciones y cierre táctil además de foco. |
| 390 × 844 | Claro y oscuro | [Directorio claro](ui/clasificacion/h4-mobile-light-directory.png), [oscuro](ui/clasificacion/h4-mobile-dark-directory.png): sidebar replegado, listado apilado, acciones visibles y campos acotados. Activación táctil, retirada de etiqueta inactiva, guardado, filtros, recarga y limpieza sin pérdida ni desbordamiento. |

Se compararon márgenes, densidad, bordes, superficies, tipografía Instrument Sans, jerarquía, estados, foco y pie de paginación. La primera inspección detectó los defectos que originaron T083a; tras corregirlos se regeneraron las 50 capturas y se revisaron las dos láminas finales en un contexto visual separado. La revisión final no detectó bloqueantes. Diferencias justificadas: contenido de administración en vez del dashboard de proyectos, panel lateral por patrón de formularios de Balance, tabla administrativa en vez de tarjetas de métricas y sidebar conservado en tableta. El selector nativo cerrado acota nombres extensos; el nombre completo permanece en la opción y en la ficha. No se usa ese recorte esperado como equivalencia visual píxel a píxel con Kivo.

Estados auxiliares: [carga](ui/clasificacion/h4-loading.png), [vacío](ui/clasificacion/h4-empty-collection.png), [sin coincidencias](ui/clasificacion/h4-empty-search.png), [error](ui/clasificacion/h4-error.png), [solo consulta](ui/clasificacion/h4-read-only.png), [impacto restringido](ui/clasificacion/h4-restricted-impact.png), [reintento de propuesta](ui/clasificacion/h4-ambiguous-save.png) y [renombrado/reactivación](ui/clasificacion/h4-rename-reactivate.png).

## Reproducción y estado operativo

Desde la raíz, `pwsh -NoProfile -File specs/004-gestionar-productos/evidence/run-bloque-10.ps1 -Area Integration`, luego `-Area E2E`, y después `-Area UI`. El último ejecuta V6 y galería secuencialmente sobre fixtures reales. El runner configura variables solo para el proceso, usa la base aislada `_test` en puerto 5544 y Garage de pruebas y no imprime credenciales. La UI usa 4175 y la API efímera 4176.

Desde `frontend/`, anteponer `%APPDATA%/npm` y el directorio real de Node a `PATH`; ejecutar `pnpm check`, `pnpm build` y, con `E2E_PORT=5178`, `pnpm exec playwright test e2e/product-taxonomy-ui.spec.ts --workers=2 --output=../specs/004-gestionar-productos/evidence/playwright-bloque-10-ui`. Desde raíz, `node specs/004-gestionar-productos/evidence/build-taxonomy-review.cjs` regenera comparación y manifiesto. No hace falta reconstruir Storybook: no se modificaron componentes compartidos, stories ni tokens.

La raíz estaba en `feature/branches`; frontend, backend e infraestructura en `staging`. Se conservaron los cambios heredados de los cuatro repositorios, incluida la modificación de `infrastructure/README.md`. No hubo commits, cambios de rama, publicaciones ni edición de `.env`. [Estado final de repositorios y entorno](bloque-10-repos.json). No hay hooks de implementación registrados: `.specify/extensions.yml` no existe. Checklist `requirements.md`: 16/16, sin cambios en sus marcadores.

## Límites y siguiente bloque

**T082–T085 y T083a completas.** SC-005 y SC-006 cuentan aquí con evidencia de H4 y la regresión directamente afectada; la comprobación conjunta sigue pendiente. La conservación de valores de SC-001 se prueba sintéticamente, pero no se ejecutó el estudio de 9/10 participantes ni se infieren tiempos o aciertos humanos.

Sigue **bloque 11, T086–T094**: verificación conjunta, V1 heredado, integridad, rendimiento, operación, aceptación con participantes y revisión final de los cuatro recorridos. Ninguna tarea de ese bloque se inició ni se marcó en este chat.
