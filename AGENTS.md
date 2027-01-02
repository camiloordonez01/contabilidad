# Instrucciones del proyecto

## Historial y documentos transaccionales

Toda funcionalidad que modifique información de la empresa registra y muestra su
[historial de cambios](backend/docs/change-history.md), aunque la solicitud no lo mencione.
Terceros conserva su historial actual hasta que se trabajen los cambios de ese módulo.

Antes de definir, especificar o implementar documentos de ventas o compras, o cualquier
documento que consuma cantidades de otro, leer
[documentos transaccionales](backend/docs/transactional-documents.md). Resolver con el usuario
sus pendientes aplicables; no habilitar rutas ni efectos sin política aprobada.

## UI y UX obligatorias

Antes de planificar, implementar o revisar cambios, consultar la
[constitución](.specify/memory/constitution.md) y las guías del área afectada.
Su principio VI aplica a todo cambio de interfaz, con o sin Spec Kit y aunque el
usuario solo describa funcionalidad de negocio. No esperar una petición adicional de UI/UX.

Para interfaces, aplicar la [política visual](frontend/docs/design-system/shadcnuikit.md)
y los patrones de [listados](frontend/docs/patterns/list-page.md) y
[formularios](frontend/docs/patterns/form-page.md). Reutilizar componentes y tokens existentes.
Definir recorridos, pantallas, estados, navegación, validación y comportamiento móvil.
Con Spec Kit, recoger estas decisiones y su trazabilidad en los artefactos de la feature.

Verificar la interfaz renderizada y registrar la evidencia visual y de interacción exigida
por la constitución y la [guía de verificación](frontend/docs/engineering/verification.md).
Los checks funcionales no acreditan conformidad visual. Informar las verificaciones
pendientes y no declarar completado el alcance de UI/UX sin evidencia.
