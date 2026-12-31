# H3 · Listas y consulta comercial · bloque 08

Fecha: 2026-12-30. Alcance: **T066–T072**. FR-014 a FR-019 y FR-020 a FR-027 en el recorrido de precios. SC-004, SC-005 y SC-006 se acreditan aquí para H3; la comprobación integrada de los cuatro recorridos sigue perteneciendo al bloque 11.

## Entrega

Se implementaron cliente HTTP y esquemas Zod, consultas por compañía y acceso, directorio, panel de listas, editor de tarifas por lote, clientes paginados, confirmaciones y consulta comercial desde la ficha. Se reutilizan `PageHeader`, `CollectionPanel`, `ListResults`/`DataTable`, `FormSheetContent`, `Dialog`, `StatusBadge`, `MoneyDisplay`, `Input` y `Button` existentes, conforme a la constitución y los patrones de listados/formularios.

Los tres guardados son independientes. Las propuestas conservan las versiones observadas, el token de impacto y su `operationId`. Un conflicto de versión/impacto exige revisar y confirmar con otro identificador. Un nombre duplicado permite corregir el formulario. Un resultado desconocido conserva propuesta e identificador para el reintento. El editor conserva el foco al escribir cada carácter. Al retirar, muestra la base exacta o su ausencia; al desvincular, explica la consecuencia general sin enumerar importes.

La consulta comercial usa fecha inicial de Bogotá, admite cliente opcional y muestra moneda, unidad, fecha, origen y explicación. La base se presenta aparte con centavos exactos. Cambiar entrada o invalidar precios retira el resultado; una respuesta tardía o un fallo no publican importes anteriores. Búsqueda de clientes/documentos y fecha viajan en cuerpos POST y no en la URL de navegación. Los endpoints de vínculos conservan el identificador en el path previsto por el contrato HTTP.

## Verificación ejecutada

| Control | Resultado | Evidencia |
| --- | --- | --- |
| Checklist de requisitos, solo lectura | 16/16 | `../checklists/requirements.md`, sin modificaciones |
| `pnpm check` | Formato, lint sin advertencias, tipos, 26 suites/150 pruebas y documentación correctos | [Log](bloque-08-check.log) |
| `pnpm build` | Correcto | [Log](bloque-08-build.log), [check/build final](bloque-08-cierre-check-build.log) |
| T052: decisión comercial | 34/34 | [Log](bloque-08-domain.log) |
| T054: concurrencia y atomicidad PostgreSQL | 10/10 | [Log](bloque-08-integration.log) |
| T053: HTTP y acceso comercial mínimo | 26/26 | [Log](bloque-08-http.log) |
| T055 y T072: H3 y estados de interfaz | 28/28 | [Log](bloque-08-h3-ui.log) |
| H3 con backend real y regresión de galería | 2/2 ejecutadas; un V1 heredado omitido | [Log](bloque-08-real.log) |
| Evidencia visual y metadatos | 48 capturas nuevas, seis combinaciones de tamaño/tema | [Visor](us3-precios-visual.html), [manifest](us3-precios-manifest.json) |

El V1 omitido es `products-real.spec.ts`, condicionado a `PRODUCTS_E2E_BASE_URL`. No inicia sesión ni abre el panel en su implementación heredada; no se cambió ese recorrido ajeno al bloque. No se presenta como prueba aprobada. H3 real sí utiliza el fixture autenticado y ejecuta alta/edición de cabecera, tarifa, asignación, cancelación de sustitución, desvinculación, deshabilitación/reactivación y retiro de tarifa. Se corrigieron en T055 las rutas de lectura de las respuestas: cliente en `data.thirdParty` y nombre de producto conservado desde la entrada, pues el alta devuelve id/versión.

No se modificó código del backend. Se ejecutaron de nuevo sus suites pertinentes; `npm run verify` completo conserva su evidencia del bloque 07. No cambió UI compartida, tokens ni stories, por lo que no corresponde reconstruir Storybook en este bloque. Se contrastan sus capturas previas de T003 en el visor. Siete archivos anteriores del frontend necesitaron exclusivamente normalización de Prettier para que el check completo pasara; sus cambios funcionales se preservaron.

