# Guía rápida de validación

## Prerrequisitos

- Node >=24.11 y <25, npm y dependencias del proyecto disponibles.
- PostgreSQL de integración configurado para backend.
- Variables de sesión, almacenamiento y base de datos usadas por el proyecto.
- Dependencias instaladas en backend y frontend.

## Preparar el entorno

Desde backend:

    pnpm typecheck
    npm run migration:show -- --context third_parties
    npm run migration:run -- --context third_parties

Desde frontend:

    pnpm typecheck
    pnpm test

La migración nueva debe detenerse con un reporte si encuentra una ficha con varios documentos sin documento canónico seleccionado. No continuar con una selección automática.

## Validación automatizada

Backend:

    pnpm test
    pnpm test:architecture
    pnpm test:integration
    pnpm test:e2e
    pnpm build

Frontend:

    pnpm check
    pnpm build
    pnpm build-storybook
    pnpm test:e2e

Comprobar especialmente:

- unicidad por empresa incluyendo contactos deshabilitados;
- una sola identificación vigente por tercero;
- reemplazo atómico e historial;
- conflicto de versión y carreras simultáneas;
- rechazo de classificationIdentifications, identifications[] y la hoja Identificaciones adicionales;
- idempotencia de confirmación y reanudación de importaciones.

## Escenario manual de ficha

1. Crear una persona natural con un documento y seleccionar Cliente y Proveedor.
2. Verificar que la ficha muestra una sola sección Documento de identidad y las dos clasificaciones.
3. Intentar agregar un segundo documento o seleccionar documentos distintos por clasificación; comprobar el error de validación.
4. Editar el documento por otro libre y confirmar. Verificar que las clasificaciones se conservan y que el historial registra actor, instante, anterior y nuevo.
5. Intentar reemplazarlo por el documento de otra ficha; comprobar 409 y ausencia de cambios.
6. Intentar retirar el único documento sin reemplazo; comprobar rechazo.
7. Reutilizar el documento anterior en una nueva ficha después del reemplazo; comprobar que la búsqueda devuelve solo al nuevo titular.

## Escenario manual de importación

1. Descargar la plantilla; verificar que contiene únicamente Contactos.
2. Preparar 100 filas: 80 válidas y 20 inválidas, incluyendo un documento duplicado y un DV incorrecto.
3. Revisar el archivo y comprobar que no crea contactos antes de confirmar.
4. Confirmar, verificar 80 altas y descargar Errores con fila, campo y motivo.
5. Presentar un archivo con Identificaciones adicionales; comprobar rechazo estructural 422.
6. Interrumpir las altas, comprobar tres reintentos automáticos y reanudar solo las filas pendientes.
7. Repetir confirmación o reanudación; comprobar que no duplica altas.

## Escenario de migración heredada

1. Cargar o conservar una ficha de prueba con dos documentos vigentes.
2. Ejecutar la migración nueva y comprobar que produce un caso pendiente, sin escoger uno automáticamente.
3. Seleccionar explícitamente el documento canónico, registrar la decisión auditable y completar la migración.
4. Verificar que la ficha queda con un solo documento vigente, que los documentos retirados no se pierden del historial y que la identidad liberada puede reutilizarse.

## Verificación UI/UX

Revisar alta, edición, detalle, historial, importación, exportación y estados de conflicto en:

- escritorio 1440×900;
- tablet 768×1024;
- móvil 390×844;
- tema claro y oscuro;
- teclado, foco, etiquetas y contenido largo.

Comprobar que la navegación y los filtros se conservan al recargar y usar Atrás/adelante, que el formulario no pierde el borrador ante errores y que no existe ningún selector de documento por clasificación. Registrar capturas y resultados según frontend/docs/engineering/verification.md y el contrato UI/UX de la feature.

## Ejecución reproducible del cambio singular

1. Preparar PostgreSQL local y `TEST_DATABASE_URL` hacia una base cuyo nombre termine en `_test`. Las fixtures crean bases independientes y nunca deben recibir la base de aplicación.
2. En backend, ejecutar `npm run storage:test:up` para el Garage aislado de pruebas. Luego `npm run verify:all`: tipos, ESLint, formato, unitarias, arquitectura, integración PostgreSQL/Garage, HTTP e2e y builds.
3. En frontend, ejecutar `npm run typecheck`, `npm run lint`, `npm test`, `npm run build` y `npm run test:e2e -- --workers=2`. Las suites singular, corrective, polish, recovery y v2 escriben evidencia nueva; la suite de identidad real y zoom nativo declara sus requisitos de entorno.
4. Si un shim de pnpm no encuentra Node, usar los scripts npm o invocar con el Node del proyecto los entrypoints locales de TypeScript, Jest, Vitest, Vite y Playwright. La validación actual registra los comandos realmente ejecutados.

La prueba `single-current-identification.integration-spec.ts` instala el esquema heredado, crea dos documentos, comprueba el bloqueo, guarda una elección explícita y ejecuta la migración en una transacción. Verifica valores retirados, historial inmutable, unicidad y que una ficha deshabilitada tampoco pueda quedar sin documento. No ejecutar esta preparación sobre la base de aplicación.

Para una migración operativa con ambigüedad, crear previamente la tabla de resolución con el DDL inicial de `1800000000004-SingleCurrentIdentification.ts`, en una transacción de preparación. Registrar una fila por ficha con company_id, third_party_id, identification_id vigente de esa misma ficha, actor_id autorizado y motivo. La preparación es necesaria porque el runner revierte la creación de la tabla si el preflight falla. Las fichas sin documento requieren corrección previa; no se inventa uno. Ejecutar después `npm run migration:run -- --context third_parties`. El despliegue de la aplicación ocurre después de la migración y no está incluido en esta validación.

El informe de errores conserva Contactos corregible y la hoja Errores (FR-022). Copiar las filas corregidas a una plantilla antes de cargar de nuevo: el parser de entrada rechaza hojas adicionales. La plantilla y la exportación contienen únicamente Contactos.

Ver [UI/UX vigente](ui-ux.md) y [evidencia e informe de ejecución](evidence/single-identity/README.md). Las capturas anteriores al cambio de documento único son históricas.
