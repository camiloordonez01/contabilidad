# Contrato HTTP propuesto · Perfil empresa

[Plan](../plan.md) · [Modelo](../data-model.md) · [Convenciones HTTP](../../../backend/docs/http.md)

## Superficie y permisos

Base `/api/v1/companies/{companyId}/profile`. Identificador UUID obligatorio. Usar la sesión Bearer existente. Comparar el identificador con la empresa efectiva del actor antes de consultar el recurso. Rechazar una empresa ajena con la misma respuesta exista o no. Los nombres de permisos completos son `organizations.profile.read` y `organizations.profile.update`.

| Operación | Permiso | Éxito | Cobertura |
|---|---|---|---|
| GET de la base | read | 200, ficha completa | US1, US4 · FR-001–FR-003, FR-009–FR-010 |
| PATCH de la base | read y update | 200, ficha confirmada | US2–US4 · FR-004–FR-010, FR-013–FR-014 |
| GET de `/logo?version=7` bajo la base | read | 200, bytes JPEG | US1, US3 · FR-002, FR-012 |

`GET /api/v1/me/access` conserva su estructura y admite los códigos empresariales junto con los existentes. Ninguna operación de «Mi perfil» se amplía. No crear rutas separadas de escritura del logo. Las respuestas del perfil y de la imagen llevan `Cache-Control: private, no-store` y los errores conservan `no-store`. Respetar `x-request-id`. No registrar archivos, cuerpos, contactos ni claves.

## Ficha de lectura y resultado de escritura

Ejemplo de `data` de ambos éxitos JSON con datos sintéticos.

```json
{
  "companyId": "d8447e74-4272-4272-9cb7-b9c2fd0bbd61",
  "name": "Empresa de ejemplo",
  "nit": "800197268",
  "verificationDigit": "4",
  "address": null,
  "city": "Bogotá",
  "phone": "+57 (601) 000-0000",
  "email": "contacto@example.test",
  "hasLogo": true,
  "version": "7",
  "lastChangeId": "98ae0b92-6d16-4119-92ec-a002c68fed7d",
  "updatedAt": "2026-12-27T15:00:00.000Z"
}
```

Todas las propiedades están presentes. Los seis datos opcionales de texto, incluido el dígito derivado, y `lastChangeId` permiten nulo. `version` es un entero positivo en cadena decimal canónica. `updatedAt` es un instante UTC. `hasLogo` solo indica referencia guardada. No se exponen claves ni enlaces de almacenamiento. La envoltura de éxito incluye `statusCode`, `code`, `message`, `data` y `meta` con `requestId` y `timestamp` UTC. Los controladores entregan DTO al interceptor.

## Guardado único

`multipart/form-data` con exactamente una parte de texto `profile` que contiene JSON y, solo para reemplazo, una parte binaria `logo`. El cliente deja que el navegador genere el límite multipart. Ejemplo de `profile` que produciría la respuesta anterior desde la versión 6.

```json
{
  "expectedVersion": "6",
  "changeId": "98ae0b92-6d16-4119-92ec-a002c68fed7d",
  "name": "Empresa de ejemplo",
  "nit": "800.197.268",
  "address": null,
  "city": "Bogotá",
  "phone": "+57 (601) 000-0000",
  "email": "contacto@example.test",
  "logoAction": "replace"
}
```

- Exigir todos los campos del ejemplo. `changeId` es un UUID nuevo por propuesta enviada. `expectedVersion` sigue el formato de `version`. Los textos enviados representan el estado deseado completo. Nulo o vacío en un opcional lo borra. Rechazar campos desconocidos, duplicados y valores derivados como `verificationDigit`, `hasLogo` o `companyId`.
- `keep` conserva la imagen, incluso si falló su descarga. `remove` quita la referencia. Ambas acciones excluyen archivo. `replace` exige un solo JPEG o PNG legible de hasta 2 097 152 bytes y 16 millones de píxeles. Verificar tipo declarado y contenido. Limitar la parte binaria sin descontar del máximo los encabezados multipart.
- Aplicar las [invariantes del modelo](../data-model.md). Construir la respuesta con el estado confirmado. Si no cambia nada, devolver el estado sin modificar versión ni identificador. Una versión obsoleta siempre produce conflicto. El identificador de cambio no permite evitar esta comprobación.

## Lectura de imagen y recuperación

La lectura de `/logo` requiere la versión de ficha en la consulta. Devolver `image/jpeg` en línea, sin envoltura ni nombre aportado por el usuario. Si la versión cambió, actualizar la ficha antes de volver a descargar. Si la ficha tiene imagen y falla el almacenamiento, informar fallo recuperable y mantener `hasLogo`. Sin logo confirmado, omitir la descarga.

### Resultado del PATCH y siguiente acción

