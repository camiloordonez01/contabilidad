# Feature Specification: Gestión de sedes

## Objetivo

Permitir que una compañía cree y administre varias sedes, y que las personas usuarias elijan entre toda la compañía o una sede desde la cabecera del menú principal.

## Historias

### Historia 1: Administrar sedes

Como persona con permiso de administración, quiero crear, editar, activar y desactivar sedes con nombre y dirección para mantener la estructura física de la compañía.

### Historia 2: Consultar sedes

Como persona autorizada de la compañía, quiero consultar sus sedes activas para elegir el contexto de trabajo.

### Historia 3: Elegir contexto

Como persona usuaria, quiero seleccionar Toda la compañía o una sede desde el selector superior del sidebar para conservar el contexto mientras navego.

## Requisitos

- La sede pertenece exactamente a una compañía.
- Nombre y dirección son obligatorios.
- No se permiten nombres duplicados dentro de la misma compañía.
- Una sede puede estar activa o inactiva.
- Desactivar una sede conserva sus referencias históricas.
- Toda la compañía se representa con `branchId: null`.
- La selección se persiste por compañía en `localStorage`.
- Los módulos aún no segmentados conservan sus datos de compañía y muestran un aviso al seleccionar una sede.
- El servidor valida siempre actor, permiso, compañía y pertenencia de la sede.

## Criterios de aceptación

- Una persona autorizada puede listar sus sedes y elegir una sede activa.
- Una persona con permisos de escritura puede crear, editar y desactivar sedes.
- Una compañía no puede leer ni modificar sedes de otra compañía.
- El selector funciona en sidebar abierto, colapsado, móvil y con teclado.
- Una selección inválida vuelve a Toda la compañía.
