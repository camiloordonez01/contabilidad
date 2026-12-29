# Evidencia de verificación — Perfil empresa

**Cierre Phase 7, actualizado tras el polish:** T067–T072 y T074 completadas; **solo T073 y SC-001/SC-002 permanecen pendientes** por falta de participantes reales, confirmada por el usuario. SC-003, SC-004 y SC-005 están acreditados en el alcance ejecutado. `tasks.md` conserva las 74 tareas originales: 73 cerradas y una abierta. La continuación técnica documentada más abajo resuelve las diferencias del primer corte sin borrar su historial.

## Checks Phase 6 — US4 · T057–T066 · 2026-12-28

**Estado:** T057–T066 completadas con pruebas backend/frontend y capturas renderizadas reales. `tasks.md` conserva las 74 tareas originales y solo marca como completadas las tareas con evidencia suficiente.

| Tarea / prueba | Resultado |
|---|---|
| T057 `company-profile-conflict.e2e-spec.ts` | **Aprobado 3/3** contra PostgreSQL real (`contabilidad_test`, 127.0.0.1:55433): dos PATCH concurrentes producen un 200 y un 409, se correlaciona `lastChangeId`, la revocación devuelve 403 sin cambiar versión ni logo y la preparación fallida emite `organizations.profile.not_applied` conservando el logo vigente. Garage estaba disponible; la prueba de preparación usa su adaptador real. |
| T058 `profile-recovery.test.ts` | **Aprobado 4/4**: estado equivalente, versión/identificador coincidentes, cambios posteriores por campo, ausencia/reemplazo de logo y clasificación separada de rechazo confirmado, conflicto y resultado incierto. |
| T060–T064 | **TypeScript y ESLint aprobados**. El modelo separa base/propuesta/vigente; el hook conserva la propuesta, bloquea un segundo PATCH hasta GET, limpia al cambiar sesión/permisos y rebasea con versión y `changeId` nuevos. El componente G compara «Valor actual»/«Tu propuesta» y permite adoptar o reaplicar campos y logo. |
| T059 y T065 | **Playwright aprobado**: `company-profile-recovery.spec.ts` 5/5 (500, 503 genérico, GET fallido, dos editores y capturas); `company-profile-real.spec.ts` US4 1/1 con PostgreSQL real. El origen se ejecutó en `E2E_PORT=4175`, igual al CORS del fixture. |
| T066 | **Capturas reales 12/12**: B y G en 1440×900, 768×1024 y 390×844, claro/oscuro; foco del título verificado en conflicto, texto largo, ausencia de logo y permiso de solo lectura registrados. |
| Frontend unitario | **19 archivos / 115 pruebas aprobadas** mediante `npm exec -- vitest run`; `npm exec -- prettier --check .`, ESLint, TypeScript y `check:docs` aprobados. |
| `npm run verify` backend | **Aprobado**: typecheck, ESLint, Prettier, 49 suites unitarias / 416 pruebas, 5 suites de arquitectura / 43 pruebas y build. |
| `pnpm check` frontend | **Aprobado** con pnpm 11.20.0 usando el ejecutable estable de `%APPDATA%\\npm`: formato, ESLint, `tsc -b`, 19 archivos / 115 pruebas y `check:docs`. |

**Limitación visual registrada:** se conserva la advertencia de contraste documentada en Phase 5. Las capturas nuevas se obtuvieron con el origen 4175 autorizado por el fixture; no quedan pendientes de ejecución en Phase 6.

## Checks Phase 5 — US3 · T045–T056 · 2026-12-28

**Resultado:** completados T045–T056. Se conservaron las 74 tareas y sus marcas previas; T057–T074 permanecen pendientes para Phase 6–7.

**Entorno real:** Node 24.18.1, pnpm 11.20.0, PostgreSQL `contabilidad_test` en `127.0.0.1:55433` y Garage en `127.0.0.1:53900`. Las suites que comparten servicios se ejecutaron en secuencia.

| Suite | Resultado |
|---|---|
| `npm run verify` | Aprobado: typecheck, ESLint, Prettier, 49 suites unitarias / 416 pruebas, 5 suites de arquitectura / 43 pruebas y build. |
| Integración logo + regresión de textos | 2 suites, 19 pruebas aprobadas con PostgreSQL y Garage reales. Incluye preparación fallida, revocación bajo bloqueo, rollback, respuesta COMMIT incierta en ambos desenlaces, reserva liberada, limpieza concurrente, retención de 24 horas, referencia vigente y fallo de limpieza posterior al éxito. |
| E2E HTTP `company-profile-logo.e2e-spec.ts` | 10 pruebas aprobadas: replace/remove, JPEG/PNG, límites inclusivos, 413 por bytes, 422 por píxeles/contenido/MIME/duplicado/acción incompatible y preservación del estado anterior. |
| Regresión T018 `company-logo-read.e2e-spec.ts` | 2 pruebas aprobadas. |
| Frontend `pnpm check` | Aprobado: formato, lint, tipos, 18 archivos / 111 pruebas y check documental. |
| Frontend `company-profile-logo.spec.ts` | 9/9 aprobadas: previsualización horizontal, vertical y transparente, cancelación, invalidación tardía, retirada, deshacer, teclado, foco, URL temporal y D–F visual en 1440×900, 768×1024 y 390×844, claro/oscuro. |
| Frontend `company-profile-real.spec.ts` | 4/4 aprobadas: publicación visible desde otra cuenta, fallo de preparación con reintento, transparencia sobre blanco y avatar personal intacto. |

**Consistencia:** `keep`, `replace` y `remove` se validan en servidor; JPEG/PNG se validan por firma y decodificación; 2 MiB y 16 millones de píxeles se aplican antes de publicar. La referencia, versión y `last_change_id` cambian juntas bajo bloqueo. La compensación consulta referencias en una transacción nueva después de esperar el bloqueo y conserva el objeto si la comprobación es incierta. `release` se ejecuta en `finally`; la limpieza diaria usa prefijo propio, ventana de 24 horas, referencias y reservas, sin iniciar tareas desde CLI.

**Limitación visual registrada:** axe no detectó problemas estructurales ni de teclado en el editor. La auditoría global conserva una advertencia preexistente de contraste en `.group-data-\[size=sm\]\/avatar\:text-xs`, fuera del editor de logo; se dejó registrada en vez de atribuirla a T045–T056. Las capturas D–F y la comparación Kivo se encuentran en `phase5-*.png`, `phase5-captures.jsonl` y `phase5-kivo-captures.json`.

## Checks Phase 4 — US2 · T030–T044 · 2026-12-28

