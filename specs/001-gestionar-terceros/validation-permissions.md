# Validación de permisos explícitos — 2026-12-27

Implementación de la [matriz de permisos](permissions.md), FR-001/FR-021 y tareas T052–T057. Se agregan siete concesiones explícitas a `admin` y `super-admin`, con autorización por operación en aplicación y capacidades equivalentes en frontend.

## Resultados

| Verificación                                                                     | Resultado                     |
| -------------------------------------------------------------------------------- | ----------------------------- |
| Backend: tipos, lint, formato y build                                            | Pasa                          |
| Backend: unitarias                                                               | 41 suites; 326 pruebas pasan  |
| Backend: arquitectura                                                            | 4 suites; 41 pruebas pasan    |
| Backend: integración PostgreSQL                                                  | 20 suites; 137 pruebas pasan  |
| Backend: HTTP/e2e                                                                | 12 suites; 142 pruebas pasan  |
| Frontend: tipos, lint, formato, documentación y build                            | Pasa                          |
| Frontend: unitarias                                                              | 14 archivos; 61 pruebas pasan |
| Navegador: permisos explícitos                                                   | 10 escenarios pasan           |
| Navegador: regresión de ciclo de vida, taxonomía, documento único y recuperación | 8 escenarios pasan            |
| Coherencia de artefactos de terceros                                             | 1 prueba pasa                 |

Backend ejecutó la matriz de `verify:all` mediante sus scripts de verificación, integración y e2e. Las suites de base de datos se ejecutaron secuencialmente con `TEST_DATABASE_URL` apuntando a PostgreSQL aislado `_test`; el almacenamiento de pruebas también estuvo disponible. La prueba de rendimiento e importación no compartió ejecución con navegador.

Frontend ejecutó `format:check`, `lint`, `typecheck`, `test`, `check:docs` y `build` con `npm run`. El ejecutable local de pnpm pedía una versión no resoluble `24.x.x`; se utilizó Node 24.18.1 instalado y los mismos scripts, sin cambiar configuración ni dependencias.

## Cobertura de autorización y migración

- Lectura y concesión específica obligatorias para las siete operaciones; ni `admin` ni `super-admin` eluden la comprobación.
- Catálogo de identidad ampliado sin volver implícitos los permisos de terceros ni eliminar las invariantes de perfil.
- Migración desde esquema inicial, concesiones de ambos roles, revisiones, reversión/reaplicación sin perder cuentas o permisos de perfil y paridad de metadata ORM/SQL.
- Un mismo JWT observa concesiones y revocaciones vigentes; el acceso de otra empresa se deniega. Operaciones sobre identificadores inexistentes se deniegan por permiso antes de resolver el recurso.
- Edición, estado, asignaciones, categorías, etiquetas, eliminación de categorías y confirmación de importación comprueban su concesión específica en HTTP real.
- Exportación autorizada de una selección vacía conserva su error de negocio 422; sin permiso devuelve 403.
- Importación completa con solo lectura e importación, sin alta/edición manual. Se conserva idempotencia, recuperación y detención de nuevas escrituras al revocar autorización.
- UI con acceso completo, lectura y permisos parciales; URLs directas protegidas, limpieza al perder lectura y actualización después de un rechazo de escritura sin bloquear consultas autorizadas.

## Evidencia visual y de interacción

Las [24 capturas y su registro](evidence/permissions/README.md) comparan acceso completo y lectura, ficha y taxonomía, en 1440/768/390 px y temas claro/oscuro. Se probaron foco del buscador, navegación, visibilidad de controles y ausencia de desbordamiento. La revisión visual directa cubrió el directorio de escritorio claro y la taxonomía móvil oscura; el registro distingue capturas disponibles y comprobaciones automáticas de una auditoría completa de accesibilidad.

No se modificaron primitivas, tokens ni bloques compartidos; no fue necesario construir Storybook. Se reutilizaron las composiciones y controles existentes.

## Activación y límites

No se aplicaron migraciones a la base habitual ni se desplegó la aplicación. Para activar las concesiones, publicar frontend compatible, recargar clientes abiertos, detener backend antiguo, aplicar las migraciones y arrancar el backend actualizado. Desde el backend compilado: `npm run migration:run:compiled -- --all`. La actualización requiere coordinación porque el frontend y el backend antiguos solo reconocen permisos de perfil. La reversión debe coordinar base, backend y frontend.

No se agregan roles, editor de concesiones, protocolos nuevos ni cambios a rutas o DTOs. `/me/access` conserva su estructura y devuelve el catálogo ampliado.
