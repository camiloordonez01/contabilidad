# Continuidad · Inventario > Productos

[Plan de ejecución por chats](ejecucion-por-chats.md) · [Tareas oficiales](tasks.md) · [Guía de validación](quickstart.md)

## Estado de la evolución

Los bloques 12 a 18 están completos. T093 continúa pendiente de participantes. La evolución de la 004 incorpora el código automático, los nombres y referencias repetidos, el árbol y la normalización por índices de expresión. La migración se verificó sobre bases aisladas. El historial de la entrega inicial se conserva a continuación. [Evidencia](evidence/evolucion-004.md) · [Tareas](tasks.md).

## Punto de reanudación

- **Estado** · Cierre técnico del bloque 11: T086–T092 y T094 [X] (8/9). T093 [ ] únicamente por SC-001/SC-003 con diez participantes reales, diferidos explícitamente por el usuario. No declarar la entrega total aceptada.
- **Siguiente bloque** · No existe bloque 12. Solo queda completar T093 del bloque 11 cuando se disponga de las mediciones reales; este chat se detiene aquí.
- **Evidencia disponible** · [Cierre del bloque 11](evidence/bloque-11.md), [backend](evidence/backend.md), [frontend](evidence/frontend.md), [operación](evidence/operacion.md), [aceptación pendiente](evidence/aceptacion.md), [revisión visual](evidence/revision-visual.md), [galería](evidence/bloque-11-visual.html), [SC-002](evidence/sc002-results.json) y [repositorios](evidence/bloque-11-repos.json).
- **Contexto** · Backend completo en verde: 547 unitarias, 105 arquitectura, 246 integración, 215 HTTP. Frontend: check 29/166, build y Storybook OK; 155/155 sintéticas (zoom nativo incluido), 61/61 reales y regresión afectada 13/13. SC-002 final 40/40, 86,7–139,9 ms, sin duplicados. 66 capturas integradas y 54 compartidas, tres tamaños/dos temas, tabulación/Enter y tacto; revisión visual registrada. Multipart adicional 7/7 con máximo total exacto y primer exceso, Nginx/Garage, JPEG nuevo/WebP previo. Baselines de consumidores restaurados tras archivar 274 salidas con hash en el bloque. Repositorios y cambios heredados conservados, sin commits, despliegues ni edición de .env. PostgreSQL y Garage de pruebas detenidos; sin servidores propios en 4175/4176/6006. Checklist 16/16 intacta; sin extensions.yml ni hooks. No hay otra tarea técnica pendiente de este bloque.

## Cómo mantener esta bitácora

Al final de cada chat, sustituir los datos de «Punto de reanudación» con el estado vigente y añadir una entrada corta al historial. Si hubo una interrupción, registrar el mismo bloque y la primera tarea sin completar. Anotar las pruebas que quedaron preparadas para ejecutarse en un bloque posterior. No duplicar la lista de tareas ni cambiar `checklists/requirements.md`.

Al retomar, leer el punto de reanudación y la última entrada relevante. Contrastar lo registrado con las casillas de `tasks.md`, archivos modificados y pruebas disponibles. Los datos del historial pueden estar desactualizados si se cambió de rama o directorio.

## Historial

2026-12-29 · Bloque 01 · completo
T001–T016 cerradas. Se prepararon entornos, referencia visual, fixtures, permisos, persistencia, guard, recibos, dinero exacto, permisos frontend, transacción, errores y harness aislado.
Backend y frontend modificados en sus subrepositorios; `infrastructure/README.md` ajeno conservado. Se añadieron Inventory a AppModule, migraciones, pruebas y evidencia.
Decisiones para el siguiente bloque: empresa y permisos efectivos se vuelven a comprobar al confirmar; los recibos son idempotentes por empresa, actor y operación; no se deducen capacidades del rol.
Pruebas: arquitectura 9; acceso 11; escritura 7; migraciones 4; backend unitario 471; arquitectura completa 68; frontend permisos 5; `pnpm check` 126; builds, migración compilada y arranque OK. Rutas: `evidence/fundamentos.md` y logs vinculados.
Pendiente: T017–T027 del bloque 02, catálogo backend. La verificación visual de Productos queda para sus bloques de interfaz y cierre.
Siguiente acción exacta: comenzar T017, después de reconstruir estado y casillas.