**Alcance de esta ejecución:** exclusivamente edición de textos compartidos con `keep`. Se conservaron la lectura y el cliente FormData de US1. No se implementaron mantenimiento de logos ni resolución avanzada de conflictos. Las secciones anteriores de fundamentos/US1 y el bloque histórico «Checks Phase 4 — T045–T056» se conservan más abajo como historial, no como certificación de US3 en esta ejecución.

### Preparación y aislamiento

- Skill `speckit-implement`; feature resuelta por `check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks` a `specs/002-editar-perfil-empresa`. Checklist `requirements.md`: **16/16** revisadas, cero pendientes; no se editaron sus marcas.
- Consultados constitución, instrucciones del proyecto, reconciliación, checks vigentes de Phase 3, spec, plan, modelo, contrato HTTP, UI/UX, quickstart y guías de formularios/listados/verificación. No existe `.specify/extensions.yml`: sin hooks previos ni posteriores que ejecutar.
- Node **24.18.1**, pnpm **11.20.0**, npm en backend. En Windows se priorizó `%APPDATA%/npm` para usar pnpm 11.20.0 frente al shim de NVM que fallaba al resolver `24.x.x`. No se cambiaron dependencias ni lockfiles.
- PostgreSQL aislado `contabilidad_test` en `127.0.0.1:55433` y Garage en `127.0.0.1:53900`; fixtures sintéticas de Identity/Organizations. Ningún secreto se registró en esta evidencia.
- Suites que comparten base o puerto **4176**, siempre secuenciales y con un worker; frontend real en **4175**. Cada fixture inicializa migraciones y datos y libera sus recursos. La suite de edición avanza únicamente el reloj de la fixture 901 segundos entre escenarios para separar ventanas de login; mantiene la política de Identity sin cambios.
- Ignore files y exclusiones existentes comprobados para los proyectos privados Node/Docker; no se requirieron nuevos archivos de publicación o ignore.

### Resultados finales

| Comando / cobertura | Resultado |
|---|---|
| Backend `npm run verify` | **Aprobado**: tipos, ESLint, Prettier, 48 suites unitarias / **406 pruebas**, 5 suites de arquitectura / **43 pruebas**, build de aplicación y herramientas. |
| Backend unitario dirigido a agregado, VO, caso de uso y escritor | **4 suites, 68 pruebas aprobadas**; incluido en el total global anterior. |
| `npm run test:integration -- --runTestsByPath src/contexts/organizations/tests/integration/company-profile-update.integration-spec.ts` | **1 suite, 6 pruebas aprobadas con PostgreSQL real**. |
| `npm run test:e2e -- --runTestsByPath tests/e2e/company-profile-update.e2e-spec.ts` | **1 suite, 6 pruebas HTTP reales aprobadas** con PostgreSQL/Garage y sesión de Identity. |
| Frontend `pnpm check` | **Aprobado**: formato, ESLint sin advertencias, tipos, **17 archivos / 98 pruebas**, enlaces y cobertura documental de stories. |
| `pnpm exec playwright test --config playwright.real.config.ts company-profile-edit.spec.ts --workers=1 --reporter=line` | **16/16 escenarios aprobados**; sesión real, pruebas de fallos HTTP controlados y seis combinaciones visuales C–E. |
| `pnpm exec playwright test --config playwright.real.config.ts company-profile-real.spec.ts --workers=1 --reporter=line --grep 'US2:'` | **2/2 escenarios aprobados**, sin omisiones: logo inaccesible con `keep`; segunda cuenta, borrado de opcionales y aislamiento de B/«Mi perfil». |
| Frontend `pnpm build` / `pnpm build-storybook` | **Aprobados** con el código final. Storybook construido no equivale a ejecutar auditorías a11y. |
| Formato backend después de exportar OpenAPI | **Aprobado** (`npm run format:check`). |
| Capturas C–E | **19 originales**, viewport/tema/DPR/foco/pasos registrados en [manifiesto](phase4-captures.jsonl), comparación en [UI/UX](ui-ux.md). |

El comando de Playwright del archivo `company-profile-edit.spec.ts` se selecciona ahora también mediante la configuración real; no depende de la selección por nombre `*-real*`. Los fallos simulados se distinguen de la persistencia real: 422 remoto, 503 confirmado, pérdida de confirmación y reconsulta inducida usan interceptores controlados; los recorridos de persistencia/aislamiento no simulan el PATCH. La reconsulta durante edición usa el cliente Query existente para forzar un GET, sin reemplazar la base del editor.

### Evidencia por tareas

| Tareas | Comportamiento acreditado |
|---|---|
| T030, T038 | HTTP real exige multipart y un `profile`, rechaza sintaxis/estructura (400), esquema/tipos/campos/partes y archivos incompatibles (422), bytes superiores al límite (413), permisos de solo lectura o solo edición y empresas ajenas (403). Valida detalles por campo, envoltura confirmada, caché privada, propuesta equivalente y versión obsoleta (409). |
| T031, T034, T035 | Límites inclusivos tras trim, puntos de código Unicode, NIT de 1–15 cifras ASCII, ceros iniciales, separadores inválidos, dígito y borrado de opcionales. Teléfono con una cifra y `+` solo al inicio; correo con una arroba y partes de dominio no vacías. `800.197.268` produce `4`. Cambio equivalente conserva versión, identificador e instante; regresión de reloj conserva el instante anterior. |
| T032, T036 | Fila bloqueada antes de reautorizar y comparar; escritura conjunta en PostgreSQL; rollback confirmado sin cambios parciales; `keep` toma la referencia bloqueada; no-op intacto; revocación del puerto de acceso mientras la escritura espera el bloqueo; exactamente un éxito al competir por una revisión. Identity efectiva se ejercita adicionalmente en HTTP y casos de uso. |
| T037 | Lectura y edición exigidas al entrar y bajo bloqueo; sin escritura ante denegación. Pruebas de conflicto, revocación y errores inciertos. Escritor distingue fallo previo/rollback confirmado de COMMIT con resultado desconocido; solo los primeros autorizan `not_applied`. |
| T033, T039–T042 | Base inmutable y `changeId` capturados al abrir; reconsultas no los sustituyen; envío único sin reintento automático; conservación de borrador; errores locales/remotos y primer foco; bloqueo de edición/cierre durante envío; descarte por todos los cierres, Atrás y navegación interna; éxito, aviso y foco; pérdida de edición y lectura con retirada de datos/caché. Tras resultado incierto, incluso una comprobación fallida o exitosa mantiene bloqueado otro PATCH hasta cerrar y revisar. |
| T043 | Stories de editor normal, validación, descarte, envío, éxito y revocación. Dos pruebas reales verifican lectura desde otra cuenta, limpieza de opcionales, datos personales y B intactos, y conservación de bytes del logo al guardar texto con descarga interrumpida. |
| T044 | C–E verificados en escritorio, tableta y móvil de 390 px, claro/oscuro, teclado, foco, desplazamiento y contenido largo. PNG originales, metadatos y cotejo local Kivo registrados. |

