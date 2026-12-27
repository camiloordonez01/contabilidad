# Cierre de sesión y tablas móviles

## Cierre de sesión

Se reprodujo un bucle al cerrar sesión desde terceros: al perder la sesión, los efectos de normalización de búsqueda y cambio de empresa intentaban navegar otra vez a la ruta protegida mientras el router redirigía al login. Se observaban advertencias repetidas de coincidencia de ruta y el menú quedaba sin completar la navegación.

La página ahora normaliza la URL y responde al cambio de empresa solo con sesión autenticada. El bloqueo por cambios sin guardar también se limita a una sesión autenticada: una revocación o salida en otra pestaña debe permitir retirar el editor y llegar al login. Se mantienen la limpieza de estado privado, el POST de logout, el aviso de fallo del servidor y la confirmación de borradores durante navegación normal.

## Tablas y pie en móvil

- `DataTable` y `ListResults` incorporan `mobileLayout="stacked"`, utilizado por terceros, categorías y etiquetas. Bajo 640 px las celdas visibles se apilan por registro, conservando tabla y encabezados accesibles.
- Documento y estado del tercero quedan juntos, con badges de clasificación y asociaciones debajo. Las acciones se agrupan al pie del registro. Categorías y etiquetas muestran su estado en la primera celda; las categorías conservan jerarquía y colapso, con sangría móvil limitada para no ocultar ramas profundas.
- `Pager` usa dos líneas: rango/tamaño, luego Anterior/Página/Siguiente. Los controles móviles miden al menos 44 px. En escritorio conserva su disposición horizontal.
- El conteo al colapsar categorías corresponde a las filas visibles, coherente con el rango y el número de páginas.

Se reutiliza el marco y los tokens de [Kivo](../../../../frontend/docs/design-system/kivo.md). La adaptación móvil prioriza nombres largos y acciones visibles; conserva el diseño tabular en escritorio. Stories actualizadas: [DataTable / StackedOnMobile](../../../../frontend/src/shared/components/data-table.stories.tsx) y [RemoteData / Narrow](../../../../frontend/src/shared/components/remote-data.stories.tsx).

## Evidencia reproducible

[third-parties-mobile.spec.ts](../../../../frontend/e2e/third-parties-mobile.spec.ts) cubre cierre desde las tres vistas en 1440 y 390 px, recarga posterior y salida en otra pestaña con editor modificado. La revisión de tablas usa 320, 390, 768 y 1440 px, en claro/oscuro, con nombres largos y más de 25 registros; comprueba filas, ausencia de overflow en documento/área principal/tabla, selección de tamaño, cambio de página con teclado y extremos deshabilitados.

| Vista              | Filas a 390 px                           | Pie a 390 px                               |
| ------------------ | ---------------------------------------- | ------------------------------------------ |
| Terceros, claro    | [Captura](390-light-Directorio-rows.png) | [Captura](390-light-Directorio-footer.png) |
| Categorías, claro  | [Captura](390-light-Categorías-rows.png) | [Captura](390-light-Categorías-footer.png) |
| Etiquetas, claro   | [Captura](390-light-Etiquetas-rows.png)  | [Captura](390-light-Etiquetas-footer.png)  |
| Terceros, oscuro   | [Captura](390-dark-Directorio-rows.png)  | [Captura](390-dark-Directorio-footer.png)  |
| Categorías, oscuro | [Captura](390-dark-Categorías-rows.png)  | [Captura](390-dark-Categorías-footer.png)  |
| Etiquetas, oscuro  | [Captura](390-dark-Etiquetas-rows.png)   | [Captura](390-dark-Etiquetas-footer.png)   |

Comparación anterior: [terceros](../ui-refinements/mobile-light-directory.png), [categorías](../ui-refinements/mobile-light-categorías.png) y [etiquetas](../ui-refinements/mobile-light-etiquetas.png). Son capturas históricas de una revisión anterior de la feature, no un snapshot inmediato del árbol de trabajo. Las capturas de `table-headers` se regeneran con los recorridos de regresión vigentes.

Los recorridos usan API simulado. No acreditan integración con servidor/base de datos real ni una auditoría completa de accesibilidad. La matriz existente también cubre carga, datos, contenido largo, vacío y error/reintento del componente compartido.

## Resultados

| Verificación                | Resultado                                                                                                                   |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `pnpm check`                | Aprobado: formato, ESLint sin advertencias, tipos, 54 unitarias y enlaces/stories. [Registro](check.log).                   |
| `pnpm build`                | Aprobado. [Registro](build.log).                                                                                            |
| `pnpm build-storybook`      | Aprobado; aviso de tamaño de chunks del catálogo, sin error de construcción. [Registro](storybook.log).                     |
| `pnpm test:e2e --workers=2` | 66 aprobadas, 6 omitidas. Incluye los 15 escenarios nuevos, navegación, temas y regresión de terceros. [Registro](e2e.log). |

Las seis omitidas necesitan servidor/base de datos reales o habilitación del zoom nativo. El reflujo a 320 px y el zoom CSS al 200 % sí están cubiertos. Se generaron 48 capturas de filas y pies para comparar los tres consumidores en los cuatro tamaños y ambos temas.

Durante la regresión se actualizaron dos escenarios anteriores que aún buscaban los filtros como selectores en lugar del menú vigente. El recorrido visual de seis pantallas utiliza el tiempo ampliado de Playwright por las capturas, recargas y comprobaciones de paginación que realiza. No se alteraron las expectativas funcionales.
