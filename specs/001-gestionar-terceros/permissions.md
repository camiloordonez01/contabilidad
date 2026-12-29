# Permisos explícitos de terceros

Decisión del 2026-12-27; amplía FR-001 y FR-021. Ambos roles existentes reciben las siete concesiones mediante una migración adicional de identidad. No se agregan roles ni pantallas para administrar concesiones.

| Permiso                         | Recorridos                                                                               |
| ------------------------------- | ---------------------------------------------------------------------------------------- |
| `third-parties.read`            | Directorio, ficha, historial y consulta de categorías/etiquetas                          |
| `third-parties.create`          | Alta manual                                                                              |
| `third-parties.update`          | Edición manual y asignaciones de la ficha                                                |
| `third-parties.status.update`   | Activación e inactivación                                                                |
| `third-parties.taxonomy.manage` | Crear, modificar y eliminar elementos de taxonomía                                       |
| `third-parties.import`          | Plantilla, carga, revisión, confirmación, cancelación, reanudación y descarga de errores |
| `third-parties.export`          | Exportación del directorio                                                               |

Lectura es un prerrequisito para cualquier operación. Importar autoriza el flujo completo sin requerir creación, edición o exportación manual. El worker revalida concesiones antes del procesamiento y de cada fila, conserva la autorización del actor autenticado y no admite indicadores para omitirla. La preparación interna no escribe; el importador conserva sus transacciones atómicas e idempotencia.

## Interfaz

Sin lectura, la navegación se oculta, la URL directa muestra acceso denegado y no se consultan datos del contexto. Con lectura se mantienen consulta, filtros, detalle, historial y taxonomía. Cada acción adicional se oculta si falta su permiso; las asignaciones se presentan como texto cuando no puede editarse la ficha. Las URLs directas de alta, edición e importación se normalizan hacia una vista autorizada y muestran una explicación en español.

Un rechazo de una acción actualiza el acceso efectivo y cierra el panel que haya perdido autorización, conservando el directorio si sigue permitida su lectura. Perder lectura o cambiar de empresa limpia las consultas del contexto. Se reutilizan los componentes, tokens y composiciones existentes; la evidencia compara acceso completo y lectura en el mismo tamaño y tema.

## Migración y compatibilidad

Se mantienen rutas, DTOs, códigos y envolturas HTTP. `/me/access` conserva su estructura y admite los siete códigos adicionales. La migración de identidad amplía el constraint, concede permisos a ambos roles e incrementa sus revisiones; su reversión elimina las nuevas concesiones, restaura el constraint anterior y conserva cuentas y permisos de perfil.

Orden de despliegue: frontend compatible con el catálogo ampliado; detener backend antiguo; ejecutar `npm run migration:run:compiled -- --all` desde backend; arrancar backend nuevo; verificar acceso efectivo y operaciones de ambos roles. Revertir coordinadamente migración y backend si es necesario.

## Trazabilidad de verificación

- Backend: `third-party-access.adapter.spec.ts`, `access-policy.spec.ts`, `initial-persistence.integration-spec.ts`, `identity-access.e2e-spec.ts` y `third-parties-performance.integration-spec.ts`.
- Frontend: `permissions.test.ts`, `contracts.test.ts`, pruebas de detalle y taxonomía, y `e2e/third-parties-permissions.spec.ts`.
- Comprobación visual: escritorio 1440 px, tableta 768 px y móvil 390 px, en claro/oscuro, con foco y ausencia de desbordamiento. Evidencia y resultados en [validación de permisos](validation-permissions.md).
