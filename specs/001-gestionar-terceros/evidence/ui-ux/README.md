# Evidencia de recuperación UI/UX · 001-gestionar-terceros

Fecha: 2026-12-22. Alcance: fase 9 y correcciones de convergencia T069–T071. Consultar [resultados](results.md), [galería](gallery.html), [panel comparativo revisado](review-board.jpg) e [inventario de componentes](shared-inventory.md).

## Entorno y límites de la evidencia

- Windows, Node 24.18.1, Chromium de Playwright; aplicación Vite local y fixtures HTTP del contrato vigente. Rol `admin`, empresa sintética aislada. No se usaron datos personales reales.
- Tamaños: escritorio 1440×900, tablet 768×1024 y móvil 390×844; tema claro y oscuro. Además, reflujo a 320 px, zoom CSS 200% y zoom **nativo** 200% de Chromium en un perfil aislado de QA (DPR 2 e `innerWidth` 720 partiendo de 1440).
- Los recorridos prueban la interfaz y las solicitudes/respuestas del contrato. Los estados 5.000/3.000/2.000 son respuestas sintéticas persistidas por la fixture, no una ejecución del worker ni una prueba de rendimiento de PostgreSQL.
- Plantilla, rechazos y exportación se descargaron como archivos `.xlsx`, guardados en `downloads/`. Sus encabezados proceden del contrato existente. La suite no acredita la generación de archivos por el backend real.
- Las cuatro pruebas `identity-real.spec.ts` requieren `TEST_DATABASE_URL` aislada y se omiten cuando falta. No se ejecutaron aquí las suites backend ni los estudios con diez participantes de SC-001/SC-002.
- No se certifica accesibilidad WCAG ni igualdad de píxeles con Kivo. Se revisan composición, estados, interacción y reflujo del alcance acordado.

## Cómo reproducir

Desde `frontend/`, con Node 24 y dependencias instaladas:

```powershell
pnpm check
pnpm build
pnpm build-storybook
pnpm test:e2e --workers=2
```

En este equipo el primer `pnpm.exe` del PATH pertenece a un gestor de Node que informa una instalación ausente. Se utilizó la instalación funcional de `%APPDATA%/npm/pnpm.cmd`, anteponiendo esa carpeta al PATH del proceso. No se modificó la instalación del usuario.

La suite inicia/reutiliza Vite en `127.0.0.1:5173`. Las APIs se interceptan en `e2e/fixtures/third-parties-api.ts`. Los libros están en `e2e/fixtures/workbooks/`. La prueba de zoom nativo usa una ventana Chromium identificada por un título único, aplica el acelerador de Windows y cierra su contexto aislado; no cambia el zoom de las ventanas del usuario.

## Matriz de recorridos

Cada prefijo `desktop-light`, `desktop-dark`, `tablet-light`, `tablet-dark`, `mobile-light`, `mobile-dark` corresponde a una ejecución completa independiente. La [galería](gallery.html) contiene las capturas individuales, incluidas las de estados alternativos. Los archivos `*-results.json` guardan la cobertura y los contadores de confirmación/reanudación/exportación.

| Recorrido | Tareas | Capturas con cada prefijo | Interacción y resultado comprobados |
|---|---|---|---|
| AX-01 Directorio | T053–054, T063, T065 | `AX01-directory` | Activos, búsqueda explícita, filtro en URL, recarga, ficha y retorno conservando consulta; página siguiente/Atrás, fuera de rango y limpiar en prueba adicional. |
| AX-02 Alta | T055, T063, T065 | `AX02-create-validation` | Panel lateral, foco en primer error, natural sin apellidos, número textual, creación confirmada. Prueba adicional jurídica/NIT/DV, cambio de tipo reversible, dos documentos y exactamente un principal. |
| AX-03 Detalle/edición | T055–056, T063, T065 | `AX03-detail`, `AX03-edit-conflict` | Ficha por bloques, texto largo, valores ausentes, asociaciones deshabilitadas; borrador tras 409 y consulta vigente; cancelar pide decisión; guardar no repite automáticamente. |
| AX-04 Historial | T057, T063, T065 | `AX04-history` | Subvista por URL; antes/después, principal/adicional, responsable y zona de hora local; listado remoto con contenedor propio. |
| AX-05 Estado | T058, T063, T065–066 | `AX05-status` | Nombre/consecuencias, cancelar con foco inicial, Escape sin mutación y foco restaurado. La prueba histórica confirma una mutación de estado. |
| AX-06 Categorías | T059, T063, T066, T069–070 | `AX06-categories`, `AX06-category-editor`, `AX06-deep-tree`, `AX06-disabled-branch`, `AX06-reactivated-leaf` | Árbol de diez niveles en los seis pares, expandir/contraer, mover/renombrar rama y sus rutas, deshabilitar en cascada, bloqueo por antecesor, reactivar solo nodo elegido y uso histórico. Reflujo de la jerarquía también a 320 px en ambos temas. |
| AX-07 Etiquetas | T059, T063, T066, T070 | `AX07-labels`, `AX07-label-conflict` | Deshabilitada/uso histórico visibles, nombre duplicado rechazado, borrador conservado, corregir y guardar. Los estados adicionales comprueban `aria-invalid`, descripción y foco del error del servidor. |
| AX-08 Importación/revisión | T060, T064, T067, T071 | `AX08-prepare`, `AX08-review`, `AX08-confirm` | Pasos, archivo `.xlsx`, validación sin altas, revisión por hoja/fila/campo/motivo, descarga de errores, confirmación explícita y cantidad. Cero válidas, 5.001, hoja ausente y cancelación se verifican aparte. |
| AX-09 Seguimiento/reanudación | T061, T064, T067, T071 | `AX09-resume`, `AX09-result` | 3.000 creados/2.000 pendientes, recarga desde URL, reanudar una vez, resultado final; pérdida de respuesta y fallo de sondeo sin borrar progreso; almacenamiento bloqueado. |
| AX-10 Exportación | T062, T064, T067, T071 | `AX10-export` | Descarga real de la fixture, filtros capturados sin página/tamaño, consulta completa y aviso de preparación; error/reintento conserva exactamente la consulta. |
| AX-11 Sistema visual | T052, T065–068 | Todas; `zoom-*`, `reflow-320-*` | Tokens/shell existentes, comparación Kivo y tres consumidores de `ListResults`, ambos temas; sin overflow global; paneles, teclados y foco. |

