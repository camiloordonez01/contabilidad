# Convergencia · 001-gestionar-terceros

## Primera pasada

Resultado: `tasks_appended`. Se añadió exclusivamente `Phase 10: Convergence` a `tasks.md`, con T069–T071. No se modificaron spec, plan ni código durante el comando de convergencia. Las correcciones se implementaron después mediante `speckit-implement`.

| ID | Tipo | Severidad | Fuente | Evidencia de la brecha | Tarea |
|---|---|---|---|---|---|
| F1 | partial | CRITICAL | Constitución VI; FR-031, AC-01/03 | La página enviaba arrays vacíos a taxonomía mientras la primera consulta estaba pendiente. | T069 |
| F2 | partial | HIGH | FR-031, UX-08, AC-08 | El rechazo del servidor se mostraba en el panel, sin asociación al control Nombre/Padre. | T070 |
| F3 | partial | HIGH | FR-032, SC-009 | Faltaban estados alternativos de importación/exportación a 1440/390 px en ambos temas. | T071 |

Inventario: 32 FR, 7 SC implementables, 30 escenarios US1–US5, AC-01–AC-09, AX-01–AX-11, las 68 tareas existentes, 8 decisiones del plan y los 6 principios constitucionales. No se dedujo incumplimiento de un agregado aislado sin revisar su servicio, objetos de valor y persistencia; se evaluó el comportamiento resultante.

## Corrección y verificación

T069 añade skeleton contextual y evita confundir error con ausencia de registros. T070 asocia los rechazos de Nombre/Padre a sus controles y conserva el borrador; el foco espera a que termine el envío. T071 amplía la matriz renderizada con cero válidas, 5.001, hoja ausente, fallos de sondeo, permisos y exportación recuperable, además de teclado y tamaños táctiles.

La verificación también corrigió el foco tras 422, borradores marcados como sucios por campos opcionales inicialmente indefinidos, objetivos táctiles de opciones/enlaces, y recuperación 404. Una denegación 403 del transporte existente bloquea el módulo para la empresa y elimina su caché; no se conserva en pantalla información previamente autorizada tras la revocación.

No existe `.specify/extensions.yml`; no hay hooks de implementación, análisis o convergencia registrados.

## Segunda pasada

Resultado: **converged**, sin nuevos hallazgos accionables. Se verificaron nuevamente los tres hallazgos F1–F3 contra código, pruebas y evidencia; las 71 tareas están marcadas. Inventario final: 32 FR, 7 SC implementables, 30 escenarios, 9 AC, 11 AX, 8 decisiones del plan y 6 principios constitucionales. Hallazgos por tipo (missing/partial/contradicts/unrequested): **0/0/0/0**; por severidad: **0**.

`tasks.md` permaneció idéntico byte por byte durante la segunda convergencia. SHA-256 antes y después: `A72DD355AAD518937DB03E237EBF2A6E866FC91969F864BE771EFFFBC30B11EC`. No se añadió una cabecera vacía ni se reescribieron tareas. Las marcas de implementación se actualizaron antes de esa ejecución.

✅ Converged — the implementation satisfies the spec, plan, and tasks.

Siguiente paso: revisión del cambio. Los [resultados ejecutados y límites](results.md) distinguen la verificación UI de las suites backend y estudios de uso no ejecutados; la convergencia no se presenta como ejecución de esas pruebas.
