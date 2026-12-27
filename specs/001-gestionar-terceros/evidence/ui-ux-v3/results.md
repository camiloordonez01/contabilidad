# Resultados de la segunda revisión visual · 2026-12-23

T078–T084 completadas. 309 capturas indexadas, incluidas 60 específicas de esta revisión; evidencia histórica preservada.

[Cambios y trazabilidad](README.md) · [Galería](gallery.html) · [Comparación visual](review-board.jpg) · [Manifiesto](captures.json)

## Verificaciones

| Ejecución | Resultado | Evidencia |
|---|---|---|
| `pnpm check` | Aprobado: Prettier, ESLint sin advertencias, TypeScript, 47 pruebas en 10 archivos y enlaces documentales | [Log](logs/terceros-v3-front-check.log) |
| `pnpm build` | Aprobado | [Log](logs/terceros-v3-build.log) |
| `pnpm build-storybook` | Aprobado; advertencia de chunks mayores de 500 kB, sin error de build | [Log](logs/terceros-v3-storybook.log) |
| `E2E_PORT=5192 pnpm test:e2e --workers=2` | 47 aprobadas, 5 omitidas; 52 casos en servidor independiente | [Log](logs/terceros-v3-browser.log) |
| `RUN_NATIVE_ZOOM=1 E2E_PORT=5192 pnpm test:e2e e2e/third-parties-native-zoom.spec.ts --workers=1` | 1 aprobada; perfil temporal aislado eliminado al terminar | [Log](logs/terceros-v3-native-zoom.log) |

Las ejecuciones dirigidas iniciales detectaron un retorno de foco mientras Nuevo seguía deshabilitado durante el refetch. Tras guardar, la acción vuelve a estar disponible cuando se cierra la mutación; el formulario conserva su bloqueo mientras hay una operación pendiente. La matriz dirigida de seis pares verificó la corrección.

La revisión visual detectó que el error de nombre permanecía tras cambiarlo y una captura móvil incluía la transición de cierre del menú. Se corrigió el borrado del error de campo al editar y se añadió una espera por el cierre real de la barra lateral antes de capturar. La suite final incluye ambas correcciones. Los logs dirigidos previos se conservan como evidencia intermedia, no como sustituto de la ejecución final.

Una primera ejecución concurrente de unitarias agotó el límite de 15 segundos del caso de conflicto de edición. La ejecución final de `pnpm check`, sin suite de navegador concurrente, aprobó las 47 pruebas sin ampliar el tiempo ni retirar aserciones.

## Comparación e interacción

Se inspeccionó el detalle con nombre, documentos, dirección, observaciones y ruta largos, y la comparación de seis pares de directorio, filtros, ficha, categorías, etiquetas y modales. Se contrastaron superficie, jerarquía, acciones, densidad y reflujo con el contrato Kivo local y consumidores compartidos.

El recorrido nuevo comprueba Ver/Editar por fila, badges y organización visibles; en móvil, acciones dentro del viewport y tabla ajustada a su contenedor. En escritorio/tablet verifica Nuevo a la derecha del título. Más filtros conserva criterios en URL. Los modales verifican foco inicial, Tab/Shift+Tab dentro del diálogo, Escape con descarte, conservar borrador, nombre duplicado, limpiar error al corregir y retorno a Nuevo tras guardar.

La suite de regresión cubre los estados definidos del directorio, alta guiada, ficha, historial, estado, taxonomías y Excel, con teclado, foco, contenido largo, errores, conflictos y permisos. Las tablas amplias conservan desplazamiento horizontal localizado en tablet; en móvil el directorio resume atributos junto al nombre y mantiene Ver/Editar visibles.

## Límites reales

La demo remota de Kivo y el host del navegador conectado no estaban accesibles. No se declara una comparación nueva con la demo en vivo; la referencia aplicada es el contrato visual vigente del proyecto y las composiciones locales renderizadas, con la instrucción explícita del usuario de restaurar el marco gris.

Los escenarios de navegador usan datos sintéticos y respuestas controladas. No acreditan ejecución contra API/base de datos reales. Esta revisión no modifica backend, contratos HTTP ni migraciones; las pruebas Nest/PostgreSQL anteriores siguen siendo evidencia histórica y no se presentan como ejecutadas de nuevo. Tampoco se repitió el worker real de 5.000 filas. Excel conserva su formato existente.

Cuatro omisiones corresponden al harness de identidad real por no proporcionar `TEST_DATABASE_URL` a esta ejecución; no se declaran aprobadas. La quinta es el zoom nativo, aprobado por separado. Por tanto, son 48 escenarios distintos de navegador aprobados, sin sumar otra vez las seis pruebas dirigidas. No quedan correcciones abiertas de las nueve peticiones. [Convergencia](convergence.md).
