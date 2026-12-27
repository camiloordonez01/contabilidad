# Investigación: documento único por tercero

**Feature**: Gestión de terceros con documento único
**Fecha**: 2026-12-26

## Decisión 1: Mantener la arquitectura existente

- **Decisión**: conservar NestJS/TypeScript en backend, React/Vite en frontend, PostgreSQL con TypeORM, almacenamiento de objetos para libros y el scheduler de trabajos en segundo plano.
- **Racional**: el cambio modifica el modelo de identidad y sus consumidores, pero no requiere una plataforma nueva. Mantener los puertos existentes preserva autorización, procesamiento asíncrono e idempotencia ya definidos.
- **Alternativas consideradas**: crear un servicio separado de identidad o cambiar el motor de persistencia. Se descartan porque ampliarían el alcance sin aportar valor al requisito de un documento único.

## Decisión 2: Un documento vigente como relación singular del tercero

- **Decisión**: el modelo de dominio expone una sola propiedad vigente identification por ThirdParty. La clave de unicidad continúa siendo companyId + issuerCountry + identificationType + normalizedNumber y aplica también a fichas deshabilitadas.
- **Racional**: elimina la ambigüedad de principal/adicional y hace imposible asignar documentos diferentes a las clasificaciones.
- **Alternativas consideradas**: conservar una colección y validar que tenga longitud uno, o dejar una colección con documentos retirados. Se descartan como representación de dominio porque permiten estados inválidos y mantienen contratos obsoletos. El historial se conserva en IdentificationChange, fuera de la relación vigente.

## Decisión 3: Reemplazo explícito y auditoría

- **Decisión**: corregir un documento reemplaza la identidad vigente en una operación atómica. No se permite retirar el único documento sin otro válido. El cambio confirmado registra actor, instante UTC, valores anterior/nuevo y motivo; el documento anterior se libera para reutilización cuando deja de estar vigente.
- **Racional**: conserva trazabilidad y evita fichas sin identidad.
- **Alternativas consideradas**: borrar el documento anterior o transferir su historial a la nueva ficha. Se descartan porque destruyen auditoría o mezclan responsabilidades entre terceros.

## Decisión 4: Migración de datos sin elección silenciosa

- **Decisión**: agregar una migración posterior a las existentes. Detectar terceros con más de un documento vigente, permitir seleccionar explícitamente el documento canónico, registrar la decisión y bloquear los casos no resueltos antes de imponer la relación única. No modificar migraciones históricas.
- **Racional**: el cambio de negocio no puede escoger o eliminar documentos de usuarios sin una decisión auditable.
- **Alternativas consideradas**: elegir el documento principal automáticamente o eliminar los adicionales durante la migración. Se descartan por riesgo de pérdida de identidad y por FR-034.

## Decisión 5: Contrato singular y rechazo de legado

- **Decisión**: POST y PATCH reciben identification como objeto singular; las respuestas devuelven identification singular e identification history. Se elimina classificationIdentifications del contrato. Un payload con identifications múltiples, classificationIdentifications o una hoja Identificaciones adicionales recibe un error 422 descriptivo.
- **Racional**: mantener el contrato antiguo permitiría reintroducir el estado prohibido. La constitución exige documentar y probar el cambio explícito de API.
- **Alternativas consideradas**: aceptar ambos formatos y convertir silenciosamente. Se descarta porque ocultaría errores de clientes y haría difícil garantizar la regla única.

## Decisión 6: Excel con una sola hoja

- **Decisión**: la plantilla y exportación contienen únicamente Contactos; cada fila tiene país emisor, tipo, número, DV cuando aplique, clasificaciones y asociaciones. El parser rechaza hojas o columnas desconocidas, incluida Identificaciones adicionales.
- **Racional**: el archivo debe expresar la misma regla que el alta individual y evitar vínculos ambiguos entre filas.
- **Alternativas consideradas**: conservar una segunda hoja solo para compatibilidad. Se descarta porque contradice el alcance y permitiría múltiples documentos.

## Decisión 7: Idempotencia y concurrencia se conservan

- **Decisión**: conservar el worker actual, su clave por importación y fila, sus estados y hasta tres reintentos automáticos. La unicidad se verifica antes de cada alta y la restricción persistente resuelve carreras simultáneas.
- **Racional**: el requisito cambia la identidad, no la necesidad de procesamiento en segundo plano.
- **Alternativas consideradas**: ejecutar todo en la petición HTTP o reintentar también errores de datos. Se descartan por los límites de volumen y las reglas de recuperación vigentes.

## Decisión 8: UI singular y evidencia renovada

- **Decisión**: reemplazar el bloque de documentos por una sección Documento de identidad singular en alta, edición y detalle; quitar el selector de documento por clasificación y mostrar las clasificaciones como badges independientes. Reutilizar PageHeader, ListFilters, CollectionPanel, DataTable, Sheet y los controles compartidos existentes.
- **Racional**: la interfaz debe hacer imposible la elección de documentos diferentes y conservar la referencia Kivo, navegación URL, estados y accesibilidad.
- **Alternativas consideradas**: ocultar el segundo documento solo visualmente o mantener una pantalla separada de asociaciones. Se descartan porque dejarían el modelo y la experiencia inconsistentes.

## Decisión 9: Pruebas y validación

- **Decisión**: ampliar pruebas unitarias de invariantes, integración PostgreSQL de migración/unicidad/rollback, contratos HTTP, parser/writer Excel, worker idempotente y flujos e2e. Registrar evidencia visual en escritorio, tablet y móvil, claro y oscuro, teclado y foco.
- **Racional**: el cambio tiene riesgo de integridad de datos, compatibilidad de API y regresión de UI.
- **Alternativas consideradas**: validar solo con pruebas funcionales o solo con build. Se descartan porque la constitución exige pruebas según riesgo y evidencia visual para cambios de interfaz.

No quedan decisiones técnicas pendientes para iniciar el diseño.