### Plantilla de entrada

Copiar únicamente este formato al registrar una sesión. Mantener cada entrada breve, con enlaces o rutas a los resultados completos y sin credenciales.

```text
Fecha · Bloque NN · completo / parcial / bloqueado
Tareas cerradas y pendientes del bloque
Repositorios, ramas y archivos clave modificados
Decisiones o contratos que afectan al siguiente chat
Pruebas ejecutadas, resultados y rutas de evidencia
Pruebas pendientes, motivo y bloque responsable
Siguiente acción exacta y primera tarea abierta
```

2026-12-29 · Bloque 02 · parcial
T017–T027 cerradas. Se ejecutaron las pruebas contra PostgreSQL `_test` y backend HTTP real; el detalle devuelve `impactToken`, el estado exige `expectedImpactToken` y el controlador acepta multipart con payload JSON.
Backend modificado con entidad, unidades, migraciones, modelos, adaptadores, casos de uso, DTO/controlador y pruebas de contrato. Se preservaron los cambios ajenos de los subrepositorios.
Decisiones: el contexto de aplicación usa puertos sin depender de TypeORM; las escrituras reutilizan `InventoryTransactionPort` y su contexto transaccional.
Pruebas: typecheck, lint, formato, unitarias, arquitectura, build, migraciones PostgreSQL, integración de Productos y e2e HTTP real en verde. Frontend typecheck pendiente por falta de Node.js 24.
Pendiente: la evidencia visual H1 de Productos y T028–T034 corresponden al bloque 03.
Siguiente acción exacta: iniciar T035 en un chat posterior.

2026-12-29 · Bloque 03 · parcial
T028–T034 cerradas. Se completaron dinero opcional, API/query con UUID y caché por permisos, directorio/ficha, panel y confirmación con conflictos, navegación protegida, estados de acceso/página inválida y V1 sintética con evidencia visual. pnpm typecheck, pnpm lint, pnpm test (24/127) y pnpm build pasan. Se verificó redirección sin sesión y se capturaron vistas sintéticas de directorio, detalle y móvil.
Pendiente: la ejecución contra backend/PostgreSQL real queda para el cierre integrado posterior; el siguiente bloque de implementación es el 04.

2026-12-29 · Bloque 04 · completo
T035–T046 cerradas: contratos y límites de imágenes, Garage/PostgreSQL, búsqueda aislada, galería V2/V3, barrido por perfil con referencias/reservas y HTTP privado con errores 413/422.
Pruebas: backend typecheck, lint, unitarias, arquitectura Inventory 9, migraciones PostgreSQL 4, integración del bloque 9; frontend `tsc -b`, ESLint, Vitest 4 y Playwright local 1 en verde. Evidencia visual en `evidence/ui/product-gallery-real.png` y estado JSON asociado.
El siguiente bloque es el 05 (T047–T051); no se inició.

2026-12-29 · Bloque 05 · completo
T047–T051 cerradas. Se integraron pares de características con validación de nombres repetidos, selector de fotos con límites y liberación de previsualizaciones, galería accesible con estado de fallo, miniaturas privadas y coincidencias de búsqueda en directorio.
Pruebas: `tsc -b frontend/tsconfig.json` OK; ESLint dirigido OK; Vitest 25 archivos/129 pruebas OK; `product-images.e2e-spec.ts` 3 pruebas OK; integraciones de imágenes y búsqueda 6 pruebas OK; Playwright `product-gallery-real.spec.ts` 1 prueba OK. Se generaron capturas claras y oscuras en 1440×900, 768×1024 y 390×844.
Pendiente: T052–T060 del bloque 06 (precios · datos y Terceros). No se inició implementación de precios.
Siguiente acción exacta: reconstruir el estado y comenzar T052.

