# Verificación conjunta del backend · bloque 11

## Entorno y orden

El runner `run-bloque-11.ps1` comprueba la base local desechable antes de
configurar variables de proceso. No modifica `.env`. Prepara una base de
desarrollo representativa, `inventory_b11_development_test`, en PostgreSQL de
pruebas, aplica todos los contextos y exporta OpenAPI desde el código definitivo.
La integración y HTTP usan sus propias bases `_test`. Las reversiones solo
se ejecutan en fixtures desechables.

Orden del cierre: Prepare (migraciones/OpenAPI), Verify, Integration, HTTP.
No solapar la ejecución HTTP, la suite real de navegador ni pruebas dirigidas
que usan el puerto 4176. Para mediciones, ejecutar sin otras suites activas.

## Resultados

| Comprobación | Estado |
| --- | --- |
| `npm run verify` | 62 suites / 547 unitarias, 9 suites / 105 de arquitectura, tipos, lint, formato y builds OK |
| Integración dirigida Inventario y directorio público de clientes | 10 suites / 75 pruebas aprobadas |
| Migraciones T086 | Instalación limpia, 11 tablas DBML, 9 FK internas, índices parciales, conservación de sedes/Terceros y reversión/reinstalación sin drift |
| Contrato T087 | 29 operaciones de Inventario, cuerpos requeridos, estados, errores, JPEG/WebP, selectores y consumidores anteriores |
| Despliegue y permisos de ejecución | 4 suites / 22 pruebas aprobadas |
| Multipart con Nginx/Garage | 7/7 aprobadas; ver `operacion.md` |
| Integración global definitiva | 33 suites / 246 pruebas aprobadas, sin omisiones |
| HTTP global definitivo | 22 suites / 215 pruebas aprobadas, sin omisiones |

Logs definitivos: `bloque-11-prepare-final.log`, `bloque-11-verify-final.log`,
`bloque-11-integration-final.log`, `bloque-11-http-final.log`.
Diagnósticos: `bloque-11-inventory-final.log`, `bloque-11-deployment-final.log`
y `bloque-11-multipart-final.log`.

## Compatibilidad encontrada durante el cierre

Las pruebas antiguas de arranque completo no migraban Inventory en dos
fixtures HTTP. Los fixtures de despliegue concedían acceso de ejecución a
tres esquemas y esperaban el catálogo anterior del CLI. Los tests de Identity
y de perfil de compañía fijaban el número y orden anterior de migraciones,
permisos y revisiones. Se actualizaron para comprobar los cuatro contextos,
los permisos exactos nuevos y la reversión extra de Inventory. Se conservan
los rechazos de permisos retirados, las cuentas, los grants históricos y la
reinstalación; no se omiten esas comprobaciones.

La prueba de arranque compilado encontró dos registros de la conexión de
Terceros. El módulo público de clientes ahora reutiliza la persistencia del
contexto, como el módulo principal. Inventory sigue accediendo únicamente al
contrato público del directorio; no recibe el repositorio de Terceros.

## Intentos conservados

La primera integración global con carga concurrente agotó 360 segundos en
el caso de 5.000 filas y dejó trabajo que afectó los dos casos siguientes.
El diagnóstico aislado pasó en 183,764 segundos: recepción 55,6 ms,
validación 63.821,2 ms, 5.000 contactos únicos y cero duplicados al repetir
confirmación. Sus otros tres casos se omitieron únicamente por el filtro
diagnóstico; no se presentan como ejecutados en ese log.

La siguiente integración global pasó la importación grande y registró los
seis fallos de expectativas/fixtures descritos arriba. Se corrigieron y se
repitió el grupo afectado (22/22) antes de volver a ejecutar todo. No se
ampliaron tiempos ni se eliminaron requisitos para obtener verde.

Se conservan `bloque-11-integration-attempt-1.log`,
`bloque-11-integration-attempt-2.log`, `bloque-11-import-isolated.log` y
`bloque-11-http-attempt-1.log`. El intento HTTP también coincidió por error
con una ejecución dirigida; el cierre válido debe ser la repetición completa
sin solapamiento, posterior a las correcciones de fixtures y perfiles.

Cierre backend: la secuencia global definitiva pasó sin filtros: Verify 547/105, Integration 33/246 (244,98 s), HTTP 22/215 (151,055 s). T086, T087, T090 y T091 completadas. Las repeticiones globales incluyen los casos antes fallidos; los diagnósticos no sustituyen ese resultado.
