# Validación de T029–T034

Fecha: 2026-12-22. Alcance exclusivo: organización de terceros (US3). Node.js 24.18.1.

## Resultado

- T029: seis pruebas de dominio sobre nombres, ciclos, colisiones, rutas, cascadas, elegibilidad e histórico. Se verificó primero el fallo por ausencia de implementación.
- T030: entidades y políticas de categorías, etiquetas y asignaciones, con los campos de `data-model.md`.
- T031: creación, edición, movimiento, estado, eliminación y reemplazo atómico de asignaciones; autorización vigente, aislamiento empresarial y versiones.
- T032: adaptador TypeORM y nueve rutas HTTP. Se reutilizan los repositorios, migraciones, envolturas y manejo de errores existentes. El bloqueo por empresa usa la misma clave de los triggers de catálogo/asignación.
- T033: árbol y etiquetas, creación/edición, confirmación de estado/eliminación, asignación en la ficha, filtros con rutas y asociaciones deshabilitadas conservadas. Los conflictos conservan los valores pendientes hasta consultar los vigentes; los errores explican las restricciones.
- T034: ocho escenarios de integración con PostgreSQL real y cinco HTTP con autenticación real, además de seis pruebas de interfaz y un recorrido nuevo de Chromium.

Se corrigieron únicamente las rutas de T029–T032 en `tasks.md` para reflejar el nivel canónico `modules/third-parties` de `plan.md`. T035 y tareas posteriores siguen pendientes.

## Evidencia ejecutada

| Verificación | Resultado |
|---|---|
| Prerrequisitos de spec-kit y checklist `requirements.md` | PASS; 16/16 criterios |
| Backend `npm run typecheck` | PASS |
| Backend `npm test` | PASS; 35 suites, 291 pruebas |
| Backend `npm run test:architecture` | PASS; 3 suites, 40 pruebas |
| Integración: taxonomy, third-parties-foundation, third-parties-create, third-parties-lifecycle | PASS; 4 suites, 37 pruebas |
| HTTP e2e: taxonomy, third-parties-create, third-parties-lifecycle | PASS; 3 suites, 11 pruebas |
| ESLint del contexto `src/contexts/third-parties` y pruebas nuevas de integración/HTTP | PASS |
| Frontend `npm run lint` | PASS |
| Frontend `npm test` | PASS; 9 archivos, 44 pruebas |
| Frontend `npm run build` | PASS; TypeScript y Vite |
| Chromium: third-parties-taxonomy y third-parties-lifecycle | PASS; 2 recorridos |
| `git diff --check` | PASS |

Las suites PostgreSQL usan las bases temporales terminadas en `_test` del fixture del proyecto. Cubren rollback, creación concurrente de nombres equivalentes, versiones concurrentes y carrera entre asignar una hoja y crearle un hijo. Comprueban también conservación de vínculos, retiro en contactos deshabilitados, cascada y reactivación selectiva, restricciones por uso histórico, DTOs `422`, conflictos `409`, recursos ajenos y revocación de roles/sesiones.

Comandos de integración y HTTP, desde `backend/`, con `TEST_DATABASE_URL` de pruebas configurada:

```powershell
npm run test:integration -- --runTestsByPath tests/integration/taxonomy.integration-spec.ts tests/integration/third-parties-foundation.integration-spec.ts tests/integration/third-parties-create.integration-spec.ts tests/integration/third-parties-lifecycle.integration-spec.ts
npm run test:e2e -- --runTestsByPath tests/e2e/taxonomy.e2e-spec.ts tests/e2e/third-parties-create.e2e-spec.ts tests/e2e/third-parties-lifecycle.e2e-spec.ts
npx eslint src/contexts/third-parties tests/integration/taxonomy.integration-spec.ts tests/e2e/taxonomy.e2e-spec.ts
```

Desde `frontend/`:

```powershell
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
# En otra terminal:
npm run test:e2e -- e2e/third-parties-taxonomy.spec.ts e2e/third-parties-lifecycle.spec.ts
```

## Limitaciones ajenas al bloque

- El lint global del backend conserva siete errores previos en `backend/scripts/architecture.ts` (líneas 175–202; reglas `curly` y separación de sentencias). Ese archivo no se modificó. El contexto y las pruebas nuevas pasan ESLint.
- El lanzador de Playwright usa `pnpm dev`, que solicita una versión de Node `24.x.x` no disponible. Los dos recorridos pasaron iniciando Vite con npm y reutilizando el servidor, sin cambiar la configuración del proyecto.
- Vite advierte sobre un bundle compartido superior a 500 kB; el build termina correctamente.

No existe `.specify/extensions.yml`: no hay hooks previos ni posteriores que ejecutar. Los archivos de ignore existentes cubren las tecnologías detectadas; ambos paquetes son privados.