2026-12-29 · Bloque 06 · completo
T052–T060 cerradas. Se publicó `CustomerDirectoryPort` con lectura individual, lote acotado, búsqueda y elegibilidad; permisos vigentes separados por propósito, proyección limitada y módulo público acotado. Se añadieron entidades/modelos de listas, tarifas y vínculos, calendario de Bogotá y migración con FK internas por empresa, checks e índices.
Pruebas verdes: dominio 20, integración de directorio/esquema/migraciones 26 y arquitectura 9 (55 en total); tipos, ESLint y formato de archivos afectados OK. PostgreSQL aislado verifica reconstrucción, importes exactos, constraints, rollback y reversión/reinstalación sin diferencias ORM. Checklists 16/16; sin hooks registrados.
Pruebas preparadas y ejecutadas en rojo esperado: T052 34 casos por resolvedor ausente; T053 26 HTTP y T054 10 de concurrencia por rutas 404. T055 11 casos de UI por controles ausentes y 1 recorrido real que crea producto/cliente y se detiene en POST de lista 404. Las carreras aún no se ejercitaron, y la conformidad visual H3 sigue pendiente del bloque 08. No se consideran verificados los comportamientos posteriores al primer fallo esperado.
Evidencia: `evidence/bloque-06-precios-datos.md`, logs y capturas de la ficha/directorio actuales en Chromium 1280×720 claro. No se implementaron pantallas ni operaciones del bloque 07.
Siguiente acción exacta: reconstruir el estado y retomar T061–T065; dejar en verde T052–T054 al completar el bloque 07. T055 y la matriz visual completa de H3 corresponden al bloque 08.

2026-12-30 · Bloque 07 · retomado, incompleto
Se confirmó `resolvePrice` con 34/34 pruebas unitarias y ESLint. Se arrancó `postgres-test` con una clave efímera local y `TEST_DATABASE_URL` solo en el proceso; la aceptación HTTP ejecutó el fixture y falló en los 10 casos porque `GET /price-lists/:id` devuelve 404.
Pendiente: T061–T063 y T065 completos; además, el caso de uso de consulta de T064, ejecución de la aceptación HTTP/concurrencia con base aislada y evidencia completa del bloque. T061–T065 siguen sin marcarse `[X]`.
Siguiente acción exacta: completar y verificar T061–T065 del bloque 07; no empezar el bloque 08.

2026-12-30 · Bloque 07 · completo
T061–T065 cerradas. Se sustituyó la implementación parcial por puertos, casos de uso, adaptadores y DTO conectados al ejecutor transaccional existente. Los recibos de operación son persistentes; el orden de bloqueo abarca productos, listas y vínculo. La API valida origen/destino y todas las versiones mostradas, devuelve proyecciones paginadas y responde sin precio cuando falla Terceros. Los tokens de impacto incluyen las relaciones comerciales.
Verificación: `npm run verify` terminó con código 0: tipos, lint, formato, 61 suites/535 pruebas unitarias, 8 suites/68 pruebas de arquitectura y ambas compilaciones. Cinco suites de integración: 41 pruebas; dos suites HTTP: 27 pruebas. Los 34 casos de T052, los 26 de T053 y los 10 de T054 están verdes. No hay hooks registrados; checklist 16/16 sin modificaciones. Evidencia: `evidence/bloque-07-precios-api.md` y logs enlazados.
Pendiente: bloque 08, T066–T072, incluida la aceptación visual y de interacción de T055/H3. No se implementó interfaz en este chat.
Siguiente acción exacta: reconstruir Git y comenzar T066 en un chat nuevo. Apagado del equipo autorizado por el usuario al finalizar.

2026-12-30 · Bloque 08 · completo
T066–T072 cerradas. Se implementaron API tipada, Zod, consultas por permisos/empresa, directorio y panel de listas, editor de tarifas por lote, clientes y confirmaciones, detalle con pestañas y consulta desde Productos. Se conservaron versiones/impacto presentados y propuestas idempotentes; se requieren revisión y nueva confirmación tras 409. Se distinguen duplicados de nombre, resultado desconocido, precio cero, ausencia de base y fallo de dependencia. Se corrigieron foco durante escritura, nombres extensos, selección lateral y base exacta con COP.
Verificación: check/build final código 0; 150 unitarias frontend; 34 unitarias de resolución; 10 integración PostgreSQL; 26 HTTP; 28 navegador H3; H3 real y galería 2/2. Checklist 16/16 sin editar; sin hooks de extensión. 48 capturas y comparación con Kivo y consumidores previos, 1440×900, 768×1024 y 390×844 en claro/oscuro; teclado, foco, etiquetas, texto largo, tacto y ausencia de desbordamiento. Evidencia y comandos en `evidence/us3-precios.md`.
Pendiente fuera del bloque: V1 heredado omitido y comprobación conjunta de todos los recorridos/SC-005/SC-006 en bloque 11. Sin cambios de código backend, infraestructura, commits ni ramas.
Siguiente acción exacta: reconstruir Git/tasks y comenzar T073 del bloque 09 en otro chat. No se inició clasificación en este chat.