## Matriz de importes, conflictos y acceso

| Caso | Comportamiento comprobado | Prueba |
| --- | --- | --- |
| Sin cliente, sin vínculo, lista inexistente/deshabilitada/futura/vencida o sin tarifa | Base exacta, cero o ausencia según la primera regla aplicable; motivo y origen correctos | T052, T053 |
| Tarifa vigente con base positiva, cero o ausente; tarifa superior a la base | Gana el importe manual, incluido cero | T052; T055 para lista/base/ninguno |
| V4: 31 mayo, 1 y 30 junio, 1 julio de 2027 | Con base 45,67 y tarifa 105 000: base / lista / lista / base, respectivamente | H3 real; T052 también cubre extremos abiertos y valores actuales al consultar el pasado |
| V4: cambios de base y tarifa, 0,01 y máximo | Sin recalcular tarifas; nunca convertir vacío en cero ni aceptar redondeo, porcentaje, negativo o exceso | T052; 21 pruebas nuevas de esquema; validación de tarifa en navegador |
| Retirar tarifa | Identifica producto y lista; base exacta positiva/cero o «Sin precio definido»; cancelar excluye la retirada | T055, H3 real y capturas `withdraw` |
| Base cambia tras previsualizar retiro | 409, lote completo rechazado, revisión y nueva confirmación con versión de producto actual y otro identificador | T054 y T055 |
| Sustituir asignación | Muestra ambas listas y cliente; conserva versiones del vínculo y de origen/destino | T053, T054, T055 y teclado H3 |
| Desvincular cliente | Mensaje general por producto, sin importes; admite cancelación y retiro de vínculos suspendidos | T053/T055; H3 real; capturas `unlink` |
| Lista futura | Puede asignarse; advertencia visible de que no aplica fuera de su vigencia | H3 real |
| Cambio de vínculo/origen/destino | Rechazo sin efectos parciales; no hay reintento automático; nueva revisión y operación | T053, T054 y T055 |
| Estado: impacto obsoleto | Primer token/version enviados intactos; tras 409, otra confirmación usa el impacto actualizado | Navegador T072; T054 para vínculos cambiados |
| Cabecera: versión obsoleta / nombre repetido / resultado desconocido | Revisión explícita / corregir sin perder entradas / reintentar propuesta idéntica | Navegador T072 |
| Respuesta tardía y 503 de Terceros | Se retira el importe anterior, se ignora la respuesta obsoleta y se ofrece reintento sin respaldo | T055 y T053 |
| Perfil comercial sin administración | Consulta permitida sin mostrar directorio ni operaciones de listas | T053 y navegador T072 |
| Administrador solo de listas | Destino de navegación válido; no consulta catálogo/unidades ni muestra sus pestañas | Navegador T072 |
| Permiso retirado, compañía ajena o petición inválida | 401/403/404/422 sin resultado comercial ni proyecciones no autorizadas | T053; aislamiento y sede conservan las pruebas/evidencia del bloque 01 |
| Directorio en error, vacío y búsqueda sin coincidencias | Reintento recuperable, mensajes distintos y salida para limpiar filtros | Navegador T072 |

## Evidencia visual e interacción

