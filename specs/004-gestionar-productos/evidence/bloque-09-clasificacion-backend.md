# Bloque 09 · Clasificación: backend y preparación de V6

Fecha: 2026-12-30. Alcance: T073–T081 y corrección de prerrequisito T075a. La implementación de la interfaz de clasificación y su aceptación visual siguen en T082–T085, bloque 10.

## Resultado implementado

- Categorías y etiquetas independientes por empresa: directorios paginados, búsqueda literal por nombre, estado, detalle, alta, renombrado, deshabilitación y reactivación. Nombres únicos por empresa y clase, también estando deshabilitados; normalización NFC, bordes y mayúsculas, límite de 120 puntos de código.
- Entidades puras, modelos decorados y mappers estáticos separados. Migración `1810100006000` registrada, con unicidad, índices y FK compuestas dentro de la empresa. Se conserva la columna `category_id` reservada por la migración previa, sin modificar migraciones publicadas.
- Una categoría opcional y hasta 50 etiquetas distintas. Validación y bloqueo de las clasificaciones anteriores y propuestas antes del producto, con orden común por UUID. Una relación que cambió mientras se adquirían bloqueos causa conflicto y rollback. Las relaciones inactivas existentes se conservan o retiran; se rechazan nuevas asignaciones inactivas.
- Omitir conjuntamente `categoryId` y `labelIds` conserva los vínculos al editar, incluso sin permiso para leer clasificación. Enviarlos exige lectura de clasificación; enviar solo una sección al editar es inválido. Filtros por categoría y etiqueta se intersectan con los demás criterios sin multiplicar filas: `EXISTS` en `ProductsAdapter.list`, al que delega el directorio existente.
- El detalle de clasificación lee versión y conjunto de productos en una instantánea consistente. Su token opaco incluye identidades, no solo el total. Deshabilitar verifica versión e impacto bajo bloqueo y no escribe recibo ante conflicto. El impacto de producto incluye categoría, etiquetas y listas. Se comprueban permisos efectivos y empresa en servidor; el detalle omite token o totales no autorizados.
- T075a corrige una incompatibilidad previa detectada por V6: `save` del cliente valida `{id,version}` y obtiene la ficha mediante GET antes de actualizar la caché. Conserva el contrato y el UUID de intención; no agrega controles ni directorios de clasificación.

## Pruebas y evidencia

| Control | Resultado al cierre |
| --- | --- |
| Checklist de requisitos, solo lectura | 16/16; sin modificar marcadores |
| HTTP inicial T073 | 8 fallos esperados por rutas 404 ausentes, [log rojo](bloque-09-http-red.log) |
| Integración inicial T074 | Casos descubiertos; rutas/tablas ausentes, [log rojo](bloque-09-integration-red.log) |
| Backend `npm run verify` | OK: tipos, lint, formato, 62 suites / 545 pruebas unitarias, 8 suites / 68 pruebas de arquitectura, build y herramientas compiladas; [log](bloque-09-verify.log) |
| Regresión Inventario: integración y HTTP, en serie | OK: 9 suites / 58 pruebas de integración, 4 suites / 41 HTTP; incluye 11 PostgreSQL y 11 HTTP de clasificación; [log](bloque-09-regression.log) |
| Frontend `pnpm check` | 27 suites / 153 pruebas, formato, lint, tipos y documentación OK, [log](bloque-09-frontend-check.log) |
| Frontend `pnpm build` | OK, [log](bloque-09-frontend-build.log) |
| V6 contra backend real | 4 descubiertos: 1 pasa (campos); 3 rojos esperados por interfaz de clasificación ausente; [ejecución final](bloque-09-v6.log), [primera ejecución](bloque-09-v6-red.log), [tres capturas](bloque-09-v6-capturas.json) |

