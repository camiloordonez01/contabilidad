# Operación de Inventario · T090

Entorno local aislado, PostgreSQL 18 en `contabilidad-pricing-b08-test` y Garage
en `contabilidad-garage-test-1`. El runner comprueba `contabilidad_test` antes
de derivar las conexiones. Cada suite usa una base desechable terminada en
`_test`. No se editaron `.env`, credenciales ni datos de producción.

## Recepción y almacenamiento

La prueba `product-multipart.e2e-spec.ts` inicia Nginx 1.20.1 en Docker con la
misma ubicación y límite de Productos extraídos de
`infrastructure/nginx/https.conf`, sustituyendo únicamente el upstream y TLS
por HTTP local de prueba. Ejecuta `nginx -t`. No acredita certificados ni un
despliegue remoto; acredita la recepción real por esa política de entrada.

| Capa | Límite efectivo |
| --- | --- |
| Ubicación de Productos en Nginx | 26 000 000 bytes, multipart incluido |
| Receptor multipart de Productos | 26 000 000 bytes declarados o durante recepción |
| Parte `payload` | 262 144 bytes inclusivos |
| Cada foto | 5 000 000 bytes inclusivos y 25 000 000 píxeles |
| Archivos por envío | Hasta cinco, JPEG, PNG o WebP estáticos |
| Otros endpoints | Conservan sus políticas y límites propios |

Se prueban frontera inclusiva y primer exceso de foto y JSON, solicitud con
longitud declarada y por fragmentos sin `Content-Length`, tanto en Nginx como
en la aplicación. Ambas representaciones nuevas se decodifican como JPEG,
con acceso privado y `Cache-Control: private, no-store`. Un actor de otra
empresa no obtiene el binario. La respuesta pública no contiene prefijos
ni claves de Garage: las propiedades compatibles llevan el id público.

La inspección detectó y corrigió el uso previo de 5 MiB, el formato de salida
WebP contrario al contrato, la recepción total sin límite y mensajes ausentes
que convertían un rechazo de foto en 500. Los casos de reserva, barrido,
referencia activa, compensación de miniatura, PUT incierto y PostgreSQL se
ejecutan en `product-images.integration-spec.ts`. Avatar y logo mantienen
sus perfiles y se contrastan con la suite HTTP completa.

La lectura reconoce el id público, y conserva compatibilidad con selectores
anteriores `thumbnail=true` y claves existentes. El MIME se deduce del formato
persistido: una foto WebP anterior sigue leyéndose como WebP, sin convertirla
ni eliminarla. Las fotos nuevas usan JPEG en ambos perfiles.

## Orden y recuperación

1. Verificar respaldo y migraciones en un entorno aislado. Ejecutar
   Organizations, Identity, Third Parties e Inventory, sin `synchronize`.
2. Publicar el backend compatible; generar y revisar OpenAPI con el código
   definitivo. Ejecutar `verify`, integración y HTTP secuencialmente.
3. Aplicar la ubicación de Productos de Nginx, validar `nginx -t` y recargar.
   El cambio limita únicamente las rutas de escritura del catálogo; no
   relaja un límite global ni altera importaciones, avatar o logo.
4. Publicar el frontend y comprobar imágenes autenticadas, primera página,
   permisos y errores. El runner no despliega ni publica estos cambios.

Ante un fallo, recuperar hacia delante con una migración correctiva y una
versión compatible del backend. No revertir tablas con datos ni borrar
objetos referenciados. Mantener recibos e identificadores de operación para
reintentos idempotentes. La preparación reserva dos representaciones antes
de la transacción; se liberan las reservas al terminar. El barrido conserva
referencias activas y reservas. Las reversiones probadas son exclusivamente
las de fixtures desechables.

## Reproducción

Desde la raíz: `evidence/run-bloque-11.ps1 -Area Multipart`, `-Area Integration`
y `-Area HTTP`, bajo `specs/004-gestionar-productos/`. El script solo configura
variables del proceso. Consultar los logs finales del bloque para cantidades
y resultado; los intentos fallidos no se presentan como aprobados.

Cierre: la suite global HTTP pasó 22 suites/215 pruebas. La repetición dirigida final multipart pasó 7/7 e incluye una solicitud multipart válida de exactamente 26 000 000 bytes (aceptada 201) y el primer exceso de 26 000 001 (413), tanto por Nginx como directamente en la aplicación, además de recepción chunked, JPEG, WebP anterior y rechazo 422 con posición. Solo se amplió la aserción de frontera después de la suite global; no hubo otro cambio de implementación.
