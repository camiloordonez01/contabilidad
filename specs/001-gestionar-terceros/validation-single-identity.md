# Validación de implementación: documento único

Fecha: 2026-12-26. **Implementación completada: 51/51 tareas.** Node 24.18.1. Este informe sustituye las conclusiones de las revisiones de varios documentos para el alcance actual.

## Resultado

Cada tercero tiene un único documento vigente, compartido por todas sus clasificaciones. Alta, consulta, reemplazo, estado, asignaciones, importación y exportación usan el contrato singular. El reemplazo retira la fila anterior y añade una entrada append-only con actor, fecha y valores anteriores/resultantes, en la misma transacción. La unicidad también protege terceros deshabilitados y las claves retiradas pueden reutilizarse sin transferir historial.

Se registró la migración `1800000000004`, se probó sobre datos heredados reales y se bloquearon elecciones de documentos ajenos/retirados o sin actor. La resolución conserva los documentos retirados para auditoría y normaliza el documento único heredado. PostgreSQL exige documento y clasificación también en deshabilitados; se ejecutan las comprobaciones diferidas antes de crear el índice único.

La plantilla y la exportación contienen solo Contactos. El informe de errores contiene Contactos corregible y Errores, según FR-022. El parser rechaza documentos adicionales, hojas desconocidas y exceso de filas. Se conserva el worker, sus leases, autorización por fila, idempotencia y recuperación.

## Prerrequisitos y gobierno

| Gate                         | Resultado                                                                              |
| ---------------------------- | -------------------------------------------------------------------------------------- |
| Prerrequisitos Spec Kit      | FEATURE_DIR resuelto, tasks/plan/modelo/contratos disponibles                          |
| Checklist requirements.md    | 16/16 marcados; sin modificar marcadores de revisión                                   |
| Constitución y guías de área | Aplicadas: arquitectura, contrato HTTP, autorización, transacciones, UI/UX y evidencia |
| Ignorados del proyecto       | Git, Docker, Prettier y ESLint verificados según tecnologías presentes                 |
| Hooks antes/después          | `.specify/extensions.yml` no existe; no hay hooks que despachar                        |

## Matriz ejecutada

Se usaron los entrypoints locales de Node cuando el shim de pnpm no encontraba el runtime instalado. Son los mismos ejecutables configurados en los scripts del proyecto; no se instalaron versiones nuevas para sortear checks.

| Validación                                       | Resultado final                                                                  | Evidencia                                                                                                                    |
| ------------------------------------------------ | -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Backend tipos, ESLint, formato                   | PASS                                                                             | [checks](evidence/single-identity/logs/backend-checks.ndjson)                                                                |
| Backend unitarias + arquitectura                 | 351 aprobadas / 44 suites                                                        | [JSON](evidence/single-identity/logs/backend-unit-architecture.json)                                                         |
| Integración PostgreSQL/Garage                    | 136 aprobadas / 20 suites                                                        | [JSON](evidence/single-identity/logs/backend-integration.json), [log](evidence/single-identity/logs/backend-integration.txt) |
| HTTP e2e y OpenAPI                               | 134 aprobadas / 12 suites                                                        | [JSON](evidence/single-identity/logs/backend-e2e.json)                                                                       |
| Backend build + herramientas compiladas          | PASS                                                                             | [app](evidence/single-identity/logs/backend-build.txt), [tools](evidence/single-identity/logs/backend-build-tools.txt)       |
| Frontend tipos, ESLint, formato y enlaces        | PASS                                                                             | [checks](evidence/single-identity/logs/frontend-checks.ndjson), [enlaces](evidence/single-identity/logs/frontend-docs.txt)   |
| Frontend Vitest                                  | 54 aprobadas / 12 archivos                                                       | [log](evidence/single-identity/logs/frontend-unit.txt)                                                                       |
| Frontend aplicación y Storybook                  | PASS                                                                             | [Vite](evidence/single-identity/logs/frontend-build.txt), [Storybook](evidence/single-identity/logs/frontend-storybook.txt)  |
| Playwright matriz general                        | 41 aprobadas; 5 omitidas por requisitos explícitos de entorno, ejecutadas aparte | [log](evidence/single-identity/logs/frontend-browser.txt)                                                                    |
| Playwright backend real                          | 5 aprobadas: identidad y ciclo de vida de terceros                               | [log](evidence/single-identity/logs/frontend-browser-real.txt)                                                               |
| Zoom nativo 200 %                                | 1 aprobada, Chromium completo con perfil aislado                                 | [log](evidence/single-identity/logs/frontend-browser-native-zoom.txt)                                                        |
| Revisión tras corregir ancho de nombre en tablet | 12 aprobadas; escritorio/tablet/móvil × claro/oscuro                             | [log](evidence/single-identity/logs/frontend-browser-layout-final.txt)                                                       |