### OpenAPI y compatibilidad

Se exportó `backend/artifacts/openapi.json` desde la aplicación de pruebas ya inicializada, usando el generador existente. Se añaden exactamente **tres operaciones en dos rutas**: GET/PATCH de ficha y GET de logo. El PATCH documenta solo multipart y 413/422; el logo conserva respuesta JPEG. La prueba compara las operaciones anteriores con el documento previo a exportar.

La comprobación semántica adicional frente a HEAD conserva todas las rutas anteriores y los esquemas referenciados al excluir descripciones. La regeneración corrige descripciones Unicode y retira el componente histórico `ClassificationIdentificationDto`, que no tenía referencias; no modifica los contratos operativos anteriores. El diff textual grande del artefacto no corresponde a cambios en endpoints ajenos.

### Incidencias corregidas y límites del cierre

Durante la ejecución se detectaron y corrigieron: un ensayo inicialmente basado en dobles que no acreditaba PostgreSQL, propagación de Escape entre modales, clic exterior antes de estabilizar la capa, reconsulta no disparada por la política global de foco, límite de login de la fixture, capturas durante la animación, texto largo recortado y foco de errores remotos mientras el fieldset seguía deshabilitado. Los resultados finales anteriores sustituyen esos intentos fallidos; no hay fallos pendientes en el rango.

Instantánea histórica antes de Phase 5: el contrato de tres acciones estaba conectado, pero US2 solo ofrecía edición de textos con `keep`; T045–T056 y la protección de objetos estaban pendientes en esa instantánea. La evidencia vigente de Phase 5 se encuentra al inicio de este documento. Phase 6 conserva pendiente la comparación por campo y resolución avanzada; el bloqueo básico de reenvío de US2 no la sustituye.

Inventario completo de archivos: [phase4-files.md](phase4-files.md). No se realizaron commits. `tasks.md` conserva **74 tareas originales**, sus identificadores, orden, textos y marcas previas; únicamente se añaden las marcas de cierre T030–T044 respaldadas por esta evidencia.

## Verificación vigente · 2026-12-28 · T001–T016

Se consultó primero `reconciliation.md`. Esta ejecución completa exclusivamente los fundamentos de fases 1 y 2; no realiza commits, no habilita ni cierra fases posteriores. Se conservan abajo las declaraciones históricas del 27 de diciembre. Las casillas históricas no prueban el estado actual ni sustituyen los resultados fechados de esta sección.

### Entorno aislado comprobado

| Elemento | Resultado del 2026-12-28 |
|---|---|
| Node / npm | `v24.18.1` / `11.16.0`. |
| pnpm | `11.20.0` mediante `%APPDATA%/npm/pnpm.cmd`; el ejecutable anterior en PATH falla porque su gestor nvm no tiene versión activa. Para comandos anidados, anteponer esa carpeta al PATH del proceso. No se cambió configuración global. |
| Docker | Cliente y servidor `29.9.2`. Al inicio el daemon estaba detenido; se inició Docker Desktop y se ejecutaron `npm run db:test:up` y `npm run storage:test:up`. |
| PostgreSQL | `postgres:18-bookworm`, `contabilidad-postgres-test-1` saludable, `127.0.0.1:55433`, base exclusiva `contabilidad_test`. |
| Garage | `dxflrs/garage:v2.4.1`, `contabilidad-garage-test-1`, `127.0.0.1:53900`; bootstrap de fixture completado. No se requiere una operación de logo para cerrar este rango. |
| Aislamiento | URL de prueba solo en el entorno del proceso. El helper rechaza nombres sin `_test`; suites de migraciones y persistencia ejecutadas en serie con `--runInBand`. Los esquemas de fixture se eliminan al terminar. No se incluyen secretos en la evidencia. |
| Ignore files | Verificados `.gitignore`, `.dockerignore`, `.prettierignore` y `eslint.config.mjs` existentes: dependencias, builds, cobertura, logs y entorno quedan excluidos según la herramienta. No hay publicación npm ni cambios Terraform/Helm en este rango. |

### Inventario de partida y sus límites

La partida de esta reanudación ya contiene código de fases posteriores. No existe una captura certificada de OpenAPI, permisos efectivos, dimensiones UI o resultados de comandos anterior a su implementación. No se puede reconstruir ni medir retrospectivamente esa línea base. Se conserva el inventario histórico como declaración, no como medición nueva.

- Contrato anterior: nueve concesiones (`identity.profile.read`, `identity.profile.update` y siete `third-parties.*`) y `GET/PUT /api/v1/me/profile`, con ruta web `/account/profile`. `PROFILE_PERMISSIONS` sigue limitado al perfil personal.
- Contrato actual: añade `organizations.profile.read` y `organizations.profile.update`. El esquema de sesión acepta respuestas anteriores, ampliadas y solo lectura. La política no infiere acceso por nombre de rol.
- `AddCompanyProfilePermissions1798416000000` amplía la restricción, concede ambos permisos a `admin` y `super-admin` e incrementa revisión. El ensayo real conserva 27 concesiones anteriores de tres roles sintéticos, añade cuatro, verifica revisiones `7 → 8 → 9 → 10` al aplicar/revertir/reaplicar y comprueba que `auditor` no recibe permisos empresariales automáticamente.

Inventario HTTP actual por inspección de `CompanyProfileController`, el guard y el contrato original; **no es una ejecución de la matriz HTTP** de fases posteriores:

| Método y ruta bajo `/api/v1` | Autorización | Respuesta / fuente actual |
|---|---|---|
| `GET /companies/{companyId}/profile` | Bearer, empresa propia y lectura | 200 `CompanyProfileDto`; errores declarados 400/401/403/404/500. |
| `GET /companies/{companyId}/profile/logo` | Bearer, empresa propia y lectura | 200 `image/jpeg` binario; errores declarados 400/401/403/404/500. La versión y matriz completa siguen perteneciendo a sus tareas HTTP. |
| `PATCH /companies/{companyId}/profile` | Bearer, empresa propia, lectura y edición | JSON o multipart; 200 `CompanyProfileDto`; errores declarados 400/401/403/404/409/422/500/503. |