2026-12-30 · Bloque 09 · completo
T073–T081 cerradas. Se implementaron entidades/modelos/mappers, migración de clasificación con FK por empresa, directorios y mutaciones HTTP, vínculos opcionales preservados por omisión y filtros por intersección. Las escrituras bloquean clasificaciones anteriores y nuevas antes del producto; deshabilitar comprueba el conjunto de relaciones, también si el total no cambia. Se prueban aislamiento, concurrencia, rollback, idempotencia, permisos, conservación/retirada de vínculos inactivos y reactivación. El impacto de producto incluye ambas clasificaciones y listas.

Validación: `npm run verify` completo, 58 integración y 41 HTTP de Inventario; frontend check (27/153) y build OK. V6 define cuatro recorridos: uno pasa y tres fallan únicamente en UI de clasificación aún ausente, con capturas y alcance posterior no verificado explícitos. Se añadió T075a para corregir el guardado del cliente que intentaba interpretar `{id,version}` como ficha; ahora lee por GET y pasa la edición real de campos. También se adaptó la reversión de la prueba de precios al nuevo orden de dependencias. Los marcadores del checklist no se tocaron.

Pendiente: T082–T085, implementación y aceptación visual/interacción de H4; V1 heredado y cierre conjunto permanecen en bloque 11. Siguiente acción exacta: comprobar repositorios y tasks, retomar T082 y usar `run-bloque-09.ps1 -Area UI` para dejar V6 verde. No se implementó el bloque 10 en este chat. Detalle, logs y reproducción en [evidencia del bloque 09](evidence/bloque-09-clasificacion-backend.md).

### 2026-12-30 · Bloque 10 · Clasificación e integración de H4

- Completadas T082–T085. API de clasificación y consultas por compañía/permisos; directorios, ficha, alta/renombrado y estado con token presentado y nueva confirmación tras conflicto. Navegación propia, incluido el perfil sin acceso a productos.
- Integradas categoría y etiquetas en la ficha común, reconocimiento y retirada de vínculos inactivos, omisión de asociaciones ocultas al editar, y campos personalizados. Filtros en diálogo con contador, borrador/aplicación, URL validada, combinación con marca y valor personalizado, reinicio de página y limpieza real de claves.
- T083a añadida para corregir el prerrequisito visual encontrado durante T085: clase field sin definición, controles y nombres recortados. Input y tokens existentes, nombres envueltos y selector de fotos en español. Conservaron las láminas iniciales y se regeneraron las finales. La revisión visual aislada no encontró bloqueantes; pal se intentó primero, pero su modelo prescrito no admite imágenes.
- Validación: 11 HTTP + 11 integración backend; 4 V6 + 1 galería real; 19 UI; 29 suites/165 pruebas unitarias frontend, formato/lint/tipos/documentación y build OK. 42 capturas de matriz y 8 estados auxiliares, comparación con Kivo y consumidores, teclado, foco, tacto y nombres largos.
- Los primeros fallos de implementación (JSON de mutaciones, limpieza de URL, etiquetas accesibles y estilos) se corrigieron y los recorridos completos se repitieron en verde. Logs finales diferenciados de intentos previos. La prueba V6 ahora incluye marca y búsqueda por el valor personalizado algodón.
- Se conservaron todos los cambios heredados y las ramas reales de los repositorios. Sin commits, publicaciones, cambios de rama ni edición de .env; checklist intacto. Fixtures detenidos y estado documentado en evidence/bloque-10-repos.json.
- Continúa bloque 11, T086–T094. No se inició: faltan las verificaciones conjuntas, V1 heredado y las mediciones humanas de SC-001/SC-003. Este cierre acredita H4, sin declarar aceptados SC-005/SC-006 en conjunto.

2026-12-30 · Bloque 11 · checkpoint de ejecución

