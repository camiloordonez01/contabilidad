# Resultados · revisión del 23 de diciembre de 2026

T072–T077 implementadas y verificadas. La revisión sustituye la presentación anterior en los puntos solicitados por el usuario. [Cambios y trazabilidad](README.md), [galería](gallery.html), [comparación de seis pares](review-board.jpg) y [manifiesto de 249 capturas](captures.json).

## Ejecuciones finales

| Verificación | Resultado | Evidencia |
|---|---|---|
| Frontend `pnpm check` | Aprobado: formato, ESLint sin advertencias, TypeScript, 47 pruebas en 10 archivos y referencias documentales | [Log](logs/terceros-v2-front-check.log) |
| Frontend `pnpm build` | Aprobado | [Log](logs/terceros-v2-front-build.log) |
| Componentes `pnpm build-storybook` | Aprobado; advertencia de tamaño de chunks, sin error de compilación | [Log](logs/terceros-v2-storybook.log) |
| Navegador `E2E_PORT=5191 pnpm test:e2e --workers=2` | 41 aprobadas, 5 omitidas; servidor Vite independiente | [Log](logs/terceros-v2-isolated-e2e.log) |
| Zoom nativo Chromium `RUN_NATIVE_ZOOM=1 E2E_PORT=5191 pnpm test:e2e e2e/third-parties-native-zoom.spec.ts --workers=1` | 1 aprobada; DPR 2, ancho CSS 720 sobre viewport 1440, formulario y pie accesibles | [Log](logs/terceros-v2-native-zoom.log) |
| Foco dirigido al cerrar/descartar | 2 aprobadas; además incluidas en la suite final de navegador | [Log](logs/terceros-v2-focus.log) |
| Backend `npm run verify` | Aprobado: tipos, lint, formato, 305 unitarias, 42 de arquitectura y build | [Log](logs/terceros-v2-back-verify.log) |
| Integración PostgreSQL: clasificación/documentos, foundation y lifecycle | 29 aprobadas en 3 suites, incluida migración/backfill | [Log](logs/terceros-v2-final-integration.log) |
| HTTP Nest/PostgreSQL: lifecycle y create | 6 aprobadas en 2 suites | [Log](logs/terceros-v2-http-e2e.log) |
| Migraciones de contextos en PostgreSQL aislado | Aprobadas | [Log](logs/terceros-v2-migration-cli.log) |
| Exportación OpenAPI | Aprobada, contrato regenerado | [Log](logs/terceros-v2-openapi.log) |
| Migración aditiva local de `third_parties` | Aplicada `ClassificationDocuments1800000000003` a `localhost:55432/contabilidad_local`, tras comprobar ambas URLs | [Log](logs/terceros-v2-local-migration.log) |

Los cambios finales en pruebas HTTP/integración se verificaron con sus suites y lint/formato específicos después de `npm run verify`; no hubo cambios posteriores en el código de aplicación del backend. El último ajuste del frontend solo trasladó la validación de la ruta temporal fuera de `finally` en la prueba de zoom; se repitieron `check`, ambos builds y zoom nativo. La suite completa de 41 pruebas corresponde al mismo código de aplicación final.

## Interfaz observada

Se revisó la comparación renderizada de escritorio 1440×900, tablet 768×1024 y móvil 390×844, en claro y oscuro. Las 48 capturas específicas de esta revisión cubren directorio, categorías, etiquetas, los cuatro pasos del alta y edición tras retirar un documento. Las demás capturas registran estados alternativos, jerarquías, recuperación y zoom.

- Categorías: filas agrupadas por padre, expansión, rutas largas y acciones; una sola superficie compartida con directorio y etiquetas.
- Navegación: submenú, retorno desde importación, URL y permisos; sin pestañas de sección duplicadas.
- Alta: clasificación con explicación, apellidos opcionales, validación corregible, foco inicial, avanzar/volver, selección de país por código, persona relacionada y revisión previa. Solo la acción final crea.
- Documentos: cliente con cédula y proveedor con NIT; respuesta anidada real adaptada a la ficha; asignaciones conservadas tras lectura, recarga, edición y retirada revisable.
- Interacción: teclado, cierre/descartado y retorno de foco, contenido largo, móvil de 320 px y reflujo al 200%, además del zoom nativo separado.
- Recuperación: error de campo, duplicado, conflicto de versión, acceso denegado, consulta fallida, respuesta perdida y reanudación de importación según las suites de estados. No se deduce conformidad visual de las pruebas unitarias.

## Datos, límites y pendientes reales

Las pruebas de navegador de terceros usan datos sintéticos y respuestas controladas; las suites HTTP/integración usan Nest y PostgreSQL reales aislados. La regresión de apellidos reproduce la contradicción del caso enviado sin almacenar sus datos personales. Los índices de documento se resuelven en servidor a IDs propios del tercero; se comprueban cobertura, duplicados, vigencia, autorización y reversión ante errores.

Cuatro pruebas de identidad real quedaron omitidas en la suite general por no proporcionar `TEST_DATABASE_URL` a esa ejecución; pertenecen al harness de identidad con origen fijo 5173. No se declaran verificadas por esta ejecución. La quinta omisión fue el zoom nativo, ejecutado y aprobado por separado. Por tanto, se ejecutaron 42 escenarios de navegador distintos, sin sumar nuevamente los dos de foco.

No se repitió aquí la prueba del worker real con 5.000 filas; su evidencia previa permanece histórica. La recuperación de interfaz se verificó con fixtures. Excel conserva su formato vigente: no exporta/importa asociaciones explícitas por clasificación; al importar se utiliza el documento principal. La API anterior también conserva respaldo al principal cuando no aporta asociaciones.

No hay tareas correctivas abiertas dentro de las seis peticiones acordadas. No se ejecutó despliegue a producción. La base local conserva la migración. Se detuvo el contenedor aislado `contabilidad-terceros-ui-v2-test` y se eliminó el archivo temporal de conexión; los logs archivados no contienen la URL ni la contraseña de PostgreSQL.