El contrato `contracts/company-profile.md` conserva envolturas, versiones, códigos y recuperación originales. El artefacto existente `backend/artifacts/openapi.json` contiene el perfil personal y Terceros pero no el perfil empresarial: queda pendiente su exportación y verificación en la tarea propietaria; no se presenta como inventario vigente certificado. Tampoco se certifican aquí 401/403 por HTTP, UX renderizada ni revalidación mientras se espera el bloqueo (T036–T038).

### Evidencia de fundamentos

| Tarea | Evidencia comprobable |
|---|---|
| T001–T002 | ADR 0009 conserva propiedad y composición; README de Organizations corrige la superficie actual y documenta responsables, consumidores y los tres vectores del NIT compartidos con Terceros/shared kernel. |
| T003 | Matriz vigente A–G, F/G corregidos, seis referencias Kivo identificadas por dimensión/tema e inventario real de dimensiones PNG. Conserva el registro histórico y enumera las lagunas que exigen nueva evidencia. No acredita conformidad visual ni cierra tareas posteriores. |
| T006, T010–T011 | Pruebas SQL anteriores conservadas; ensayo PostgreSQL real de instalación limpia, evolución, restricciones, datos/grants/revisiones, reversión, reaplicación e idempotencia. Corrección posterior `DeriveCompanyProfileDigit1798416000002` registrada, sin editar migraciones anteriores; rechaza logos duplicados antes de modificar el esquema y deriva el dígito al revertir. |
| T012 | Prueba unitaria de la matriz ninguna/solo edición/solo lectura/ambas, empresa ajena antes de consultar, alcance efectivo incoherente y errores/revocación. Una resolución vigente exige lectura y edición para guardar, también fuera de HTTP. |
| T014 | Creación normalizada, reconstrucción con dígito derivado, opcionales, límites, versión bigint positiva, UUID de cambio, fechas y cambios monotónicos; errores propios `InvalidOrganizationState`. |
| T015 | Modelo sin columna del dígito, mapper y adaptadores alineados; PostgreSQL comprueba metadatos sin diferencias, ficha anterior con valores nulos, ficha completa/versionada, lectura de perfil con dígito calculado y consultas públicas simples/por lote mínimas. |
| T016 | El test de arquitectura compila y ejecuta consultas con repositorio sustituido y sin Identity/acceso/almacenamiento; comprueba composición y binding del adaptador. El test de persistencia comprueba consultas con PostgreSQL real. El guard existente se conserva. |

### Resultados de comandos

| Comando / comprobación | Resultado del 2026-12-28 |
|---|---|
| Prerrequisitos Spec Kit / checklist | Feature correcta, documentos detectados; `requirements.md`: 16/16, sin modificar sus marcas. `.specify/extensions.yml` ausente: sin hooks previos ni posteriores. |
| Backend `npm run typecheck` / `npm run lint` | Aprobados sobre el árbol actual. |
| Backend Prettier dirigido | Los 16 archivos de código/pruebas/documentación modificados en este rango pasan; `git diff --check` sin errores. |
| Backend `npm test` | **47 suites, 365 pruebas aprobadas**. Incluye agregado, acceso, NIT compartido, Terceros y política de Identity. |
| Backend `npm run test:architecture` | **5 suites, 43 pruebas aprobadas**. Se corrigió un error de orden de imports en la nueva prueba antes de obtener este resultado. |
| Backend `npm run build` | Aprobado, incluidos `nest build` y `build:tools`. |
| Backend integración dirigida | **2 suites, 23 pruebas aprobadas**, ejecutadas en serie sobre PostgreSQL aislado: `company-profile-migrations.integration-spec.ts` y `persistence.integration-spec.ts`. |
| Backend `npm run verify` | **Bloqueado en formato global** por tres archivos fuera de T001–T016: `get-company-logo.use-case.spec.ts`, `tests/e2e/company-logo-read.e2e-spec.ts` y `tests/e2e/company-profile-read.e2e-spec.ts`. Las etapas posteriores se ejecutaron por separado según las filas anteriores. |
| Frontend `pnpm check` | **Bloqueado en formato global** por `e2e/company-profile-real.spec.ts`. No se modificó ese recorrido de fase posterior. |
| Frontend `pnpm lint` / `pnpm typecheck` / `pnpm build` / `pnpm check:docs` | Aprobados con pnpm 11.20.0. |
| Frontend sesión dirigido | **2 archivos, 21 pruebas aprobadas**: `contracts.test.ts` y `session-controller.test.ts`, con `--maxWorkers=1 --no-file-parallelism`. Acredita T005 y compatibilidad de T008. |
| Frontend suite completa | **14 archivos aprobados, 1 fallido; 66 pruebas aprobadas, 1 fallida**. `third-party-lifecycle.test.tsx`, caso `replaces the singular identity with the expected version`, agota 5000 ms. Se reprodujo también en serie; no se corrige Terceros en este rango. |
| UI renderizada / Storybook / HTTP e2e integral | Phase 3 ejecutada: Storybook construido, capturas A/B registradas y HTTP E2E real aprobado. `verify:all` global conserva sus bloqueos ajenos a este alcance. |

Reproducción de las dos suites de base (desde `backend`, con `TEST_DATABASE_URL` configurada en el entorno y base terminada en `_test`): `node --experimental-vm-modules node_modules/jest/bin/jest.js --selectProjects integration --runInBand --runTestsByPath tests/integration/company-profile-migrations.integration-spec.ts src/contexts/organizations/tests/integration/persistence.integration-spec.ts`.

Los resultados de fundamentos respaldan el cierre de T001–T016. Los fallos globales y el trabajo posterior siguen explícitos; las 74 unidades y los identificadores originales se conservan, sin ejecutar fase 3 ni realizar commits.

## Registro histórico · 2026-12-27

Alcance declarado entonces: T017–T029 sobre T001–T016; numeración histórica anterior a la reconciliación. Las siguientes tablas y casillas se conservan sin reinterpretarlas como verificaciones actuales.

## Entorno y servicios

| Elemento | Estado / versión |
|---|---|
| Node.js | `v24.18.1` disponible; quickstart requiere rama `>=24.11 <25`. |
| npm | `11.16.0` disponible. |
| pnpm | `9.29.2` disponible; el quickstart fija pnpm 11.20, por lo que la comprobación completa queda pendiente de esa versión. |
| Docker | servidor disponible; PostgreSQL de prueba y Garage de prueba aparecen levantados y saludables. |
| `TEST_DATABASE_URL` | Ejecutada contra `contabilidad_test` aislada en `127.0.0.1:55433`; no se guardan credenciales. |
| Base permitida | `contabilidad_test`; el harness crea una base temporal con sufijo `_test` y la elimina al cerrar. |

## Estado inicial de checks