Implementados T086–T094 dentro del bloque. T087 cerrada. El usuario autorizó dejar T093/SC-001 y SC-003 pendientes, sin participantes. V7 8/8; SC-002 primera serie corregida 40/40, 95,6–665,5 ms (repetir tras últimos cambios de fotos); H1–H4 y V1 reales 7/7 con 60 capturas. Frontend final: check 29/166, build y Storybook OK; descubrimiento 155 sintéticas y 61 reales. Backend final: verify 545 unitarias, 105 arquitectura, build OK; integración completa en ejecución, seguida de HTTP secuencial. Procesos al checkpoint: runner backend sesión 88476; navegador sintético final 30947 (Storybook 95857). No usar IDs después de una interrupción sin consultar estado real.

Correcciones detectadas por verificación: multipart total 26.000.000 bytes, foto 5.000.000 bytes, payload 256 KiB; Nginx limita solo Productos. JPEG nuevo y lectura WebP previa. Mensajes de rechazo de fotos para evitar 500; imágenes autenticadas y URLs temporales; ids públicos sin claves Garage; etiquetas y errores accesibles del formulario; estado de producto recarga ficha tras recibo mínimo. Pruebas nuevas y runner en evidence/run-bloque-11.ps1. Revisión visual inicial detectó capturas prematuras de Terceros e imágenes: se corrigió la espera en product-integrated-real.spec.ts, falta regenerar/revisar el conjunto final con la suite real completa. No declarar T094/SC-006 cerrado aún.

Pendiente de ejecución al checkpoint: terminar backend Integration y HTTP; suite sintética final con RUN_NATIVE_ZOOM=1 y Storybook 6006; luego suite real completa en secuencia con HTTP (incluye performance e integrada corregida); regenerar galería, revisar visual, registrar frontend.md, revision-visual.md y cierre. Revisar tareas y logs antes de reanudar. Las suites de Terceros regeneraron evidencia en specs/001 y specs/002: archivar los outputs nuevos en evidence del bloque y restaurar únicamente sus archivos tracked, limpios al inicio. No modificar cambios heredados de los subrepositorios. No hay extensions.yml. No commits ni despliegues.

2026-12-30 · Bloque 11 · bloqueo detectado en regresión global

La integración completa falló en third-parties-performance.integration-spec.ts: el caso real de importación de 5.000 filas agotó 360.000 ms, y afectó las dos pruebas siguientes. Se conservó bloque-11-integration-attempt-1.log y se interrumpió el proceso que seguía trabajando después del timeout. T091 sigue [ ]. Se prepara repetición aislada sin cambiar umbrales ni omitir el fallo; mientras tanto, diagnóstico de Inventario/T086 en bloque-11-inventory-final.log. No atribuir los fallos en cascada a tres bugs distintos sin aislarlos. Backend verify final íntegro: 545 unitarias, 105 arquitectura, build en verde. Frontend final check 29/166, build y Storybook OK; 155 sintéticas y 61 reales descubiertas. Suite sintética final continúa (30947) con Storybook 95857; no iniciar real completa hasta liberar HTTP 4176. Capturas corregidas pendientes de regeneración por la suite real.

2026-12-30 · Bloque 11 · diagnóstico de Inventario cerrado

T086 cerrada: bloque-11-inventory-final.log, 10 suites/75 pruebas de integración en verde. Instalación, DBML, índices parciales, actualización conservando sedes/Terceros y reversión/reinstalación sin drift comprobadas. Se ejecuta HTTP global como verificación de compatibilidad y T090 (sesión 46917); T091 global sigue bloqueada por importación de Terceros. No hay cambios de producción de Terceros para ocultar ese fallo.

2026-12-30 · Bloque 11 · navegador sintético final en verde

Suite completa sintética 155/155, RUN_NATIVE_ZOOM=1, dos workers y Storybook 6006. Check frontend último 29/166. Multipart final aislado 7/7, incluido WebP previo en el mismo prefijo real de Garage. Se añadió compatibilidad explícita de extensiones previas solo en perfiles de Productos; avatar/logo conservan sus extensiones. Requiere repetir verify final por esas modificaciones y dos pruebas unitarias nuevas de propiedad/compatibilidad. HTTP global reveló además dos fixtures antiguos (taxonomy y third-parties-lifecycle) que no migraban Inventory al arrancar AppModule; corregidos. No considerar como cierre el log HTTP anterior fallido. Se está repitiendo aislado el caso de 5.000 filas, sin otra suite activa (sesión 79247, bloque-11-import-isolated.log). Después: verify + Inventory + HTTP, secuenciales, y suite real 61 casos con SC002 y capturas corregidas. T091 permanece pendiente.