| Señal recibida | Resultado | Acción |
|---|---|---|
| 200 con ficha válida | Estado confirmado | Usar la ficha recibida. Una propuesta equivalente puede conservar versión e identificador. |
| 503 con código `organizations.profile.not_applied` | Rechazo temporal confirmado | Conservar datos y archivo. Ofrecer «Reintentar» solo por decisión del usuario, con la versión de partida. |
| Tiempo de espera agotado, desconexión, respuesta ilegible, 500 o 503 genérico | Resultado desconocido | Conservar propuesta y `changeId`. Ofrecer «Comprobar cambios». Bloquear otro PATCH hasta consultar y revisar. |
| 409 | Conflicto de versión | Obtener la versión vigente, mostrar diferencias y pedir confirmación antes de aplicar correcciones. |
| Otros errores 4xx documentados | Petición rechazada | Aplicar la acción específica de la tabla de fallos. Corregir la entrada o revalidar el acceso antes de continuar. |

Emitir `organizations.profile.not_applied` solo ante un fallo transitorio conocido antes de iniciar la escritura o tras una reversión confirmada. Si la confirmación de la transacción se perdió, tratar el resultado como desconocido. Un fallo de limpieza posterior al guardado confirmado no cambia el éxito. Clasificar por estado y código del catálogo, nunca por el texto del mensaje.

Al elegir «Comprobar cambios», ejecutar GET de la ficha con autorización vigente. Si la consulta falla temporalmente, permitir repetir solo la consulta. Si se pierde el acceso, aplicar las reglas de sesión y permisos. Si coincide `lastChangeId`, presentar la ficha confirmada. Si el identificador difiere, comparar textos normalizados y acción de logo con el estado vigente. Ante reemplazo de autoría incierta mostrar ambas imágenes para revisión. Si el estado deseado ya coincide, cerrar sin reenviar. En otro caso permitir revisar, tomar la versión vigente y confirmar explícitamente una nueva propuesta. Nunca repetir automáticamente una mutación incierta. Un conflicto no incluye la ficha en el error, requiere otra lectura autorizada.

## Fallos públicos

Usar `{ statusCode, code, message, details?, meta }`. En validación, `details` contiene entradas con `field`, `rule` y `message` en español. Usar nombres del formulario, por ejemplo `nit` y `logo`. No devolver valores enviados. Registrar códigos de negocio en el catálogo del contexto.

| HTTP | Código previsto | Condición y respuesta de la interfaz |
|---|---|---|
| 400 | `http.validation_failed` | UUID de ruta o versión de consulta inválidos. Corregir el parámetro indicado. |
| 400 | `http.bad_request` | Cuerpo que no se puede interpretar como multipart, parte de texto `profile` ausente o repetida, o sintaxis JSON inválida. Corregir la petición. |
| 401 | `http.unauthorized` | Sin autenticación válida. Aplicar el ciclo de sesión existente y limpiar al perderla. |
| 403 | `http.forbidden` | Concesiones insuficientes o empresa ajena. Revalidar acceso y retirar datos o edición según corresponda. |
| 404 | `organizations.profile.unavailable` | Empresa propia no disponible. Reintentar o volver a Inicio. |
| 404 | `organizations.profile.logo_missing` | Empresa propia sin logo. Reconsultar ante discrepancia. |
| 409 | `organizations.profile.version_conflict` | Versión obsoleta en PATCH o GET de logo. Consultar y revisar sin sobrescribir. |
| 413 | `organizations.profile.logo_too_large` | El archivo supera 2 MiB. Rechazar la selección e indicar el límite. |
| 422 | `http.validation_failed` | Se pudo leer el JSON de `profile`, pero no cumple el esquema o las reglas de negocio. Incluye campos faltantes o desconocidos, partes extra, archivo duplicado, acción incompatible, contenido ilegible, formato o dimensiones de imagen inválidos. Señalar los campos afectados. |
| 503 | `organizations.profile.not_applied` | Fallo temporal con garantía de que la escritura no se aplicó. Ofrecer «Reintentar» solo para este rechazo temporal confirmado. |
| 500 / 503 | `http.internal_error` / `http.unavailable` | Fallo genérico. Permitir repetir una lectura. Para una escritura seguir la comprobación de resultado desconocido. |

Para solicitudes autorizadas, validar primero la ruta y la consulta. Durante la recepción, interrumpir la carga en cuanto se detecte un archivo mayor de 2 MiB (413). Si la recepción termina, validar la estructura y la sintaxis (400) antes de evaluar los valores (422). Un `profile` con JSON válido pero de tipo incorrecto recibe 422. El límite de píxeles se evalúa como dimensión inválida (422), aunque el tamaño en bytes esté permitido. En errores de archivo indicar `logo` como campo.

En implementación, documentar ejemplos, DTO, tipos binarios, autenticación y errores en Swagger. Actualizar el inventario y exportar OpenAPI. Validar que permanecen idénticas las operaciones anteriores y que se añaden exactamente estas tres.