- [x] Prerrequisitos Spec Kit y tareas detectados.
- [x] Checklist de requisitos: 16/16.
- [x] Servicios Docker de prueba detectados.
- [ ] `npm run verify:all` del backend: pendiente de `TEST_DB_PASSWORD` y de completar T005–T016.
- [x] `pnpm build` y Storybook: aprobados con pnpm 11.20.0; `pnpm check` global conserva el fallo heredado de Terceros documentado arriba.
- [ ] Evidencia visual A–G: pendiente de la implementación de pantallas en Phase 3.

## Concesiones vigentes y previstas

Antes de esta feature existen nueve permisos: `identity.profile.read`, `identity.profile.update`, `third-parties.read`, `third-parties.create`, `third-parties.update`, `third-parties.status.update`, `third-parties.taxonomy.manage`, `third-parties.import` y `third-parties.export`. Esta feature añade `organizations.profile.read` y `organizations.profile.update`, separados de `PROFILE_PERMISSIONS`; la migración debe concederlos a `admin` y `super-admin` sin duplicados y actualizar la revisión de rol.

## Inventario HTTP anterior

- `GET/PUT /api/v1/me/profile` (perfil personal, Identity): contrato existente.
- `/account/profile` (ruta frontend de perfil personal): existente y protegido por autenticación.
- Endpoints de perfil empresarial de Organizations: no existen al inicio de T001–T004; se incorporarán después de la base fundacional.

## Concesiones y riesgos

No se guardan secretos, tokens, contraseñas ni datos reales. La verificación PostgreSQL, migraciones, restauración, arquitectura y pruebas de integración se debe repetir con una base `_test` desechable al completar T006, T010, T011, T015 y T016.

## Checks Phase 4 — T045–T056

- [x] TypeScript (`tsc -b`) del frontend.
- [x] ESLint dirigido sobre `CompanyProfileView` y sus pruebas, sin advertencias.
- [x] Prettier dirigido sobre los archivos del editor.
- [x] Vitest dirigido: 1 archivo, 2 pruebas; suite completa: 15 archivos, 67 pruebas.
- [x] `vite build` de producción completado.
- [x] Verificación visual/interactiva de edición en Chromium: escritorio 1440 px, tableta 768 px, móvil oscuro 390 px, validación, descarte, guardado, previsualización de logo y conflicto; capturas registradas en `evidence/company-profile-edit-*.png`.
- [x] Playwright real: edición 1/1 y lectura de perfiles 2/2, ejecutado con un worker porque ambos harness comparten el puerto 4176.

## Checks Phase 3 — US1 · T017–T029 · 2026-12-28

- [x] PostgreSQL/Garage validados: `contabilidad-postgres-test-1` saludable en `127.0.0.1:55433`, `contabilidad-garage-test-1` activo en `127.0.0.1:53900`; se ejecutaron las migraciones de los tres contextos sobre `contabilidad_test` y el bootstrap del logo.
- [x] Backend dirigido: `typecheck`, `lint`, 2 pruebas unitarias de casos de uso (6 pruebas) y HTTP E2E real con PostgreSQL/Garage de ficha/logo (2 suites, 6 pruebas).
- [x] Frontend dirigido con pnpm 11.20.0: `typecheck`, `lint`, Prettier y Vitest; 16 archivos, 69 pruebas aprobadas.
- [x] Backend `npm run build` y frontend `pnpm build` aprobados después de los cambios de lectura.
- [x] Playwright real con PostgreSQL/Garage: lectura A (2/2), perfil B con logo privado (1/1) y estado previo al login (1/1), ejecutado con un worker y capturas registradas.
- [x] Se corrigieron versión positiva canónica, fecha UTC, conflicto de revisión del logo, códigos diferenciados de ficha/logo, claves de consulta por generación de sesión, revalidación ante 403 y navegación «Configuraciones → Perfil empresa».
- [x] HTTP E2E real de backend: envoltura, vacíos, caché, UUID inválido, cuenta sin acceso, empresa propia no disponible, JPEG privado, ausencia, fallo de almacenamiento, versión obsoleta, sesión inválida y acceso cruzado.
- [x] T019/T027/T029: pruebas de estados, stories, harness real y matriz visual A/B completadas; Playwright real 5/5 aprobado con PostgreSQL/Garage.
- [x] Storybook de frontend construido correctamente tras añadir las stories de estados de Perfil empresa.
- [ ] `pnpm check` global y `npm run verify:all` no se declaran aprobados: contienen suites y archivos fuera del alcance de Phase 3.


## Phase 7 — T067–T074 · cierre y pendientes reales · 2026-12-28

### Resultados reproducibles

| Tarea | Comando/evidencia | Resultado |
| --- | --- | --- |
| T067–T068 | Revisión de documentación backend/frontend y `check:docs` | Aprobado; catálogo, permisos, HTTP, arquitectura, despliegue, reversión y consumidores documentados |
| T069 | `npm run openapi:export` con PostgreSQL/Garage de prueba aislados; `npm run test:architecture -- --runTestsByPath tests/architecture/company-profile-openapi.spec.ts` | Aprobado. `backend/artifacts/openapi.json` contiene 40 operaciones: exactamente GET ficha, GET logo y PATCH ficha, con respuestas y multipart; 37 operaciones anteriores permanecen |
| T070 | `npm run verify:all` | **Aprobado, salida 0:** 49 suites/416 unitarias, 6 suites/57 pruebas de arquitectura, build, 23 suites/171 pruebas de integración y 17 suites/167 E2E. PostgreSQL y Garage reales; suites de servicios secuenciales. |
| T071 | `pnpm check`; `pnpm build`; `pnpm build-storybook`; Playwright | Check 19 archivos/115 pruebas, build y Storybook aprobados después de las correcciones. Simulado final: **77/77**; real final: **45/45**, sin omisiones, con un worker. Incluye 18 verificaciones técnicas de contraste entre tres consumidores. |
| T072 | `evidence/ui-ux.md`, capturas Phase 4–7 y stories | **Completada.** Matriz A–G revisada; G espera tema/transiciones y muestra la comparación completa sobre el pie fijo en seis combinaciones, con teclado. Contraste del avatar corregido mediante token existente, mínimo 5,649:1 y axe sin excepciones. Advertencia histórica conservada con evidencia de resolución. |
| T073 | `evidence/usability.md` | No ejecutado: no hubo diez participantes reales; no se inventan tiempos ni porcentajes |
| T074 | Esta tabla, trazabilidad individual y [prueba de recuperación](tasks-recovery.json) | **Completada:** cuatro historias, catorce FR y cinco SC conciliados. Solo T073 y SC-001/SC-002 quedan abiertos por evaluación humana ausente. Tablero recuperado desde copia real: 74 tareas en orden y todos los bytes ajenos a casillas conservados. |

