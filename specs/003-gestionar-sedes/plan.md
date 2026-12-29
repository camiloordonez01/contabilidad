# Plan: Gestión de sedes

La capacidad vive en Organizations. El backend expone CRUD protegido y el frontend añade un módulo de sedes, un estado global de alcance y un selector reutilizable mediante `PanelSidebar`.

## Cambios

- Migración `organizations.branches` con versión y estado.
- Permisos explícitos `organizations.branches.*`.
- Casos de uso y controladores HTTP bajo Organizations.
- Pantalla `/settings/branches` con listado y formulario lateral.
- Selector superior con Toda la compañía y sedes activas.
- Aviso para módulos que todavía operan a nivel de compañía.

## Restricciones

- No crear una sede por defecto.
- No asignar usuarios a sedes en esta versión.
- No borrar sedes físicamente.
- No introducir lógica de negocio en `shared/ui/sidebar.tsx`.

## Verificación

Backend `npm run verify` y suites de integración/e2e pertinentes. Frontend `pnpm check`, build, Storybook y e2e según cambios de UI y rutas. La revisión visual cubre escritorio, móvil, claro, oscuro, teclado y foco.
