# Validación T047–T051

> Registro histórico. Los resultados vigentes del cambio a documento único se documentan en [validación actual](validation-single-identity.md); este archivo no acredita el cierre de las tareas actuales.


Fecha: 2026-12-22. Alcance ejecutado: exclusivamente T047–T051. Las cinco tareas están terminadas y marcadas en `tasks.md`.

## Cambios verificados

- **T047:** exportación desacoplada de infraestructura mediante `ThirdPartiesExportPort`, token de composición y regresión de arquitectura. Domain, application y contracts pasan las comprobaciones de dependencias y módulos públicos.
- **T048:** [OpenAPI generado](../../backend/artifacts/openapi.json) desde Nest con 24 operaciones de terceros. Incluye autenticación bearer, errores, envolturas, respuestas Excel, multipart, versiones y paginación. Las pruebas contrastan el artefacto con los controladores y sus esquemas actuales.
- **T049:** pruebas con PostgreSQL real para búsquedas HTTP sobre 1.000 contactos y validación asíncrona de 5.000 filas. Transporte binario y actor aislados; parser, reglas, repositorios, referencias de almacenamiento, cola y worker reales.
- **T050:** [manual operativo](../../backend/src/contexts/third-parties/docs/README.md) y documentación de infraestructura actualizados: migraciones, worker embebido, leases, recuperación, reanudación y almacenamiento privado.
- **T051:** comandos de `quickstart.md` ejecutados con PostgreSQL y Garage de pruebas. Escenarios de fichas cubiertos por e2e; recepción, revisión, errores, confirmación, reintentos, reanudación y permisos comprobados mediante integración automatizada.

## Resultados finales

### Ejecución de esta implementación (2026-12-26)

- `backend: tsc --noEmit`: PASS.
- `frontend: tsc -b`: PASS.
- Backend unitarias focalizadas (contact-values + migración 1800000000004): PASS, 19 pruebas.
- Frontend API focalizado: PASS, 8 pruebas.
- La suite backend completa conserva pruebas históricas que esperan la hoja `Identificaciones adicionales` y múltiples documentos; esas expectativas entran en conflicto con el contrato singular y quedan pendientes de migración.
- No se ejecutaron PostgreSQL, worker completo ni Playwright en este entorno.

| Validación | Resultado |
| --- | --- |
| `backend: npm run verify` | PASS: tipos, lint, formato, 301 unitarias, 42 de arquitectura y build |
| `backend: npm run test:integration` | PASS: 18 suites, 130 pruebas |
| `backend: npm run test:e2e` | PASS: 12 suites, 134 pruebas |
| `frontend: npm run test` | PASS: 9 archivos, 44 pruebas |
| `frontend: npm run test:e2e` | PASS: 17 pruebas, incluidas las de backend real |
| `frontend: npm run lint` | PASS |
| `frontend: npm run build` | PASS |
| `backend: npm run migration:run -- --all` | PASS sobre la base de pruebas |
| `backend: npm run openapi:export` | PASS; JSON generado y formateado |
| Enlaces relativos de documentación y `git diff --check` | PASS |

El directorio verifica p95 HTTP menor de 500 ms con 60 muestras, búsquedas por nombres y documentos, paginación y clasificación. La carga de 5.000 filas devuelve `202` antes de invocar el parser; la revisión termina con 5.000 válidas, sin altas prematuras. Dos workers concurrentes producen una única ejecución.

El escenario de 100 contactos produce 80 válidos y 20 rechazados, incluido un documento adicional duplicado. Se descarga el reporte Excel. Tras confirmar, un fallo técnico deja tres altas persistidas; se agotan el intento inicial y tres reintentos. La reanudación crea exclusivamente los 77 pendientes. Repetir la confirmación no duplica fichas. Revocar permisos detiene las altas sin reintentos automáticos.

## Correcciones de integración

1. La columna UUID de `background_job.auth_context_ref` rechazaba la referencia `companyId/importId`. La migración `1800000000002-JobAuthorizationReference` la convierte a texto y conserva las filas existentes. Su reversión requiere que no existan referencias compuestas, según el manual operativo.
2. La comparación de referencias mediante `JSON.stringify` rechazaba referencias equivalentes al recuperar JSONB. Ahora compara categoría y conjunto de etiquetas por sus valores.
3. Las fixtures de la aplicación completa ahora migran terceros, incluyen su catálogo de mensajes y conceden los permisos de prueba del esquema. Las pruebas de rollback recorren todas las migraciones registradas y verifican el presupuesto de reanudación manual.
4. Playwright inicia Vite con npm y la URL del arnés; el origen CORS coincide con el puerto del frontend. Las pruebas que comparten el arnés y sus sesiones se ejecutan en serie.

Las bases temporales usan exclusivamente `TEST_DATABASE_URL` con sufijo `_test`. No se ejecutaron migraciones sobre una base de producción. No existe `.specify/extensions.yml`; no había hooks previos ni posteriores que despachar.

La ejecución se detuvo al completar T051.