### Comandos y versiones de la ejecución final

Entorno comprobado en [phase7-environment.txt](phase7-environment.txt): Node 24.18.1, npm 11.16.0, pnpm 11.20.0, PostgreSQL 18.6, Garage 2.4.1, Playwright 1.65.0, Storybook 10.6.7, Vite 8.3.8, Vitest 5.1.0 y TypeScript 6.0.3. Checklist `requirements.md`: 16/16, sin editar casillas; `.specify/extensions.yml` ausente en los controles previo y posterior, sin hooks que ejecutar. Ignore files existentes adecuados; proyectos privados sin archivos nuevos de publicación.

| Directorio / comando | Resultado observado | Registro |
| --- | --- | --- |
| backend · `npm run migration:run -- --all` con `APP_ENV=local`, `NODE_ENV=development` y URL aislada preparada | Organizations y Terceros ya migrados; Identity aplica sus tres migraciones, incluida la concesión empresarial. | [Migraciones](phase7-migrations.txt) |
| backend · `npm run openapi:export` | Salida 0; 40 operaciones, exactamente tres de perfil y 37 anteriores conservadas. Logo JPEG binario; errores JSON; PATCH multipart con `profile` y archivo opcional `logo`. | [Exportación](phase7-openapi-export.txt) |
| backend · `npm run test:architecture -- --runTestsByPath tests/architecture/company-profile-openapi.spec.ts tests/architecture/third-parties-openapi.spec.ts` | 2 suites / 15 pruebas aprobadas. Se valida cada operación anterior de Identity/salud y las 24 de Terceros, además de las tres nuevas. | Incluido también en el check global de arquitectura. |
| backend · `npm run test:e2e -- --runTestsByPath tests/e2e/http.e2e-spec.ts` | 9/9 aprobadas tras corregir el catálogo del fixture. | [HTTP dirigido](phase7-http-e2e.txt) |
| backend · `npm run verify:all` | **95 suites / 811 pruebas**, formato, lint, tipos y builds aprobados. Sin omisiones de integración o E2E. | [Backend completo](phase7-backend-verify-all.txt) |
| frontend · `pnpm check` con `%APPDATA%/npm` al comienzo de PATH | Formato, lint, tipos, 19 archivos / **115 pruebas** y enlaces/stories aprobados. | [Check posterior](phase7-polish-check.txt) |
| frontend · `pnpm build` | Aprobado después de la corrección de contraste. | [Aplicación](phase7-polish-build.txt) |
| frontend · `pnpm build-storybook` | Aprobado; avisos no bloqueantes de docgen de `preview.tsx` y tamaño de chunks. No equivale a auditoría a11y. | [Storybook](phase7-polish-storybook.txt) |
| frontend · `RUN_NATIVE_ZOOM=1` y `pnpm test:e2e --workers=1 --reporter=line` | **77/77**, incluida la regresión de zoom nativo; suites sin PostgreSQL. | [Simulado posterior](phase7-polish-mocked.txt) |
| frontend · `pnpm exec playwright test --config playwright.real.config.ts --workers=1 --reporter=line` | **45/45**, cero omisiones. Edición 16, logo 9, lectura 2, perfil real 5, recuperación 5, estados 2, Identity 4, Terceros real 1 y matriz de contraste 1 con 18 comprobaciones. | [Real posterior](phase7-polish-real.txt) |
| raíz · `python specs/002-editar-perfil-empresa/evidence/build_phase7_review.py` | 42 capturas de aplicación y seis referencias; sin diferencias de anchura ni alturas inferiores al viewport previsto. Comparación visual con pendientes, no aprobación global de SC-005. | [Manifiesto](phase7-review-manifest.json), [UI/UX](ui-ux.md) |

Las credenciales permanecen fuera de esta evidencia. La [secuencia reproducible](phase7-commands.ps1) exige `TEST_DATABASE_URL` terminada en `_test`. Backend, cada fixture de navegador y los archivos que usan 4176/55433/53900 se ejecutaron secuencialmente y con un worker. La última repetición de `pnpm check` se hizo después de terminar backend.

### Persistencia, recuperación, acceso y mantenimiento

- **Migraciones nuevas y previas:** la suite real de [migraciones de perfil](../../../backend/tests/integration/company-profile-migrations.integration-spec.ts) acredita instalación vacía, evolución de empresas/roles anteriores, segunda ejecución sin duplicados, restricciones, rollback/reaplicación y rechazo atómico de referencias de logo duplicadas. La [persistencia inicial Identity](../../../backend/src/contexts/identity/tests/integration/initial-persistence.integration-spec.ts) revierte primero perfil y después Terceros: conserva 18 concesiones tras el primer `down`, cuatro tras el segundo y 22 al reaplicar; las cuentas permanecen y cada rol avanza cuatro revisiones en el ciclo completo.
- **Escritura y acceso directo:** [integración de actualización](../../../backend/src/contexts/organizations/tests/integration/company-profile-update.integration-spec.ts) y los contratos HTTP comprueban todos los campos, cambio equivalente, versión obsoleta, rollback, acceso directo a casos de uso, aislamiento por empresa y revocación mientras se espera el bloqueo.
- **Concurrencia y recuperación:** [conflicto HTTP](../../../backend/tests/e2e/company-profile-conflict.e2e-spec.ts) y dos cuentas reales obtienen un éxito y un 409 para la misma revisión; se conserva el identificador del cambio. La respuesta incierta no habilita otro PATCH; un GET fallido conserva la propuesta y un rechazo confirmado permite un reintento explícito.
- **Garage real y limpieza:** [integración de logos](../../../backend/src/contexts/organizations/tests/integration/company-logo-storage.integration-spec.ts) cubre preparación fallida, ambos desenlaces de COMMIT incierto, reservas liberadas, nueva transacción para comprobar referencias, retención de 24 horas, referencia vigente, limpieza concurrente y fallo de limpieza posterior al éxito. Se usan prefijos sintéticos por suite; no se borraron datos ni objetos de producción.
- **SC-003:** en todos los casos ejecutados de incorporación, corrección, eliminación de opcionales y logo, la segunda cuenta autorizada coincide con lo confirmado; NIT/dígito y referencia de imagen son coherentes, y B/«Mi perfil»/avatar permanecen intactos.
- **SC-004:** cero lecturas indebidas, cambios parciales o sobrescrituras sin revisión en los escenarios ejecutados de denegación, cambio de cuenta, pérdida de permisos, validación y concurrencia. El alcance de esta acreditación son las pruebas y fixtures descritas, no una garantía sobre escenarios no evaluados.

