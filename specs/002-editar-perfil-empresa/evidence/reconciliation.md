# Reconciliación de Perfil empresa · 28 de diciembre de 2026

[Tablero vigente de 74 tareas](../tasks.md) · [Copia íntegra de las 56 marcas anteriores](tasks-legacy-056.md) · [Verificaciones anteriores](verification.md) · [Evidencia visual anterior](ui-ux.md)

## Cómo leer el estado

La copia previa termina en T056, usa dos encabezados de fase 3 y tiene las 56 casillas marcadas. El archivo figuraba como no rastreado en el repositorio raíz. No se encontró una versión de 74 tareas en el historial Git consultado para esa ruta. Se reconstruyeron números, fases y responsabilidades a partir del plan de ejecución de esta conversación y de los artefactos locales. No es una restauración literal del texto anterior.

SHA-256 del archivo de 56 tareas y su copia histórica: `1DEC43E133125D2138B60D84CA27B5C0996252FC24F0133B42320C717D96A70F`.

Una casilla abierta puede contener una implementación sustancial. Se conserva cerrada una tarea cuando hay evidencia del alcance completo de esa unidad. Las suites integradas, pruebas con usuarios y conformidad visual se contabilizan aparte. Los resultados siguientes describen el corte de la reconciliación, no se actualizan automáticamente.

| Fase | Cerradas | Abiertas | Alcance encontrado |
|---|---:|---:|---|
| 1 | 1 | 3 | ADR presente. Falta consolidar el acuerdo del NIT y la referencia previa. |
| 2 | 6 | 10 | Sesión, concesiones, cálculo compartido, migración de Identity y funciones de prueba presentes. |
| 3 | 2 | 11 | Lector privado y proveedor de imágenes presentes. Hay una pantalla operativa y casos de lectura parciales. |
| 4 | 0 | 15 | Existen escritura, validación, formulario, descarte, pruebas unitarias y un recorrido de edición. Falta cubrir el alcance completo de cada tarea. |
| 5 | 0 | 12 | Existen carga, reemplazo, eliminación y vista previa. Faltan garantías de compensación, mantenimiento, escenarios reales y evidencia completa. |
| 6 | 0 | 10 | Hay avisos y botones de recuperación. Falta el ciclo de comprobación y revisión campo a campo. |
| 7 | 0 | 8 | Hay resultados parciales de comprobaciones. Falta el cierre integral. |
| **Total** | **9** | **65** | **74 unidades del alcance recuperado. No equivale al porcentaje de implementación.** |

## Correspondencia de identificadores

En esta tabla, **H** significa la línea T del [archivo histórico](tasks-legacy-056.md). Por ejemplo H052 corresponde a la antigua T052. Fuera de este documento usar los identificadores del [tablero vigente](../tasks.md). Mantener las referencias del historial tal como se registraron.

| Historial | Tareas vigentes | Qué se conserva o amplía |
|---|---|---|
| H001–H004 | T001–T004, mismas posiciones | Decisiones y punto de partida documental. |
| H005–H016 | T005–T016, mismas posiciones | Sesiones, permisos, roles, migraciones, agregado, composición y escenarios sintéticos. |
| H017–H029 | T017–T029, mismas posiciones | Lectura HTTP y pantalla. Las pruebas de rutas existentes no acreditan toda la matriz. |
| H030–H031 | T014, T031, T034 | Normalización, restauración y transición de empresa. |
| H032–H034 | T032, T036, T048 | Puerto, bloqueo, versión, ausencia de cambios efectivos y referencia. |
| H035 | T012, T037 | Autorización antes de escribir y dentro del bloqueo. |
| H036 | T046, T048, T050, T051 | Preparación y compensación, ampliadas con limpieza y recuperación de confirmación incierta. |
| H037–H039 | T025, T030, T038, T045, T052 | PATCH, catálogo, integración y casos de error. |
| H040–H041 | T023, T039, T049 | Contratos, transporte protegido y carga multipart. |
| H042 | T032, T037, T046, T050, T057 | Pruebas de acceso y compensación, con validación de fallos reales pendiente. |
| H043–H044 | T070, T071 | Comprobaciones parciales de backend y frontend. |
| H045–H046 | T039, T040, T042 | Estado del editor, mutación y panel. |
| H047–H048 | T035, T040 | Validación y vista previa del dígito. |
| H049 | T047, T049, T053, T054 | Selección, vista previa, deshacer y guardado combinado. |
| H050 | T033, T041 | Descarte y navegación. |
| H051 | T036, T039, T042, T054 | Control de cambios, envíos y confirmación. |
| H052 | T057–T065 | Respuesta perdida, recuperación y conflictos de dos personas. |
| H053 | T026, T042, T059, T062 | Cambio de cuenta y retirada de acceso. |
| H054 | T035, T043 | Pruebas de reglas existentes y ampliación del editor. |
| H055 | T044, T056, T066, T072 | Capturas y recorridos parciales C–G. |
| H056 | T071 | Tipos, lint y Vitest de la edición. |

## Evidencia que determina las tareas abiertas

Las rutas son relativas a la raíz. Los números de línea corresponden al código encontrado el día de la revisión. Las diferencias indican puntos concretos para continuar sin rehacer lo que ya existe.

