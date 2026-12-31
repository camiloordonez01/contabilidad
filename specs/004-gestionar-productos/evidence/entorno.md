# Entorno aislado · bloque 01

Fecha: 2026-12-29. Datos exclusivamente locales y sintéticos. Sin credenciales en esta evidencia.

## Estado y herramientas

- Raíz en `feature/branches`; feature resuelta por `check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks`: `specs/004-gestionar-productos`.
- Checklist `requirements.md`: 16/16 satisfechos; no se modificó.
- Backend y frontend sin modificaciones al iniciar. Cambio ajeno en `infrastructure/README.md`, conservado.
- Durante la preparación los HEAD de backend/frontend pasaron de `4e7221e`/`10c8b38` a `c695e45`/`761b915` (merges externos). `git diff --stat` entre ambos pares no presenta cambios de archivos. Esta sesión no creó commits ni cambió ramas.
- Node `v24.18.1`, npm `11.16.0`, pnpm `11.20.0`, Docker `29.9.2`, motor Linux.
- El shim global de pnpm falla por NVM sin versión activa. Alternativa verificada: `npm exec --yes --package=pnpm@11.20.0 -- pnpm <argumentos>`, sin alterar la configuración global.

## Instalación y servicios comprobados

| Control | Resultado |
| --- | --- |
| Backend `npm ci` | Salida 0, 858 paquetes instalados. Avisos previos de dependencias obsoletas y auditoría: 29 moderados, 9 altos, 2 críticos. No se ejecutó `audit fix` ni se cambiaron dependencias. |
| Frontend `pnpm install --frozen-lockfile` mediante npm exec | Salida 0, lockfile respetado. |
| `pnpm exec playwright install chromium` mediante npm exec | Salida 0. |
| PostgreSQL local | `contabilidad-postgres-1`, puerto loopback 55432, base `contabilidad_local`, PostgreSQL 18.6. |
| PostgreSQL de pruebas | `contabilidad-postgres-test-1`, puerto loopback 55433, base `contabilidad_test`, PostgreSQL 18.6; nombre terminado en `_test`, contenedor saludable. |
| `npm run db:test:up` | Salida 0; se reutilizó exclusivamente el servicio aislado de este proyecto. |
| `npm run storage:test:up` | Salida 0, Garage de pruebas preparado en loopback 53900, almacenamiento temporal. |
| `npm run storage:local:up` | Salida 0, Garage local preparado en loopback 43910. |
| `APP_ENV=local; npm run migration:show -- --context identity` | Salida 0; cuatro migraciones previas ejecutadas, ninguna pendiente. |
| `APP_ENV=local; npm run migration:run -- --all` | Salida 0; organizations, identity y third_parties sin migraciones pendientes. Inventory aún no existe: su registro corresponde a T009. |
| `npm run start:dev` | Compilación con 0 errores; Swagger `http://127.0.0.1:3000/api/docs` responde 200. |
| `pnpm dev --host 127.0.0.1 --port 5173 --strictPort` mediante npm exec | Vite 8.3.8 inicia; `http://127.0.0.1:5173/` responde 200. |

## Precisiones de ejecución

- Para la CLI de migraciones fue necesario establecer `APP_ENV=local` antes de invocarla. Sin esa variable falla con `APP_ENV must be local, qa, staging or production`; registrar esta precondición al repetir los comandos de quickstart.
- `migration:show` admite `--context`, no `--all`; el intento diagnóstico con `--all` fue rechazado sin ejecutar migraciones. `--all` se comprobó con `migration:run`.
- Las contraseñas de los contenedores existentes se recuperaron únicamente en memoria del proceso para Compose. No se imprimieron ni guardaron y se preservó `backend/.env`.
- Los otros contenedores y proyectos del equipo no se modificaron. Las suites de datos deben continuar en serie y usando `TEST_DATABASE_URL` con destino `_test`.
- La comprobación de arranque no sustituye las suites T005–T007 ni las verificaciones visuales T003.