2026-12-30 · Bloque 11 · repetición aislada de importación aprobada

El diagnóstico de 5.000 filas pasó sin otras suites activas: 183,764 s total; HTTP 55,6 ms, validación 63.821,2 ms; 5.000 contactos únicos, reenvío de confirmación sin duplicados. bloque-11-import-isolated.log: 1 aprobada, 3 omitidas por filtro diagnóstico; no es sustituto de la suite global. Se repite Prepare, Verify, Integration y HTTP completos en secuencia y sin otra carga de pruebas (sesión 69428). No volver a iniciar navegador real/HTTP a la vez. T091 sigue sin marcar hasta tener resultados globales. Se conservaron los fallos previos en bloque-11-integration-attempt-1.log y bloque-11-http-attempt-1.log. La suite sintética final ya está 155/155 verde, incluido zoom nativo; check frontend final 29/166 y build/Storybook previos verdes con el mismo código de producto. Storybook sigue 6006 (95857).

2026-12-30 · Bloque 11 · compatibilidad de despliegue corregida

La repetición global de integración acabó 29/33 suites y 240/246 pruebas: el caso grande de importación sí pasó. Los fallos restantes eran fixtures/expectativas anteriores a Inventory en alignment-deployment, deployment, company-profile-migrations e identity/initial-persistence. Se actualizaron grants de runtime para Inventory, catálogo de CLI, lista exacta de permisos y orden/revisiones de reversión y reinstalación sin quitar controles. La prueba compilada reveló además un registro doble de la conexión de Terceros; ThirdPartyCustomersModule ahora reutiliza ThirdPartiesPersistenceModule, que reexporta DatabaseModule internamente. Se conserva la frontera pública CUSTOMER_DIRECTORY. Diagnóstico de los cuatro archivos: 4 suites/22 pruebas aprobadas en bloque-11-deployment-final.log.

Se repite nuevamente Prepare, Verify, Integration y HTTP completos y secuenciales (63877) por la corrección real de composición. Sin otra carga de pruebas; Storybook sigue en 6006 (95857). Después ejecutar la suite real completa de 61 casos. No usar los logs de intentos como resultado final; están conservados en bloque-11-integration-attempt-1/2.log y bloque-11-http-attempt-1.log. El manifiesto integrado anterior (60 capturas) fue funcionalmente verde pero se debe regenerar por esperas de fotos/Terceros y tabulación completa; se añadieron cancelación/foco y ciclo de estado con foto preservada en los seis tamaños/temas. T091 y T094 aún sin marcar.

2026-12-30 · Bloque 11 · integración global aprobada

Prepare final y Verify final verdes (547 unitarias/105 arquitectura/build). Integration final completa en verde: 33 suites, 246 pruebas, 244,98 s; sin filtros ni omisiones. HTTP global continúa en la misma secuencia (63877); no se inició aún navegador real para conservar aislamiento. Los cuatro diagnósticos de expectativas y arranque están solucionados y la importación grande también pasa globalmente. Al terminar HTTP, ejecutar Browser real de 61 casos con run-bloque-11.ps1 y luego regenerar/revisar evidencia, estado de T088–T094 y cierre.

2026-12-30 · Bloque 11 · backend global cerrado

T090 y T091 marcadas [X]. Secuencia definitiva verde: Prepare (desarrollo aislado y OpenAPI), Verify 547 unitarias/105 arquitectura/build, Integration completa 33 suites/246 pruebas (244,98 s), HTTP completa 22 suites/215 pruebas (151,055 s), sin filtros ni omisiones. Logs bloque-11-*-final.log; backend.md resume incidencias y pruebas. Ya están resueltos los fallos de expectativas históricas y composición duplicada de pool.

