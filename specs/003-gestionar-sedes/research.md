# Decisiones de diseño

- El nombre técnico es `branches`; la interfaz usa “Sedes”.
- “Sin sede” significa Toda la compañía y se transporta como `branchId: null`.
- El alcance seleccionado no forma parte de la sesión de identidad.
- La selección se guarda por compañía en `localStorage`.
- Las personas con lectura pueden consultar sedes. Las mutaciones exigen permisos específicos.
- Los módulos existentes no se filtran todavía por sede y muestran un aviso contextual.
- El selector usa búsqueda y paginación para soportar un número indefinido de sedes.
