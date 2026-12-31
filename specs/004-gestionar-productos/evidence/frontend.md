# Verificación conjunta del frontend · T088, T089 y T092

## Condiciones reproducibles

Windows local, Node 24.18.1 y pnpm 11; Chromium instalado por Playwright. Backend
real y PostgreSQL/Garage aislados en la misma máquina. El runner antepone npm y
Node instalados al PATH para evitar el shim de nvm sin versión activa; solo
modifica variables del proceso. No edita `.env`. Mantener Storybook en el puerto
6006 para la suite sintética: `pnpm exec storybook dev --port 6006 --ci --no-open`.

La suite sintética usa dos workers; la real uno, con sus fixtures secuenciales.
No ejecutar la suite real a la vez que HTTP: ambas usan el puerto aislado 4176.
La base de desarrollo representativa se prepara como
`inventory_b11_development_test` en el contenedor desechable; las suites crean
bases `_test` independientes. El usuario no necesita cambiar su base local.

## Controles y descubrimiento

| Control | Resultado registrado |
| --- | --- |
| `pnpm check` | 29 suites / 166 pruebas; formato, lint, tipos y docs OK |
| `pnpm build` | OK |
| `pnpm build-storybook` | OK; advertencia de chunks grandes sin error |
| Descubrimiento sintético | 155 pruebas en 22 archivos |
| Descubrimiento real | 61 pruebas en 15 archivos |
| Suite sintética completa final | 155/155 aprobadas; zoom nativo incluido, cero omisiones |
| Suite real completa final | 61/61 aprobadas, cero omisiones |

Logs: [controles](bloque-11-frontend-final.log),
[descubrimiento](bloque-11-discovery-final.log),
[navegador sintético](bloque-11-playwright-final.log).
El entorno permite ejecutar también el caso de zoom nativo mediante
`RUN_NATIVE_ZOOM=1`; las omisiones deben constar en el cierre.

## Recorridos

| Recorrido | Evidencia y cobertura |
| --- | --- |
| V1 / H1 | `products-real.spec.ts`: artículo y servicio, edición, identidad inmutable, deshabilitación y reactivación. Pasó en integración dirigida 7/7 y en la suite final global 61/61. |
| V2 / H2 | Búsqueda real por característica, coincidencia visible y ficha; las suites HTTP/integración cubren identificadores, prioridades y ausencia de duplicados. |
| V3 / H2 | Galería real autenticada y miniaturas; carga y rechazo en la UI. La suite HTTP conjunta prueba JPEG y WebP previo, tamaños y aislamiento. |
| V4 / H3 | Resolución, base ausente/cero, extremos inclusivos, retiro y revisión de tarifa. Suites de dominio, integración, HTTP y navegador de precios. |
| V5 / H3 | Asignación, sustitución y retiro con permisos comerciales y versiones; respuestas tardías, 503 y conflictos conservan el contexto. |
| V6 / H4 | Categorías, etiquetas, vínculos, filtros, nombres repetidos y confirmación renovada ante cambio de impacto. |
| V7 | 8/8 casos dirigidos: permisos, enlace directo, revocación, caducidad, cambio de compañía y recuperación de página con filtros. Estados compartidos en 54 capturas, tres tamaños y dos temas. |

La prueba integrada adicional repite H1–H4 con teclado a 1440 y tacto a 768/390,
en claro y oscuro. Conserva errores de alta y nombres extensos, busca y abre
fotos reales, y contrasta Terceros antes y después. La revisión visual tiene su
propio cierre en `revision-visual.md`; los checks funcionales no la sustituyen.

## SC-002

`product-catalog.ts` define veinte consultas deterministas: cinco identificadores,
cinco nombres, cinco valores personalizados y cinco filtros. El fixture inserta
10 000 productos y comprueba `_test` antes de escribir. Se usan los mismos datos
y orden en 1440×900 y 390×844 táctil. CDP desactiva caché HTTP; cada consulta
parte de un directorio recién navegado sin resultados cliente precargados.
Se mantienen servidor, base y sus cachés internas en ejecución.

El reloj del navegador comienza en el `keydown` de Enter o el clic de Aplicar
filtros; termina en el primer frame con una única fila esperada, identificable
y enlace habilitado, sin filas anteriores. No espera fotos. Después se abre
la ficha para confirmar que es accesible. Errores, resultados incorrectos,
duplicados y tiempos superiores a 2000 ms quedan como fallos, sin descartarlos.

La serie final pasó 40/40, entre 86,7 y 139,9 ms: escritorio 20/20 (máximo 139,9 ms), móvil 20/20 (máximo 134 ms), ninguna fila duplicada y todas las fichas accesibles. Se repitió la serie completa tras los cambios de fotos. Los cuarenta registros y las condiciones de equipo/navegador están en
[sc002-results.json](sc002-results.json). Se conserva el primer intento inválido
del instrumento en `sc002-attempt-1.json`: esperaba 20 filas iniciales donde
el contrato del directorio tiene 25; no se usó para acreditar rendimiento.

## Incidencias encontradas y corregidas

El formulario incluía el error dentro del nombre accesible: ahora usa label
explícito y `aria-describedby`. Las imágenes directas no enviaban autorización:
ahora usan la API autenticada y URLs temporales ligadas al blob vigente. El
cambio de estado intentaba leer un recibo `{id,version}` como ficha: ahora
recarga el detalle tras confirmar, con prueba unitaria y ciclo V1 real.

La primera ejecución global carecía de Storybook. La siguiente tuvo un
desenganche transitorio del elemento al desplazar la prueba visual H3; el
check vuelve a localizar y verificar el control. Se conserva el resultado
anterior, y la suite completa se repite con los servicios preparados.
Las capturas integradas prematuras se regeneraron tras esperar contenido, fuentes y fotos cargadas. El capturador desplaza placeholders lazy mediante el DOM actual para evitar carreras cuando desaparecen durante la carga.

## Cierre definitivo

T092 completa: check (29/166), build y Storybook verdes, descubrimiento 155 sintéticas y 61 reales, sintética completa 155/155 con zoom nativo, regresión afectada 13/13 y real completa 61/61 sin omisiones. [Suite real](bloque-11-real-final.log), [suite sintética](bloque-11-playwright-final.log), [regresión tras ajustes](bloque-11-affected-final.log). No se ocultaron fallos con reintentos: se conservaron los intentos y se repitieron las suites tras las correcciones.

V1–V7 y SC-002/SC-004/SC-005 tienen evidencia automática; SC-006 tiene además revisión renderizada. Los diez participantes de SC-001/SC-003 siguen pendientes en T093.
