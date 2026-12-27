# Revisión de Terceros · petición del 23 de diciembre de 2026

> Registro histórico. Los resultados vigentes del cambio a documento único se documentan en [validación actual](../../validation-single-identity.md); este archivo no acredita el cierre de las tareas actuales.


Estado de cierre y logs: [resultados](results.md), [convergencia](convergence.md). [Galería de capturas](gallery.html), [comparación de seis pares](review-board.jpg), [manifiesto](captures.json).

## Cambios solicitados

| Petición | Implementación | Tarea |
|---|---|---|
| 1. Categorías en tabla, agrupadas por padre | `CategoryTree` conserva la API pública pero presenta `DataTable`: padre, ruta, estado y acciones por fila; grupos expandibles, profundidad funcional sin límite y sangría visual acotada. | T072 |
| 2. Marco gris de tablas | `CollectionPanel` presenta una sola superficie `bg-card`, borde sencillo y separador del cuerpo. Se elimina el fondo gris exterior y la tarjeta anidada. Stories y guías actualizadas en el propietario. | T072 |
| 3. Formulario más comprensible | Alta en cuatro pasos con validación y borrador: identidad/relaciones, documentos, contacto, organización/revisión. Tarjetas de clasificación con descripción; etiquetas con subtítulo; persona relacionada/vínculo; apellidos opcionales sin checkbox. Edición conserva los grupos completos. | T074 |
| 4. Documento único compartido | Un único documento vigente se captura una vez y lo comparten todas las clasificaciones; el historial conserva reemplazos y migraciones. | T007, T015, T021 |
| 5. Menú | Submenú Terceros → Directorio/Categorías/Etiquetas. Importar y exportar están en el directorio; el trabajo de importación conserva URL y retorno. | T073 |
| 6. 422 de creación | Regresión sintética: apellidos presentes con `noSurnames=true` rechazados por campo antes de persistir. Cliente deriva la marca al enviar; el país de dirección se elige por catálogo. El adaptador consume la respuesta real anidada de creación y abre su ficha. | T075 |

Los datos personales comunes pertenecen a la ficha única. La clasificación no cambia el nombre de la persona ni selecciona documentos. No se añadieron reglas fiscales sobre qué documento debe usar obligatoriamente un cliente o proveedor.

## Contrato y datos

La entrada usa `identification` como objeto singular. `identifications[]`, `classificationIdentifications` y documentos adicionales son payloads obsoletos y reciben 422 con instrucciones de migración. Las clasificaciones se persisten por separado y no reciben `identificationId`; los reemplazos son atómicos y agregan una fila append-only al historial.

Migración nueva `1800000000003-ClassificationDocuments`: columna JSONB y respaldo de relaciones existentes con su principal. No se editaron migraciones aplicadas. Se probó en PostgreSQL 18 aislado (`terceros_ui_test`, puerto 55434). Después se aplicó solo el contexto `third_parties` a `localhost:55432/contabilidad_local`, tras comprobar host, puerto y nombre tanto de la conexión normal como de migraciones. Logs en `logs/`. No se accedió a producción ni se insertó el caso personal enviado por el usuario.

## Verificación renderizada

Suite `third-parties-v2.spec.ts`, seis pares: 1440×900, 768×1024, 390×844 × claro/oscuro. Captura directorio, tabla de categorías, etiquetas, cada paso de alta y edición tras retirar un documento. Comprueba:

- Menú y retorno en móvil, sin pestañas duplicadas; importar/exportar solo en directorio.
- Clasificaciones múltiples y apellidos opcionales; avanzar/volver conserva lo escrito.
- Cliente con cédula y proveedor con NIT; DV separado, persona relacionada, dirección por código `CO`, resumen antes de crear.
- Solo el botón final crea; lectura y recarga conservan el documento vigente; edición permite reemplazarlo y muestra el historial.
- No hay overflow horizontal global; categorías y otros consumidores comparten la misma superficie.

Las suites de recuperación anteriores se adaptaron al asistente y al submenú y generan evidencia en este directorio. Incluyen errores, permisos, URL, foco, Tab/Shift+Tab, Escape, 320 px, zoom CSS/nativo 200%, historial, importación y descargas. El resultado de cada ejecución se registra en `results.md`; no se cuentan como aprobadas pasadas intermedias fallidas.

La revisión visual compara la matriz final con las capturas anteriores en `../ui-ux/`, y con Kivo documentado por el sistema de diseño. Las diferencias de superficie y navegación son la petición explícita del usuario. La evidencia del 22 de diciembre permanece histórica y no se usa para certificar esta versión por sí sola.

## Verificación backend

Pruebas de dominio: identidad singular, reemplazo atómico, historial append-only, clasificaciones repetidas/ausentes y documentos retirados. Regresión de apellidos y mensajes HTTP por campo.

Pruebas PostgreSQL: guardar/leer asociaciones sin modificar identidad, reemplazar el documento sin perder clasificaciones, rechazar acceso de otra empresa, rechazar entrada inválida sin insertar, apellidos opcionales y compatibilidad. Las pruebas de fundación ejercitan migraciones/reversión y los escenarios existentes de ciclo de vida.

Se regeneró OpenAPI después de ejecutar migraciones de todos los contextos en una base aislada. La compilación no sustituye la interacción ni la revisión visual; el registro final distingue pruebas unitarias, arquitectura, PostgreSQL, HTTP y navegador.