### Fallos observados, correcciones y límites

| Incidencia real | Tratamiento / resultado |
| --- | --- |
| Shim `pnpm` del PATH buscaba Node `24.x.x` inexistente. | Se priorizó `%APPDATA%/npm`, pnpm 11.20.0, sin cambiar dependencias ni lockfiles. |
| Exportación inicial sin `APP_ENV` del proceso. | Se preparó el ambiente local según el loader y se corrigió quickstart. |
| La base local ordinaria falló en `AddThirdPartyPermissions1798329600000`: `access_scope` no admite nulos. Organizations ya había aplicado sus dos migraciones antes del fallo de Identity. | **Resuelto localmente en la continuación:** default compatible con guardas, sin eliminar datos ni restricciones; migraciones y exportación ordinarias aprobadas. Se conserva el fallo como historial. `--all` no ofrece una transacción global entre contextos. |
| Primer lint: cinco errores de espaciado del test OpenAPI nuevo y dos del fixture de conflicto existente. | Corregidos; lint y formato globales finales aprobados. |
| Primera integración global: dos expectativas antiguas de concesiones/reversión. | Test actualizado para ambas migraciones; 171/171 finales. |
| Primer E2E HTTP global: nueve fallos de arranque por `organizations.profile_read` no registrado en el catálogo sustituido por el fixture. | Añadido `COMPANY_PROFILE_MESSAGES`; [fallo conservado](phase7-backend-before-catalog.txt), dirigido 9/9 y global 167/167 finales. |
| Configuración de navegador mezclaba suites sin/con base, origen 5173 no autorizado por el fixture y omisiones por `TEST_DATABASE_URL` ausente. | Configuraciones separadas; todos los archivos de perfil se seleccionan en la real, origen 4175, servidor 4176; 77 + 44 casos finales. |
| Aserción antigua de recuperación, dos GET fallidos simulados en vez de uno, selector «Ciudad» ambiguo con «Reaplicar Ciudad» y cierre de sesión de escritorio tras capturas móviles. | Correcciones del escenario/selector/viewport, sin cambiar la lógica de recuperación. [Primer intento](phase7-real-before-fixes.txt) y [selector ambiguo](phase7-real-before-exact-label.txt) conservados; 44/44 finales. |
| Terceros real se denegaba porque el harness había limitado su cuenta principal a permisos de perfil. | Restauradas las concesiones existentes para esa cuenta de regresión; roles de edición/consulta separados conservados. Regresión real de Terceros aprobada. |
| Dos avisos `role=alert` hacían ambiguo el selector de Terceros simulado. | Selector del aviso concreto de denegación; 77/77 finales. |
| Una repetición de `pnpm check` simultánea con la verificación backend tuvo un timeout de 5 s en `third-party-lifecycle.test.tsx`: 114 aprobadas / una fallida. | [Timeout conservado](phase7-frontend-check-timeout.txt). Repetición completa sin carga simultánea: 115/115; no se aumentó el timeout ni se cambió la prueba. Riesgo de latencia bajo carga observado. |
| G oscuro/móvil y contraste del avatar; evaluación humana ausente en el primer corte. | T072/SC-005 resueltos y acreditados en la continuación técnica; T073 y SC-001/SC-002 siguen abiertos. Se preservan las imágenes y advertencias anteriores. |

### Continuación técnica: cierre de T072 y compatibilidad local

- **Contraste:** `PanelSidebar` cambia solo `text-highlight` por el token existente `text-highlight-foreground`; mantiene el fondo y la primitiva del proveedor. El color anterior resuelto en claro daba 4,007:1; el actual da **5,649:1**. En oscuro ambos tokens coinciden y dan **7,176:1**. El [JSONL](phase7-avatar-contrast.jsonl) contiene 18 casos reales de navegador: cuenta, perfil empresarial y Terceros, tres tamaños y dos temas; fondo opaco, color calculado y axe del pie de navegación sin violaciones ni resultados incompletos. Son métricas técnicas, no participantes humanos. La [comparación](phase7-avatar-polish-comparison.png) y la [decisión visual](../../../frontend/docs/design-system/avatar-contrast.md) justifican la adaptación. Se retiró la exclusión general de `color-contrast` del test de logos: las nueve pruebas pasan con la auditoría completa.
- **G oscuro/móvil:** las capturas ahora esperan la clase efectiva de tema y el final de las transiciones finitas, y deshabilitan animaciones durante la captura. El fondo medido de G es `rgb(24, 24, 27)` en oscuro y blanco en claro. El panel se desplaza mediante su scroll interior hasta mostrar la región completa; las seis combinaciones comprueban que queda dentro del viewport y por encima del pie fijo. Tab/Espacio alternan la selección y el estado del botón sin enviar datos. El [manifiesto geométrico](phase7-g-captures.jsonl), los [originales anteriores](phase7-before-polish.json) y la [comparación antes/después](phase7-g-polish-comparison.png) acreditan la corrección de evidencia; no se presenta el antiguo fondo intermedio como una adaptación de diseño.
- **Validaciones:** dirigido de accesibilidad/recuperación **6/6**; configuración real completa **45/45**; simulada completa **77/77**; `pnpm check`, aplicación y Storybook aprobados. La primera repetición real detectó una aserción inmediata de foco al cerrar el diálogo de descarte: [fallo conservado](phase7-polish-before-focus-wait.txt). Se espera el retorno efectivo del foco y se comprueba su contención tras cada Tab mediante una aserción reintentable; no se suprimió la comprobación ni se aumentó su timeout.
- **Arranque de la nueva prueba:** el primer intento dirigido no llegó a ejecutar casos por `require is not defined in ES module scope`. Se añadió `createRequire(import.meta.url)` antes de resolver axe desde el addon existente; no se instalaron dependencias. Las ejecuciones dirigidas y completas posteriores son las que acreditan los resultados anteriores.
- **Base local:** se aplicó el [ajuste local con guardas](../../../backend/docs/operations/legacy-local-identity-scope.md). Añade únicamente el default `frontoffice` que la restricción heredada ya exige; conserva columna, NOT NULL, CHECK, clave foránea y filas. La comparación bidireccional de una copia temporal verificó cuatro concesiones intactas durante el ajuste. Después se aplicaron las migraciones existentes: **dos roles y un usuario conservados, cuatro concesiones personales conservadas, 22 concesiones totales**. [Antes](phase7-local-before.json), [ajuste](phase7-local-scope-repair.txt), [después](phase7-local-after.json). La [segunda migración](phase7-local-migrations-repeat.txt) devuelve listas vacías en los tres contextos; la [exportación local](phase7-local-openapi-export.txt) termina con salida 0 y los [contratos](phase7-polish-openapi-contract.txt) pasan 15/15. No se crearon migraciones de negocio nuevas ni se eliminaron datos.
- **Dependencia humana:** el usuario confirmó que no dispone de participantes. T073, SC-001 y SC-002 permanecen abiertos; no se convierten los 18 casos de contraste ni los e2e en una evaluación de uso.

