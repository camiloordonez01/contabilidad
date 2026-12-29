# Contrato HTTP de terceros

## Convenciones

El prefijo efectivo del servidor es `/api/v1`. El OpenAPI generado en `backend/artifacts/openapi.json` se contrasta con los controladores en la suite e2e.

- Todas las rutas requieren sesión vigente, alcance sobre companyId y las concesiones explícitas de la [matriz de permisos](../permissions.md). Admin y super-admin reciben todas mediante migraciones; el nombre del rol no autoriza. Lectura es obligatoria y cada operación adicional exige su permiso específico.
- Las respuestas usan la envoltura existente { statusCode, code, message, data, meta }; meta contiene requestId y timestamp UTC.
- Los DTOs de transporte son independientes de TypeORM.
- Los errores identifican campo, código y mensaje sin revelar datos de otra empresa.
- Las mutaciones aceptan version y devuelven 409 cuando la versión enviada está obsoleta.

## Fichas

| Método y ruta                                                               | Entrada                                                                               | Resultado                                                              |
| --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| POST /api/v1/companies/{companyId}/third-parties                            | Datos de persona, un objeto identification, classifications y asociaciones opcionales | 201 con ficha creada                                                   |
| GET /api/v1/companies/{companyId}/third-parties                             | q, estado, tipo de persona, clasificaciones, categoría, etiquetas y paginación        | 200 con resultados únicos y metadatos                                  |
| GET /api/v1/companies/{companyId}/third-parties/{id}                        | Identificador de ficha                                                                | 200 con datos, identification singular, clasificaciones y asociaciones |
| PATCH /api/v1/companies/{companyId}/third-parties/{id}                      | Campos editables, un objeto identification opcional, version y operación              | 200 con ficha actualizada                                              |
| POST /api/v1/companies/{companyId}/third-parties/{id}/status                | status y version                                                                      | 200 con estado nuevo                                                   |
| GET /api/v1/companies/{companyId}/third-parties/{id}/identification-history | Paginación                                                                            | 200 con reemplazos y migraciones confirmadas                           |

El objeto identification contiene issuerCountryCode, type, numberOriginal y dv cuando aplique. No existen identifications[], isPrimary, additionalIdentifications ni classificationIdentifications.

Ejemplo conceptual de alta:

    {
      personType: "natural",
      classifications: ["customer", "supplier"],
      identification: {
        issuerCountryCode: "CO",
        type: "citizenship_card",
        numberOriginal: "1.234.567",
        dv: null
      }
    }

Ejemplo conceptual de respuesta:

    {
      id: "third-party-id",
      identification: {
        id: "identification-id",
        issuerCountryCode: "CO",
        type: "citizenship_card",
        numberOriginal: "1.234.567",
        numberNormalized: "1234567",
        dv: null
      },
      classifications: ["customer", "supplier"]
    }

## Organización

| Método y ruta                                                    | Entrada                         | Resultado                                 |
| ---------------------------------------------------------------- | ------------------------------- | ----------------------------------------- |
| GET /api/v1/companies/{companyId}/categories                     | Filtros opcionales              | Árbol y estado de categorías              |
| POST /api/v1/companies/{companyId}/categories                    | Nombre y padre opcional         | Categoría activa                          |
| PATCH /api/v1/companies/{companyId}/categories/{id}              | Nombre, padre, estado y version | Categoría o rama actualizada              |
| DELETE /api/v1/companies/{companyId}/categories/{id}             | version                         | Solo elementos sin hijos ni uso histórico |
| GET /api/v1/companies/{companyId}/labels                         | Estado y búsqueda               | Etiquetas                                 |
| POST /api/v1/companies/{companyId}/labels                        | Nombre                          | Etiqueta activa                           |
| PATCH /api/v1/companies/{companyId}/labels/{id}                  | Nombre, estado y version        | Etiqueta actualizada                      |
| DELETE /api/v1/companies/{companyId}/labels/{id}                 | version                         | Solo etiquetas nunca asignadas            |
| PUT /api/v1/companies/{companyId}/third-parties/{id}/assignments | Categoría y lista de etiquetas  | Asociaciones reemplazadas atómicamente    |