## Estados transversales AC-01–AC-09

| Estado | Evidencia y comprobaciones |
|---|---|
| AC-01 Carga | `states-{1440,390}-{light,dark}-loading`; estructura estable y sin vacío prematuro. `taxonomy-loading` añade la corrección T069. |
| AC-02 Actualización | Prueba compartida `remote-data.test.tsx`: fallo transitorio conserva filas; permiso revocado oculta caché. Importación `import-poll-error` conserva el último progreso, con reintento. Story `FailedRefreshKeepsResults`. |
| AC-03 Vacío | `filtered-empty`; limpiar restaura activos. Historial/revisión y catálogos tienen mensajes propios. Cero válidas es revisión sin altas posibles, no un error de consulta. |
| AC-04 Error/recuperación | `taxonomy-error`, `import-poll-error`, `export-error`, `states-directory-error`; reintentos de consulta y descarga explícitos. `import-5001`, `import-missing-sheet` identifican causa y salida. |
| AC-05 Éxito | Mensajes de guardado, listas actualizadas, archivo preparado; importación distingue aceptación, creación y finalización. Descargas verificadas por evento `download`, sin afirmar guardado por el sistema operativo. |
| AC-06 Permisos | `permission-revoked`, `import-permission-revoked`, `states-access-revoked`; ocultan datos/acciones previos. El servidor conserva autoridad. Autorización multiempresa/backend no se sustituye por estas fixtures. |
| AC-07 Conflictos | Versión e identidad separados; error de documento identifica la ficha y su estado con enlace protegido por advertencia de borrador; nombre/destino de taxonomía asociado a su control. No hay reintentos automáticos de mutaciones. |
| AC-08 Validación | Primer error en alta; `server-validation` confirma foco/atributos del 422; `taxonomy-field-conflict` verifica error por campo. Revisión señala hoja y fila original, incluidos errores adicionales fuera del conteo Contactos. |
| AC-09 Continuidad | URL tipada, retorno, recarga/Atrás; advertencia de borrador; importación por ID aun sin `localStorage`; una confirmación y una reanudación por recorrido principal. |

Los estados alternativos se capturan a 1440 y 390 px en claro/oscuro en `third-parties-recovery.spec.ts`. Los escenarios particulares de concurrencia, rollback y procesamiento por lotes siguen perteneciendo a las pruebas backend existentes.

## Comparación visual

Referencia consultada: [Kivo Project Management Dashboard](https://nextjs-project-management-dashboard-kivo.shadcnadmin.com/), 2026-12-22. Capturas `reference/kivo-{desktop,tablet,mobile}-{light,dark}.png`. Procedencia técnica local: [contrato Kivo](../../../../frontend/docs/design-system/kivo.md), [catálogo](../../../../frontend/docs/design-system/catalog.md) y [política visual](../../../../frontend/docs/design-system/shadcnuikit.md). No se copió código privado ni se modificaron primitivas del proveedor.

La revisión compara marco inset/sidebar, tipografía Instrument Sans, jerarquía, radios, superficies, densidad, contraste de estados y reflujo. `comparison-initial.jpg` conserva la primera iteración revisada, previa a dividir la ficha en bloques y separar el historial. No es una captura del código original sin corregir. La comparación final y sus resultados quedan en [resultados](results.md).

El panel comparativo fue inspeccionado visualmente además de ejecutar las aserciones del navegador. El árbol limita la sangría visual acumulada, sin limitar niveles funcionales: en móvil las rutas completas y las listas anidadas conservan el contexto sin reducir indefinidamente el ancho disponible. Las pruebas de 320 px y diez niveles comprueban esa diferencia con el anidamiento de la primera iteración.

Diferencias deliberadas: directorio de negocio en lugar de indicadores/gráficos de demostración; navegación y textos en español; permisos y paginación remota existentes; categorías jerárquicas; formularios extensos en panel lateral. Los datos de Kivo no se trasladan al producto. La ficha mantiene paneles por grupo y el historial aparece como subvista propia. El detalle, la revisión y las tablas largas pueden desplazarse dentro de sus contenedores; el documento no debe desbordarse horizontalmente.

## Convergencia y trazabilidad

La primera convergencia añadió T069 (carga/vacío), T070 (errores de taxonomía por campo) y T071 (evidencia alternativa). El resultado final de la segunda convergencia y del análisis de artefactos se registra en [convergence.md](convergence.md). Las tareas solo se marcan al disponer de su ejecución y evidencia; las cuatro pruebas reales omitidas no se cuentan como aprobadas.