Se ejecuta suite real completa (61 casos, sesión 12380) tras HTTP: run-bloque-11.ps1 -Area Real, log bloque-11-real-final.log. Incluye SC002 final y revisión integrada con tabulación real/Enter, tacto, foco de cancelación, ciclo de estado con foto conservada, error de foto sin perder ficha, y capturas con red/fuentes/imagenes estabilizadas. Al acabar: regenerar create-bloque-11-gallery.py, inspeccionar segunda lámina final (solo se ha usado una imagen en este hilo), registrar revision-visual.md y datos finales de frontend/aceptación, marcar solo lo aprobado, archivar/restaurar evidencia ajena regenerada por pruebas, capturar repos y parar fixtures. T093 pendiente acordada; no bloque 12.

2026-12-30 · Bloque 11 · correcciones de UI detectadas por suite real

La primera suite real completa descubrió 8 fallos/7 casos no ejecutados por grupos seriales: seis variantes integradas no restauraban foco al cancelar estado; el logo transparente del perfil se veía sobre bg-muted contra su contrato sobre blanco; una prueba de recuperación esperaba cerrar el formulario pese al cambio vigente de edición en línea. Se conserva bloque-11-real-attempt-1.log. Corregidos: ProductStatusDialog usa useModalFocus y disparador explícito data-product-status-trigger; CompanyLogoEditor usa lienzo blanco únicamente al mostrar imagen, conservando el vacío semántico; la prueba exige ahora éxito y botón deshabilitado con el formulario visible, según UI/UX de 002.

Diagnóstico tras corregir foco: integrada escritorio claro y V1 reales 2/2 en bloque-11-integrated-smoke-final.log. Check final 29/166, build y Storybook otra vez verdes. Pipeline actual 70786: regresión sintética directamente afectada company-settings + inventory-access, y después suite real completa 61 casos. No se modifica más código de backend (global verde 547/105/246/215). Al terminar y si está todo verde, regenerar galería/manifiesto, revisar segunda lámina final (una imagen usada hasta ahora), completar frontend.md, revision-visual.md y aceptación técnica; marcar T088/T089/T092/T094, conservar T093 [ ], archivar/regresar salidas de specs001/002 sin tocar cambios ajenos, guardar snapshot repos y parar fixtures.

2026-12-30 · Bloque 11 · último ajuste de captura y repetición real

Backend final continúa cerrado 547/105/246/215. T088/T089 marcadas [X]: medición SC002 corregida 40/40 (máximo último 222,9 ms; repetir resultado final dentro de suite actual), V7 8/8, historias compartidas y sintética global 155/155, regresión afectada 13/13. Última real terminó 60/61: único fallo 390 light porque el capturador esperaba miniaturas fuera de viewport que correctamente son lazy. Ajustado capturador para desplazar cada placeholder y esperar su carga antes de capturar, sin cambiar código del producto. Se conserva bloque-11-real-attempt-2.log.

Se ejecuta de nuevo Real completo con 61 casos (50836) y código estable; último check/build/Storybook verdes. No se ha inspeccionado segunda imagen final: esperar a que termine, generar create-bloque-11-gallery.py y ver bloque-11-review-2.jpg. Después redactar revision-visual.md y cerrar T092/T094 si procede. T093 queda [ ] por participantes explícitamente diferidos por usuario. Para retirar outputs de pruebas en specs001/002, ejecutar archive-consumer-evidence.py SOLO tras terminar todas las suites: copia evidencia nueva al bloque11 con hash y restaura únicamente tracked baselines que estaban limpios al inicio; conserva lo nuevo en archivo. Después snapshot de repos, verificar casillas/hooks, detener PostgreSQL y Garage fixtures. No bloquear con solicitudes de confirmación; todo esto está autorizado. No bloque siguiente: termina esta sesión al cerrar bloque11.

2026-12-30 · Bloque 11 · robustez final del instrumento visual

Repetición real llegó sin fallos de producto; primera captura integrada falló porque el placeholder de foto desapareció entre localizarlo y desplazarlo. Se interrumpió y conservó bloque-11-real-attempt-3.log. Ajuste solo del capturador: desplazamiento DOM síncrono con elemento opcional y espera a que baje la cantidad de pendientes. No se cambiaron producto ni umbrales. Se verifican ahora seis variantes integradas y V1 (42620, bloque-11-integrated-final.log); después repetir Real completo si todo pasa. Servicios 4175/4176 anteriores fueron identificados y detenidos antes de arrancar. Storybook no activo en este momento. Backend final cerrado, frontend final checks y regresión 13/13 verdes, suite sintética completa 155/155 verde. Solo falta Real/capturas/revisión y cierre.