### Conciliación final

Los resultados integrados de T070–T072 determinan el estado de estas referencias. Una prueba ejecutable o una marca histórica por sí sola no cierra una diferencia visual ni una evaluación con participantes.

| FR | Historia / recorrido | Evidencia trazable y límite |
| --- | --- | --- |
| FR-001 | US1 · A | [Lectura y ruta](../../../frontend/e2e/company-profile-read.spec.ts), recarga, enlace directo y capturas `phase7-a-*`. La captura de navegación no sustituye una medición de descubrimiento por participantes. |
| FR-002 | US1–US4 · B/G | [Acceso HTTP](../../../backend/tests/e2e/company-profile-read.e2e-spec.ts), [escritura](../../../backend/tests/e2e/company-profile-update.e2e-spec.ts), revocación bajo bloqueo y aislamiento de empresas. |
| FR-003 | US1 · A | [Estados](../../../frontend/e2e/company-profile-states.spec.ts), vacío confirmado y permiso de edición; seis capturas A. Carga/error se verifican por interacción, sin afirmar seis capturas de cada estado transitorio. |
| FR-004 | US2 · C | [Editor](../../../frontend/e2e/company-profile-edit.spec.ts), panel lateral, campos precargados, título, primer foco y acciones. |
| FR-005 | US2 · C | [Formulario](../../../frontend/src/modules/organizations/company-profile/model/company-profile-form.test.ts) y [HTTP](../../../backend/tests/e2e/company-profile-update.e2e-spec.ts): normalización, NIT, dígito, longitudes, opcionales y tipos. |
| FR-006 | US2 · C/E | Errores locales/remotos asociados al campo y primer foco en [edición](../../../frontend/e2e/company-profile-edit.spec.ts); propuesta conservada. |
| FR-007 | US2 · D | Cancelar, Escape, cierre, Atrás, navegación interna y retorno de foco en edición; no se descarta sin decisión explícita. |
| FR-008 | US2 · E | Doble envío bloqueado, cambio equivalente, confirmación y segunda cuenta en [persistencia real](../../../frontend/e2e/company-profile-real.spec.ts). |
| FR-009 | US4 · G | [Recuperación](../../../frontend/e2e/company-profile-recovery.spec.ts): `not_applied`, respuesta ambigua, GET fallido y ausencia de reenvío automático. |
| FR-010 | US4 · G | [Conflicto HTTP](../../../backend/tests/e2e/company-profile-conflict.e2e-spec.ts), dos editores reales, comparación por campo y selección explícita. |
| FR-011 | US1–US4 · A–G | [Matriz visual](ui-ux.md), teclado, foco, contenido largo, ancho y dos temas; G estabilizado, comparación móvil visible y contraste medido. Acreditado en los recorridos ejecutados; advertencia histórica preservada con su resolución. |
| FR-012 | US1/US3 · B/F | [Logo privado](../../../backend/tests/e2e/company-logo-read.e2e-spec.ts), autorización directa, revisión y representación proporcionada con descripción accesible. |
| FR-013 | US3 · F | [Límites HTTP](../../../backend/tests/e2e/company-profile-logo.e2e-spec.ts) y [selector](../../../frontend/e2e/company-profile-logo.spec.ts): JPEG/PNG, contenido real, 2 MiB, 16 MPx y descarte del archivo inválido. |
| FR-014 | US2–US4 · D–G | [Storage real](../../../backend/src/contexts/organizations/tests/integration/company-logo-storage.integration-spec.ts), PATCH conjunto, deshacer, compensación, limpieza y avatar personal intacto. |

| Alcance | Estado | Evidencia o pendiente |
| --- | --- | --- |
| US1 / FR-001–FR-003, FR-011–FR-012 | Funcional y visual aprobados en el alcance ejecutado | Lectura, estados, permisos, API/imagen privada y matriz A/B. Descubrimiento y comprensión por participantes pendientes. |
| US2 / FR-004–FR-008, FR-011, FR-014 | Funcional y visual aprobados en el alcance ejecutado | Edición real 16/16, segunda cuenta, C–E y OpenAPI. SC-001/SC-002 dependen de participantes. |
| US3 / FR-002, FR-011–FR-014 | Funcional y visual aprobados en el alcance ejecutado | Logo 9/9 sin excepción de contraste, Garage real, límites, compensación y D–F; avatar personal intacto. |
| US4 / FR-002, FR-009–FR-011, FR-014 | Funcional y visual aprobados en el alcance ejecutado | Conflicto HTTP, dos editores reales, recuperación 5/5 y seis capturas G estables con comparación visible y teclado. |
| SC-001 | Abierto | Falta evaluación con diez participantes |
| SC-002 | Abierto | Falta evaluación con diez participantes |
| SC-003 | Aprobado en los escenarios ejecutados | `verify:all` final, Garage real y segunda cuenta del navegador: coincidencia en todas las comprobaciones aplicables; aislamiento y perfil personal conservados. |
| SC-004 | Aprobado en los escenarios ejecutados | Contratos directos/HTTP, bloqueos, revocación, concurrencia y recuperación; cero incidentes observados en las comprobaciones descritas. |
| SC-005 | Aprobado en el alcance ejecutado | A–G en seis combinaciones; contraste corregido y medido, G oscuro estable y comparación móvil completa, teclado/foco/scroll acreditados. Evidencia antes/después y consumidores compartidos revisados. |

No se marca T073 ni SC-001/SC-002 como aprobados sin participantes. **Incidente de integridad resuelto:** una lectura completa mediante `Get-Content -Raw` devolvió el aviso del hook local y ese texto se escribió accidentalmente en `tasks.md`; la reconstrucción posterior desde 56 tareas tampoco conservaba la correspondencia original. Con la excepción explícita autorizada por el usuario se consultaron únicamente registros públicos de herramientas pertinentes a la recuperación. Allí se localizó una copia previa real, `company-profile-phase5-tasks-baseline.md`, de 37 305 bytes y 74 tareas. Se restauró esa copia, no una lista generada. La [fuente conservada](tasks-recovery-source.md) y [los hashes](tasks-recovery.json) permiten comparar todos los bytes excepto el carácter de cada casilla. T001–T066 mantienen `[X]` según la instrucción del usuario; Phase 7 se marca únicamente con los resultados actuales. No se hicieron commits.
