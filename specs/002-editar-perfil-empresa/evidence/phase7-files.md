# Archivos de Phase 7

Inventario de los archivos editados para T067–T074. El workspace ya contenía cambios previos; esta lista no atribuye a Phase 7 todo el estado de Git.

| Archivo | Cambio |
| --- | --- |
| [backend/docs/http.md](../../../backend/docs/http.md) | Tres operaciones de perfil, multipart, permisos y errores. |
| [backend/docs/architecture.md](../../../backend/docs/architecture.md) | Composición acíclica, cálculo compartido, despliegue y reversión. |
| [Organizations README](../../../backend/src/contexts/organizations/docs/README.md) | Operación, migraciones por contexto, compensación y mantenimiento de logos. |
| [Permisos Identity](../../../backend/src/contexts/identity/docs/permissions.md) | Once concesiones y matriz de acceso al perfil. |
| [Controlador de perfil](../../../backend/src/contexts/organizations/modules/organizations/infrastructure/adapters/in/http/company-profile.controller.ts) | Corrección de metadatos Swagger: errores JSON del logo; descarga JPEG sin cambios. |
| [OpenAPI](../../../backend/artifacts/openapi.json) | Exportación local, 40 operaciones. |
| [Contrato OpenAPI del perfil](../../../backend/tests/architecture/company-profile-openapi.spec.ts) | Nueva suite: inventario, multipart, archivo binario, errores y operaciones anteriores. |
| [Persistencia inicial Identity](../../../backend/src/contexts/identity/tests/integration/initial-persistence.integration-spec.ts) | Revertir/reaplicar ambas migraciones de concesiones, revisiones y cuentas conservadas. |
| [Fixture HTTP](../../../backend/tests/e2e/http.e2e-spec.ts) | Registro del catálogo de mensajes de Organizations en la aplicación de prueba. |
| [Conflicto HTTP](../../../backend/tests/e2e/company-profile-conflict.e2e-spec.ts) | Dos separaciones de estilo exigidas por ESLint. |
| [Harness de navegador](../../../backend/tests/setup/identity-browser-harness.ts) | Concesiones completas para la cuenta principal de regresión y roles separados de edición/consulta. |
| [Arquitectura frontend](../../../frontend/docs/architecture.md) | Rutas actuales, composición y consumidores del perfil. |
| [README de capacidad](../../../frontend/src/modules/organizations/company-profile/README.md) | Catálogo, fuentes, acceso, fecha, versión disponible, adaptaciones y stories. |
| [Playwright simulado](../../../frontend/playwright.config.ts) | Excluir suites que requieren el entorno real. |
| [Playwright real](../../../frontend/playwright.real.config.ts) | Incluir todos los archivos de perfil; ejecución secuencial. |
| [Lectura navegador](../../../frontend/e2e/company-profile-read.spec.ts) | Seis capturas A con foco/tema/tamaño y restauración del viewport para terminar la sesión. |
| [Edición navegador](../../../frontend/e2e/company-profile-edit.spec.ts) | Escenario GET fallido/GET exitoso, texto vigente y selector exacto en conflicto. |
| [Regresión Terceros](../../../frontend/e2e/third-parties-corrective.spec.ts) | Seleccionar el aviso concreto de acceso denegado. |
| [Quickstart](../quickstart.md) | Configuraciones simulada/real, variables del proceso y preparación local. |
| [tasks.md](../tasks.md) | Recuperación desde copia real y cambios exclusivos de casillas acreditadas. |
| [Verificación](verification.md) | Comandos, versiones, resultados, fallos y trazabilidad de historias/FR/SC. |
| [UI/UX](ui-ux.md) | Matriz A–G y diferencias visuales abiertas. |
| [Usabilidad](usability.md) | Protocolo y plantilla sin resultados inventados; T073 abierta. |

Se añaden [comandos reproducibles](phase7-commands.ps1), [versiones](phase7-environment.txt), [constructor de hojas de revisión](build_phase7_review.py), fuente/prueba de recuperación del tablero, logs de ejecución y manifiestos con hashes. Las capturas Phase 4–6 se recapturaron en las rutas existentes; se añadieron `phase7-a-*.png`, las hojas de comparación y su manifiesto. Las suites de regresión también regeneran capturas bajo `specs/001-gestionar-terceros/evidence/`; no se modificaron sus reglas de negocio.

No se realizaron commits, cambios de dependencias ni migraciones nuevas de negocio en Phase 7.

## Continuación: resolución de pendientes técnicos

| Archivo | Cambio y validación |
| --- | --- |
| [PanelSidebar](../../../frontend/src/shared/components/panel-sidebar.tsx) | Un token de foreground accesible sobre el mismo fondo; primitiva del proveedor intacta. |
| [Decisión de contraste](../../../frontend/docs/design-system/avatar-contrast.md) | Colores resueltos, ratios, procedencia, consumidores y evidencia. |
| [Auditoría de consumidores](../../../frontend/e2e/company-profile-accessibility.spec.ts) | Matriz de 18 renders, luminancia WCAG y axe sin excepciones ni resultados incompletos. |
| [Tema estabilizado](../../../frontend/e2e/fixtures/settled-theme.ts) | Esperar tema efectivo y transiciones finitas antes de capturar. |
| [Recuperación](../../../frontend/e2e/company-profile-recovery.spec.ts) | Región completa sobre el pie, Tab/Espacio, seis capturas G y geometría registrada. |
| [Logo](../../../frontend/e2e/company-profile-logo.spec.ts) | Retirar la exclusión de contraste y esperar la restauración efectiva de foco al cerrar el diálogo. |
| [Operación local](../../../backend/docs/operations/legacy-local-identity-scope.md) y [SQL](../../../backend/docs/operations/legacy-local-identity-scope.sql) | Default compatible con guardas y comparación de filas; migraciones repetidas/exportación local aprobadas sin borrar datos. |
| [Comparador de renders](build_phase7_polish_review.py) | Hojas G antes/después y consumidores del avatar a partir de PNG originales. |

También se actualizan la arquitectura backend, README de la capacidad, estados finales de verificación/UI/UX y la confirmación de ausencia de participantes en usabilidad. Se conservan doce capturas previas, 18 capturas adicionales de consumidores y registros de operación local. T072 pasa a completada; únicamente T073 permanece abierta. No se añadieron funciones de negocio ni se hicieron commits.
