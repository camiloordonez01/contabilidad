# Contrato HTTP de sedes

## Convenciones

Prefijo `/api/v1`. Las respuestas usan `{ statusCode, code, message, data, meta }`. Los DTOs son independientes de TypeORM. Las mutaciones reciben `version` y devuelven conflicto si está obsoleta.

## Operaciones

| Método | Ruta | Entrada | Resultado |
|---|---|---|---|
| GET | `/companies/{companyId}/branches` | `status`, `q`, `page`, `pageSize` | Página de sedes |
| POST | `/companies/{companyId}/branches` | `name`, `address` | Sede creada |
| GET | `/companies/{companyId}/branches/{id}` | — | Detalle |
| PATCH | `/companies/{companyId}/branches/{id}` | `name`, `address`, `version` | Sede actualizada |
| PATCH | `/companies/{companyId}/branches/{id}/status` | `status`, `version` | Estado actualizado |

Errores relevantes: `400` validación, `403` acceso denegado, `404` recurso propio no disponible, `409` nombre duplicado o versión obsoleta y `422` UUID o paginación inválidos.
