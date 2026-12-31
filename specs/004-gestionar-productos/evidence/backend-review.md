# Revisión del backend de 004-gestionar-productos

Fecha: 2026-12-30.

## Correcciones

1. `BranchHttpErrorMapper.toHttp` se sustituyó por `branchErrorMapper`, registrada directamente en `AppModule`, siguiendo los demás traductores de errores HTTP. Se conserva la traducción de estados, códigos y detalles.
2. Se incorporaron mappers HTTP estáticos para productos, categorías/etiquetas, listas de precios y clientes. Los controladores extraen el actor confiable, invocan los casos de uso y gestionan headers, archivos y respuestas binarias. Los mappers convierten entradas y seleccionan explícitamente los campos de salida. Se conservan `matches`, la visibilidad por permisos y los identificadores públicos de imágenes. Las proyecciones de páginas de listas y tarifas tienen tipos explícitos en lugar de `unknown`.
3. Las lecturas, paginación, borrados, upserts de tarifas y actualizaciones simples usan repositorios o QueryBuilder. Los bloqueos de filas usan `pessimistic_write`, conservando orden, empresa y manager transaccional. Se mantiene el dinero como texto decimal y la lectura coherente con `REPEATABLE READ` donde ya se utilizaba.

## SQL directo conservado

| Uso | Justificación |
| --- | --- |
| `UNION ALL` de relaciones | Componer las distintas relaciones para el token de impacto en una sola sentencia. |
| `pg_advisory_xact_lock` | Coordinar operaciones y asignaciones incluso cuando todavía no existe una fila que bloquear. |
| `to_regclass` | Detectar las tablas disponibles para componer relaciones durante la evolución del esquema. |
| Upsert de asignación de clientes | Incrementar la versión existente dentro de `ON CONFLICT`, de forma atómica. |

Los valores continúan parametrizados; los selectores dinámicos de modelos y columnas usan listas permitidas.

## Verificación

| Comprobación | Resultado | Evidencia |
| --- | --- | --- |
| `npm run verify` | Tipos, lint, formato y build correctos; 554 pruebas unitarias y 105 de arquitectura aprobadas. | [Log](backend-review-verify.txt) |
| Integración de inventario, productos y precios | 9 suites; 60 pruebas aprobadas. | [Log](backend-review-integration.txt) |
| E2E de productos y precios | 5 suites; 48 pruebas aprobadas. | [Log](backend-review-e2e.txt) |

Integración y e2e se ejecutaron secuencialmente con `--runInBand` y `--testPathPatterns=(inventory|price-list|product)`. Se usaron PostgreSQL y Garage locales de pruebas; las bases tienen sufijo `_test`. La preparación de Garage se realizó con `tests/setup/garage-bootstrap.ts garage-test`.

Las pruebas nuevas verifican payloads multipart inválidos, el alcance de empresa confiable y la conservación de coincidencias y decimales sin exponer claves internas de almacenamiento. Las pruebas de coordinación conservan las comprobaciones de aislamiento, orden de bloqueo y rechazo de versiones o impactos obsoletos.
