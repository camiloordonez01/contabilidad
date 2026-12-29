# Validación de gestión de sedes

## Recorridos

1. Entrar con lectura y consultar la pantalla de Sedes.
2. Crear una sede válida y verificar que aparece en el selector.
3. Intentar crear un nombre duplicado y comprobar el error visible.
4. Editar la dirección con una versión actual.
5. Desactivar la sede y comprobar que desaparece del selector.
6. Seleccionar una sede, navegar a Terceros y verificar el aviso de alcance no soportado.
7. Recargar y comprobar la persistencia por compañía.
8. Probar acceso a una compañía o sede ajena.

## Checks

Backend `npm run verify` y pruebas de base/e2e con base aislada. Frontend `pnpm check`, `pnpm build`, `pnpm build-storybook` y `pnpm test:e2e` según el entorno disponible.
