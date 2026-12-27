# Modelo de datos: documento único por tercero

## Empresa y autorización

- Company delimita terceros, catálogos, importaciones y unicidad.
- Cada caso de uso recibe actor, rol y companyId desde la sesión confiable.
- Todo acceso comprueba admin o super-admin, empresa y recurso antes de leer o escribir.

## ThirdParty

Campos principales:

- id, companyId, personType: natural o legal.
- status: active o disabled.
- givenNames, surnames opcionales y marca derivada de ausencia de apellidos.
- legalName y commercialName para personas jurídicas.
- Datos opcionales de contacto, dirección, código postal y observaciones.
- version, createdAt y updatedAt.
- Una relación vigente singular identification.
- Una o más relaciones ThirdPartyClassification.
- Una categoría opcional y etiquetas.

Reglas:

- Cada ficha tiene exactamente un documento vigente y al menos una clasificación.
- Las clasificaciones son acumulables y no contienen un documento propio.
- Una ficha deshabilitada conserva identidad, clasificaciones y asociaciones.
- Los cambios mutables usan version; una versión obsoleta no sobrescribe datos vigentes.

## IdentityDocument

Representa el único documento vigente de un tercero.

Campos:

- id, thirdPartyId y companyId.
- issuerCountryCode y identificationType.
- numberOriginal conserva texto, separadores y ceros iniciales.
- numberNormalized elimina separadores admitidos y normaliza mayúsculas para comparar.
- dv opcional para NIT colombiano.
- createdAt, updatedAt y retiredAt cuando deja de ser vigente.

Reglas:

- La combinación companyId + issuerCountryCode + identificationType + numberNormalized es única entre documentos vigentes, incluidos terceros deshabilitados.
- El DV no participa en la clave de unicidad.
- El documento debe ser compatible con país emisor y tipo de persona.
- No existe una colección de documentos vigentes ni un campo de selección por clasificación.
- Al reemplazar, el documento anterior pasa a no vigente dentro de la misma operación y puede reutilizarse en otra ficha.

## IdentificationChange

Registro append-only de cada cambio confirmado de identidad.

Campos:

- id, thirdPartyId, companyId, actorId, occurredAtUtc.
- action: added, replaced o migrated.
- previousValue y resultingValue con país, tipo, número original, número normalizado y DV.
- reason opcional para reemplazos o migración.

Reglas:

- Excluir intentos rechazados, cancelados y conflictos.
- La reutilización posterior de un documento no transfiere su historial a otro tercero.
- La migración de una ficha heredada con varios documentos registra qué documento fue elegido y qué documentos quedaron retirados.

## ThirdPartyClassification

- Catálogo fijo: customer, supplier, employee y partner.
- Relación única por thirdPartyId y classification.
- No contiene identificationId ni ningún selector de documento.
- Toda ficha, activa o deshabilitada, conserva al menos una clasificación y exactamente un documento vigente.

## Category, Label y Assignment

- Category mantiene id, companyId, name, normalizedName, parentId, path, status y timestamps.
- Label mantiene id, companyId, name, normalizedName, status y timestamps.
- Assignment vincula un tercero con una categoría y etiquetas sin modificar su documento o clasificaciones.
- La unicidad de nombres y las reglas de ramas permanecen las de la primera etapa.

## ImportJob e ImportRowResult

ImportJob conserva:

- companyId, actorId, archivo, estado, fase, versión de revisión, progreso, reintentos y timestamps.
- Estados: received, validating, review_available, creating, retrying, awaiting_resume, completed, cancelled y failed.

Cada fila conserva:

- número de fila original, datos de Contactos, resultado, error por campo y referencia a la ficha creada.
- Un único conjunto de país emisor, tipo, número y DV.
- La clave idempotente combina importId y rowNumber.

No existe una entidad de documentos adicionales ni una relación entre una fila de segunda hoja y un documento principal.

## Migración de datos

- No se editan migraciones históricas.
- Una migración nueva identifica terceros con más de un documento vigente.
- Cada caso requiere selección explícita de un documento canónico.
- La selección se registra como IdentificationChange con action migrated.
- Los casos no resueltos quedan bloqueados para edición o activación hasta resolver la ambigüedad.
- Una vez resueltos los casos, la persistencia impone como máximo un documento vigente por tercero y conserva la unicidad por empresa.