| Tema | Evidencia | Siguiente verificación |
|---|---|---|
| Documentación y pruebas de migración | `backend/src/contexts/organizations/docs/README.md` L3–15 mantiene la descripción previa de ausencia de HTTP. `backend/tests/integration/company-profile-migrations.integration-spec.ts` L5–40 inspecciona nombres y SQL. La suite de persistencia de Organizations ya cubre base real. | T002, T006 y T067. Completar la evolución real con permisos y datos anteriores. |
| Persistencia | `backend/src/contexts/organizations/infrastructure/persistence/migrations/1798416000001-AddCompanyProfile.ts` L8–14 crea verification_digit y un índice ordinario. `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/typeorm/company-profile-reader.adapter.ts` L22 lee el dígito almacenado. El [modelo](../data-model.md) lo deriva y exige referencia de logo exclusiva. | T011, T014, T015, T034. Alinear lectores, escritor, fixtures y esquema sin editar migraciones ya aplicadas. |
| Acceso de escritura | `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/identity/company-profile-access.adapter.ts` L24–29 separa lectura y edición. `backend/src/contexts/organizations/modules/organizations/application/use-cases/update-company-profile.use-case.ts` L93 y L122–123 invoca assertUpdate dos veces antes del escritor. `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/out/typeorm/company-profile-writer.adapter.ts` L35–48 toma el bloqueo después. | T012, T032, T036, T037. Probar solo edición y revocación mientras se espera el bloqueo. |
| HTTP y revisión del logo | `backend/src/contexts/organizations/modules/organizations/application/use-cases/get-company-logo.use-case.ts` L27–48 adopta la revisión nueva en vez de señalar conflicto. `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile-errors.mapper.ts` L12–40 agrupa ausencias y devuelve códigos distintos del contrato. `backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile.controller.ts` L107 acepta también JSON. | T017, T018, T020, T024, T025, T030, T038 y T052. Validar cada respuesta con HTTP real. |
| Navegación y sesión | `frontend/src/pages/area-navigation.tsx` L33–46 y `frontend/src/pages/settings/company-profile-page.tsx` L6 usan «Empresa». `frontend/src/modules/organizations/company-profile/hooks/use-company-profile.ts` L9–30 habilita por empresa y la clave del logo omite cuenta y generación. | T019, T026–T029. Verificar «Configuraciones → Perfil empresa», permisos y respuestas tardías. |
| Editor | `frontend/src/modules/organizations/company-profile/components/company-profile-view.tsx` concentra formulario, mutación, diálogo y selección de archivo. L161–162 toma la versión de la consulta actual y genera un identificador al enviar. El borrador puede coexistir con una revisión diferente. | T035, T039–T042. Mantener base inmutable, proteger navegación interna y comprobar que una recarga de datos no permite sobrescritura. |
| Logo y compensación | `backend/src/contexts/organizations/modules/organizations/application/use-cases/update-company-profile.use-case.ts` L123–138 quita el objeto preparado ante una excepción, sin verificar la referencia tras confirmación incierta. No se identificó el barrido de logos previsto. | T046, T048, T050 y T051. Probar pérdida de confirmación tras persistir y conservar el archivo cuando no se compruebe su estado. |
| Recuperación | `frontend/src/modules/organizations/company-profile/components/company-profile-view.tsx` L194–210 y L596–617 distingue algunos errores y ofrece recargar. Limpia el estado de comprobación antes de resolver la consulta. `frontend/e2e/company-profile-edit.spec.ts` L125–145 verifica que aparece la acción. | T057–T066. Verificar correlación, fallo del segundo GET, comparación y reaplicación explícita. |
| Evidencia visual | [Matriz histórica](ui-ux.md) L9–15 y L19 en adelante mezcla estados de distintos momentos. La fila F usa referencias ajenas a la edición del logo y G figura como tema y contenido. Existen diez PNG, con ejemplos en tres tamaños. | T003, T029, T044, T056, T066 y T072. F corresponde a logo y G a recuperación según [UI/UX](../ui-ux.md). Comparar con Kivo sin atribuir a una captura todos los temas o tamaños. |

## Comprobaciones ejecutadas en esta revisión

- En `backend/`, `node --experimental-vm-modules node_modules/jest/bin/jest.js --selectProjects unit architecture --runInBand --no-cache --testPathPatterns="(company-profile|company-logo|organization.entity|access-policy|nit-check-digit|identification.vo)"`. Pasaron 8 suites y 29 pruebas.
- En `frontend/`, `node node_modules/vitest/vitest.mjs run --no-cache src/modules/identity/session/model/contracts.test.ts src/modules/identity/session/state/session-controller.test.ts src/modules/organizations/company-profile/components/company-profile-view.test.tsx`. Pasaron 3 archivos y 23 pruebas.
- La revisión fue documental y de código con pruebas dirigidas. Las ejecuciones anteriores de Playwright se conservan como [antecedentes](verification.md). No se repitieron migraciones, pruebas de integración, e2e, compilaciones, comparación visual ni estudios con usuarios durante esta reconciliación.