Las asignaciones no reciben ni devuelven identificationId.

## Plantilla e importación

| Método y ruta                                                                  | Entrada             | Resultado                                               |
| ------------------------------------------------------------------------------ | ------------------- | ------------------------------------------------------- |
| GET /api/v1/companies/{companyId}/third-parties/import-template                | Ninguna             | Descarga .xlsx con la única hoja Contactos              |
| POST /api/v1/companies/{companyId}/third-parties/imports                       | Multipart .xlsx     | 202 con importId y estado received                      |
| GET /api/v1/companies/{companyId}/third-parties/imports/{importId}             | Ninguna             | Estado, fase, progreso, conteos y resultado resumido    |
| GET /api/v1/companies/{companyId}/third-parties/imports/{importId}/review      | Ninguna             | Filas válidas, rechazadas y errores por hoja/fila/campo |
| GET /api/v1/companies/{companyId}/third-parties/imports/{importId}/errors.xlsx | Ninguna             | Libro de errores si existe                              |
| POST /api/v1/companies/{companyId}/third-parties/imports/{importId}/confirm    | Versión de revisión | 202 y fase creating                                     |
| POST /api/v1/companies/{companyId}/third-parties/imports/{importId}/cancel     | version             | 200 y estado cancelled si no se confirmó                |
| POST /api/v1/companies/{companyId}/third-parties/imports/{importId}/resume     | version             | 202 para pendientes en awaiting_resume                  |

La hoja Contactos contiene una fila por tercero y un solo conjunto de país emisor, tipo de identificación, número y DV. El parser rechaza hojas o columnas desconocidas, incluida Identificaciones adicionales, y rechaza cualquier representación de múltiples documentos por fila. La columna Estado de la exportación no pertenece a la plantilla de importación; antes de importar un archivo exportado hay que eliminar esa columna.

## Exportación

| Método y ruta                                          | Entrada                           | Resultado                                                          |
| ------------------------------------------------------ | --------------------------------- | ------------------------------------------------------------------ |
| GET /api/v1/companies/{companyId}/third-parties/export | Los mismos filtros del directorio | Descarga .xlsx con una fila por contacto y una sola hoja Contactos |

La exportación incluye clasificaciones en la misma fila, documento único, estado, categoría y etiquetas. No incluye historial ni una hoja de documentos adicionales.

## Estados y errores

- Estados de importación: received, validating, review_available, creating, retrying, awaiting_resume, completed, cancelled y failed.
- 409: versión obsoleta, documento duplicado, referencia sustituida o ficha heredada con ambigüedad no resuelta.
- 403: actor o alcance no autorizado.
- 404: recurso no encontrado sin revelar si existe en otra empresa.
- 422: datos inválidos, múltiples documentos, hoja no admitida o clasificación repetida.
- Una confirmación repetida o reanudación repetida devuelve el resultado persistido y no crea una segunda ficha.

## Compatibilidad explícita

Los clientes deben migrar de identifications[] a identification. El servidor no convierte silenciosamente payloads antiguos. Si recibe identifications, isPrimary, classificationIdentifications o una estructura de documentos adicionales, responde 422 con un error de migración que indica usar un único objeto identification.

## Reportes e historial de migración

La plantilla y la exportación contienen únicamente `Contactos`. El reporte de errores conserva `Contactos` corregible y añade `Errores` con hoja, fila original, fila para corregir, campo y motivo (FR-022). Nunca contiene documentos adicionales. Para volver a cargar, copiar las filas corregidas a la plantilla sin la hoja de diagnóstico.

El historial entrega `previousValue` y `resultingValue`; las migraciones también pueden entregar `retiredValues` con los documentos retirados por la resolución. No expone `isPrimary` ni relaciones documento/clasificación. El historial es de solo lectura, está paginado y se autoriza por ficha y empresa.
