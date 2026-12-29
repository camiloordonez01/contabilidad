# Modelo de datos

## Branch

| Campo | Regla |
|---|---|
| `id` | UUID inmutable |
| `companyId` | UUID obligatorio, propiedad de la compañía |
| `name` | Texto obligatorio, 1–120 caracteres, único por compañía |
| `address` | Texto obligatorio, 1–200 caracteres |
| `status` | `active` o `inactive` |
| `version` | Entero positivo para concurrencia |
| `createdAt` | Instante UTC de creación |
| `updatedAt` | Instante UTC de última modificación |

La entidad normaliza extremos, protege invariantes y solo permite cambios con una versión esperada. La tabla pertenece al esquema `organizations` y usa una restricción de unicidad por compañía y nombre normalizado.