T074 prueba FK de empresa, unicidad de vínculos, reconstrucción, ausencia de deriva ORM, actualización con productos existentes y reversión/reinstalación en PostgreSQL desechable. Las carreras esperan un bloqueo observado en `pg_stat_activity`, sin asumir que una pausa acredita concurrencia. Incluye asociación posterior a deshabilitación, bloqueo del vínculo anterior al retirarlo y confirmación que espera mientras cambia una asociación. Para categoría y etiqueta se intercambian productos manteniendo el total; el token previo debe devolver `IMPACT_CHANGED`, sin cambio de estado/versión ni recibo, y una confirmación recargada debe funcionar. La reactivación conserva los vínculos.

La regresión inicial encontró una prueba de precios que revertía una migración anterior con clasificación aún instalada ([log conservado](bloque-09-regression-initial.log)). Se actualizó esa prueba para revertir primero la dependiente y reinstalar ambas en orden, manteniendo los productos y la aserción de cero deriva. No se modificó la migración anterior ni se eliminaron constraints para superar el control.

## Preparación y límites de V6

`frontend/e2e/product-taxonomy-real.spec.ts` define cuatro recorridos reales: alta de Telas/Lavable/Exterior; filtros combinados con contador, URL, primera página y limpieza; nombre de campo repetido, conservación de valores y retirada del último campo del servicio; aviso/cancelación y nueva confirmación tras sustituir vínculos manteniendo el total. El fixture crea recursos mediante HTTP real y comprueba sus respuestas.

Una prueba que se detiene en un control de clasificación ausente no verifica las interacciones posteriores a ese punto. Los filtros, directorios y diálogos pendientes deben quedar verdes en T085. Las capturas de fallos documentan el estado actual; no acreditan conformidad visual. Siguen pendientes la comparación con las referencias, claro/oscuro, escritorio/tablet/móvil, teclado, foco, recuperación y contenido largo de H4 según `ui-ux.md` y la constitución.

Fallos finales precisos: `vista=categorias` aún muestra Productos en lugar del directorio de Categorías; falta el selector Categoría tras abrir Más filtros; `vista=etiquetas&id=...` aún no abre el detalle de etiqueta. Se inspeccionó la primera captura, escritorio 1280 × 720 en claro, y se confirmó la ausencia del directorio y sus acciones. El recorrido que pasa rechaza « ancho » repetido, conserva Ancho/Composición/Peso con sus valores y agrega y retira Duración como último campo de un servicio mediante la UI real. Los pasos de aviso, cancelación y segunda confirmación de clasificación están definidos, pero no se alcanzan hasta T082–T085. El control de concurrencia equivalente sí pasa en PostgreSQL/HTTP.

## Reproducción y repositorios

Desde la raíz: `./specs/004-gestionar-productos/evidence/run-bloque-09.ps1 -Area Regression`, `-Area Verify` o `-Area UI`. Las suites que usan base de datos se ejecutan en serie. PostgreSQL aislado: contenedor `contabilidad-pricing-b08-test`, puerto 5544, base `contabilidad_test`; Garage: `contabilidad-garage-test-1`. El script obtiene la credencial efímera del contenedor sin imprimirla y configura solo variables de proceso. Los fixtures usan bases propias con sufijo `_test` y las eliminan al terminar. No se editó `.env`.

Había cambios heredados en backend, frontend e infraestructura y punteros de submódulos distintos de la raíz. Se conservaron; no se hicieron commits, cambios de rama ni trabajo de infraestructura. Los cambios propios de este bloque están descritos arriba. La consulta inicial de Git quedó truncada; el diagnóstico se corrigió antes del cierre con consultas dedicadas.

El [estado de repositorios](bloque-09-repos.json) registra HEAD, rama y archivos modificados. Al cierre se detuvieron los dos contenedores de prueba; `run-bloque-09.ps1` vuelve a iniciarlos. El comando `-Area UI` devuelve código 1 mientras permanezcan los tres rojos previstos: no se transforma ese resultado en éxito ni se omiten los casos.

## Continuación

Bloque 10: T082–T085. Implementar clasificación en el cliente, sus directorios e integración con la ficha y filtros; ejecutar V6 completo y guardar su evidencia visual en `us4-clasificacion.md`. No se implementa ese bloque en este chat.