2026-12-30 · Bloque 11 · revisión integrada y visual cerrada

Integrada final 7/7: bloque-11-integrated-final.log. 66 registros completos con archivo, tema real, viewport, fuente y foco; 54 screenshots de historias. Se generó galería y se inspeccionó la segunda lámina final bloque-11-review-2.jpg (ya se alcanzaron dos imágenes en el hilo: no abrir otra). Sin defectos visuales bloqueantes en los estados mostrados; carga de tarifas H3 desktop light está documentada como estado de carga. T094 marcada [X], revision-visual.md actualizado. T088, T089 y T090/T091 también [X]; solo T092 y T093 siguen pendientes.

Real completo está repitiéndose con el instrumento robusto (18056, bloque-11-real-final.log); no hacer cambios de código durante la prueba. Si pasa 61/61, actualizar frontend.md/aceptacion.md con números finales SC002 y estado V1–V7, marcar T092 [X], dejar T093 [ ] por los diez participantes. Después regenerar galería sin volver a cargar imágenes, ejecutar archive-consumer-evidence.py, snapshot repos, parar fixtures y cerrar continuidad con bloque11 parcial solo por participantes. No existe bloque12.

2026-12-30 · Bloque 11 · cierre técnico final

La última suite real completa pasó 61/61, sin filtros ni omisiones (6,9 min). T092 marcada [X]. T086–T092 y T094 completas; T093 queda [ ] por decisión expresa del usuario de dejar pendientes diez participantes. SC-002 final: 20/20 escritorio y 20/20 móvil, 86,7–139,9 ms; máximos 139,9 y 134 ms respectivamente, ninguna fila duplicada y todas las fichas accesibles. SC-004/SC-005 y SC-006 acreditados en el alcance documentado; no se simula aceptación humana. Plantilla participantes.csv vacía y protocolo en aceptacion.md.

Se ejecutó además el máximo total multipart exacto de 26.000.000 bytes y su primer exceso en Nginx/aplicación: suite dirigida 7/7. No hubo otro cambio de implementación del backend tras su cierre global. Las seis variantes integradas pasaron con captura robusta de fotos lazy, error conservando ficha, cancelación/foco, tabulación completa y tacto. Evidencia final: 66 capturas integradas y 54 compartidas, galería regenerada y revisión visual inspeccionada y registrada.

Se archivaron 274 salidas de QA de consumidores en evidence/consumer-regression con manifiesto y SHA-256; se restauraron sus baselines tracked, limpios al inicio, para mantener los cambios de este chat en el alcance del bloque. Snapshot final en bloque-11-repos.json: raíz feature/branches; frontend/backend/infra staging. No ramas nuevas, commits, staging de archivos, despliegues ni edición de .env. Se preservaron cambios previos de cada subrepositorio. PostgreSQL contabilidad-pricing-b08-test y Garage contabilidad-garage-test-1 detenidos al cierre; sin servidores propios en 4175/4176/6006. No existe extensions.yml: hooks previos y posteriores no aplican. Checklist requirements 16/16, solo lectura.

Este chat termina con el bloque 11. No hay bloque siguiente; cuando existan resultados reales, retomar únicamente T093, agregar tiempos/aciertos/valoraciones agregadas, revisar umbrales y marcar [X] solo si se cumplen.

### Evolución de la 004 · Bloques 12 a 18

FR-028 a FR-030 implementados. T095–T142 verificadas. Pasaron 552 pruebas unitarias, 105 de arquitectura, 250 de integración y 215 HTTP en backend. Frontend con 166 pruebas unitarias, 24 escenarios de clasificación, 44 de precios y acceso y recorridos reales H1–H4. SC-002 alcanzó 40/40. Se registraron 66 capturas integradas sin desbordamientos. Se detuvieron los servicios de pruebas. T093 queda pendiente de participantes para SC-001 y SC-003. [Resultados y capturas](evidence/evolucion-004.md).
