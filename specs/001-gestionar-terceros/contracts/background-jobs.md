# Contrato del puerto de trabajos en segundo plano

## Entrada

`BackgroundJobScheduler.schedule` recibe `jobId`, `kind`, `phase`, una referencia persistida al contexto autorizado, una clave de idempotencia y la fecha de disponibilidad. El contrato no acepta credenciales ni bytes del libro.

## Resultado de aceptación

Devuelve `accepted`, `jobId`, `phase` y el estado inicial. Rechaza una clave ya usada con una respuesta idempotente que apunta al trabajo existente.

## Ejecución

El worker reclama un trabajo con lease exclusivo. El handler reentra por un caso de uso de terceros usando la referencia persistida. El resultado distingue `completed`, `retryable_failure`, `data_failure`, `authorization_failure` y `permanent_failure`.

- `retryable_failure` permite tres reintentos adicionales al intento inicial.
- `data_failure` y `authorization_failure` no activan reintentos técnicos.
- Una ejecución repetida conserva los resultados por fila y solo procesa pendientes.
- La consulta de estado valida de nuevo empresa, actor y permiso antes de devolver progreso o descargar errores.

## Sustitución del adaptador

El primer adaptador persiste trabajos y leases en PostgreSQL. Un adaptador posterior puede usar una cola externa mientras conserve identidad, fase, idempotencia, límite de reintentos y reanudación.