La referencia es Kivo, mediante las seis capturas ya registradas en T003, al mismo tamaño y tema. Se consultó también el [catálogo oficial de Dashboard UI](https://shadcnuikit.com/blocks/dashboard-ui); se reutilizó la composición local compatible, sin incorporar código privado de Kivo. El acceso web a la demo Kivo falló; no se atribuye una nueva visita a esa demo. Las imágenes de referencia locales están disponibles y sí se compararon.

El [visor de comparación](us3-precios-visual.html) reúne referencia y pantallas renderizadas; permite ampliar cada columna y abrir originales. La [captura de la comparación](us3-precios-comparacion.png) registra la revisión. Cada captura tiene JSON adyacente con viewport, tema, URL sin datos personales, fuente, foco y desbordamiento; el generador verifica automáticamente esos metadatos. El manifest reúne **48** pares PNG/JSON: ocho estados por cada combinación.

| Viewport | Claro | Oscuro | Estados y uso |
| --- | --- | --- | --- |
| 1440 × 900 | Aprobado H3 | Aprobado H3 | Directorio, formulario, asignación, retiro, desvinculación, base, resultado y consumidor Terceros |
| 768 × 1024 | Aprobado H3 | Aprobado H3 | Mismos estados; nombres extensos, panel y tablas sin desbordamiento de documento |
| 390 × 844 | Aprobado H3 | Aprobado H3 | Listado apilado, formulario y confirmaciones utilizables; consulta y acciones por tacto CDP |

Los nombres de archivo siguen `ui/precios/h3-{desktop|tablet|mobile}-{light|dark}-{directory|form|assignment|withdraw|unlink|product-base|quote|terceros-after}.{png|json}`. Las capturas de base y resultado registran posiciones distintas del desplazamiento interior para que ambos importes sean visibles. La URL de producto solo incluye su identificador; no conserva cliente, documento ni fecha.

Se verificaron activaciones con Enter, selección de cliente por teclado, flechas de pestañas, Escape, foco inicial en el primer campo o en Cancelar, retorno a disparadores y al enlace de la lista, escritura continua de tarifas y recarga del enlace de producto. En móvil se enviaron eventos táctiles reales por CDP para consulta, navegación, retiro cancelado, edición/guardado de tarifa y desvinculación cancelada. La asignación se completó con teclado en los tres tamaños y ambos temas. Las pruebas de escritorio/móvil cubren nombres largos y no observan desbordamiento horizontal del documento.

La revisión compara superficies, tipografía Instrument Sans, carcasa, separación, densidad, tablas, formularios y foco con Kivo y las stories previas de tabla/resultados/dinero. Las diferencias justificadas son el contenido del directorio comercial, sus avisos específicos y los tres guardados independientes; no se trasladan widgets de gestión de proyectos. A 768 px se conserva el sidebar del shell local aprobado; la captura de la demo Kivo lo presenta contraído. Terceros tiene capturas antes/después; su cambio visible se limita al destino adicional de inventario por permisos. El visor enlaza además la ficha previa de T034 y la galería móvil en ambos temas de T051, para contrastarlas con la base exacta y la consulta comercial añadidas.

Se corrigieron durante la revisión el corte de nombres largos, la selección lateral de la vista de listas, la moneda explícita y la pérdida de foco al escribir. El caso de escritura se conserva [rojo](bloque-08-typing-red.log) y [verde](bloque-08-typing-green.log); la ejecución completa final vuelve a cubrirlo. El nombre duplicado también tiene su [regresión inicial](bloque-08-name-red.log), cerrada en la suite final.

## Entorno, reproducción y límites

Git: raíz en `feature/branches`; frontend, backend e infraestructura en `staging`. Se conservaron cambios anteriores; no hubo commits, cambios de rama ni publicación. No se editó `.env` ni se usó la base normal.

Docker Desktop estaba detenido. Tras iniciarlo, Windows reservaba 55363–55562, incluido el puerto 55433 del contenedor habitual de pruebas. Se creó **solo para pruebas** `contabilidad-pricing-b08-test`, PostgreSQL `contabilidad_test` en `127.0.0.1:5544`, con clave efímera. `TEST_DATABASE_URL` existió únicamente en los procesos. Garage aislado funcionó en 53900 y se reinicializó con el bootstrap del proyecto. El ejecutable de pnpm de NVM fallaba; se utilizó el de `%APPDATA%/npm`, anteponiendo esa ruta al PATH del proceso. Node 24.18.1, pnpm 11.20.0.

Reproducir desde la raíz con `./specs/004-gestionar-productos/evidence/run-bloque-08.ps1 -Area Check`, `Backend`, `UI`, `Real` o `Visual`. `Backend`/`Real` requieren el contenedor aislado anterior y Garage; extraen la credencial del contenedor sin imprimirla. `Visual` necesita las capturas producidas por `UI`. Los contenedores de pruebas se dejan detenidos al cerrar este bloque.

Pendientes ajenos a este bloque: V1 heredado omitido; verificación conjunta de SC-005/SC-006, rendimiento y todos los recorridos en el bloque 11. La implementación de clasificación empieza en el **bloque 09, T073–T081**. No se avanzó en él.