Los cinco casos omitidos en la matriz general corresponden a cuatro pruebas de identidad real y zoom nativo. Se ejecutaron con su configuración requerida; además se añadió un recorrido de terceros contra el backend real. La revalidación de layout vuelve a ejecutar casos existentes y no se suma como cobertura única adicional. Storybook conserva la advertencia de tamaño de chunks; el build termina correctamente.

## Escenarios acreditados

- Alta natural sin apellidos y jurídica, NIT/DV, clasificaciones acumulables, payload singular, 422 heredado y duplicados por empresa, incluso deshabilitados.
- Consulta por texto/documento normalizado, clasificación, categoría, etiqueta, tipo y estado; paginación estable y aislamiento entre empresas.
- Reemplazo, retiro histórico, reutilización de clave, rollback ante conflicto, carrera de unicidad, versión obsoleta, permisos actuales y sesión revocada. El navegador real crea, recarga, reemplaza, consulta historial y deshabilita.
- Asignaciones de categoría/etiquetas sin modificar filas de identidad ni historial. Árbol profundo, movimiento y cascada; vista responsive y asociaciones deshabilitadas conservadas.
- Migración de varias identidades: bloqueo previo, resolución explícita, actor y valores retirados, historial inmutable, índice único y protección de deshabilitados.
- Seis filas: tres altas válidas, dos filas con documento duplicado y una con correo inválido; cero altas antes de confirmar y ninguna por repetición.
- 5.000 filas: recepción HTTP antes del parser, una ejecución entre dos workers, revisión sin altas prematuras y 5.000 altas únicas después de confirmar; repetición sin duplicados. 5.001 se rechazan íntegramente. Hoja heredada rechazada sin altas.
- Cien filas: 80 válidas/20 rechazadas, informe por fila, tres altas antes del fallo técnico, intento inicial más tres reintentos, reanudación de 77 pendientes, permiso revocado sin reintentos de datos/autorización.
- Exportación paginada completa con documento único, ceros iniciales, estado, categorías y etiquetas; sin archivo para selección vacía y sin entrega tras pérdida de permiso.

La primera medición de rendimiento, con suites de navegador en paralelo, falló con p95 de 618,8 ms. Se conserva en [ejecución con contención](evidence/single-identity/logs/backend-integration-contention.txt). La ejecución final secuencial cumple la aserción p95 <500 ms sobre 1.000 contactos y pasa las 136 pruebas; el umbral no se cambió.

## Revisión UI/UX

Se registraron 130 capturas con metadata; ninguna presenta overflow global según la comprobación del navegador. Ver [matriz visual](evidence/single-identity/README.md), [galería](evidence/single-identity/gallery.html), [tablero de revisión](evidence/single-identity/visual-review-board.jpg) y [manifest](evidence/single-identity/captures.json).

Se revisaron superficies Kivo, tipografía/tokens, controles, títulos, densidad, documento singular y separación de clasificaciones en los seis pares de viewport/tema. La revisión detectó la compresión excesiva del nombre en tablet: se corrigió con ancho mínimo legible y desplazamiento local de tabla, y se añadieron aserciones de ancho. Se verificaron teclado/foco, cancelación, borrador, conflicto, errores, páginas recuperables, nombres/rutas largos, zoom y estado de importación tras perder la respuesta de confirmación. Se compararon directorio, categorías y etiquetas en el propietario compartido y su story. No se atribuye esta composición propia a código premium del proveedor.

## Límites y operación

Se usaron bases aisladas con sufijo `_test` y Garage de pruebas; no se desplegó la aplicación ni se migró la base de uso habitual. La migración operativa requiere decisiones explícitas del administrador sobre fichas heredadas; su preparación está en [quickstart](quickstart.md).

Los estudios con 10 administradores de SC-001/SC-002 no se realizaron. Las pruebas acreditan recorridos y rendimiento técnico; no miden porcentajes de éxito de participantes humanos. Se conservaron los cambios preexistentes del usuario y no se creó commit.

## Cierre final

`git diff --check`: PASS. Se verificaron 67 enlaces locales de los artefactos vigentes, sin enlaces rotos. Los hooks previos y posteriores no aplican porque no existe `.specify/extensions.yml`. Se retiraron los scripts y logs temporales de trabajo; los resultados definitivos permanecen en la evidencia. Se detuvo únicamente Garage de pruebas, iniciado para esta validación; PostgreSQL y Garage de uso habitual se conservaron.
