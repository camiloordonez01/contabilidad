# Procesamiento asíncrono reutilizable

**Restricción de arquitectura acordada el 2026-12-21** para la [primera etapa de terceros](spec.md#clarifications). Aplica al plan, las tareas y la verificación de la entrega. Sigue el principio I de la [constitución](../../.specify/memory/constitution.md) y los límites de la [arquitectura del backend](../../backend/docs/architecture.md).

## Alcance de la primera entrega

Implementar un mecanismo reutilizable de ejecución en segundo plano. Su primer uso será la importación de terceros, tanto en la validación previa como en el procesamiento de las altas confirmadas. La confirmación del usuario separa ambas fases. El mecanismo debe permitir incorporar otros trabajos sin depender del módulo de terceros ni del formato Excel.

## Puerto estable y adaptadores sustituibles

- La aplicación solicita trabajo mediante un puerto de salida estable. Su contrato expresa la identidad del trabajo, la operación solicitada, la referencia a los datos necesarios y el resultado de aceptar o rechazar la solicitud. Debe poder correlacionarse un reintento con el mismo trabajo y distinguir la validación de la ejecución confirmada.
- El adaptador de infraestructura resuelve cómo programar y entregar el trabajo. Una cola es una alternativa posible. El contrato y los casos de uso quedan libres de tipos, errores y opciones particulares del proveedor.
- El procesamiento vuelve a entrar por los casos de uso de la aplicación. Terceros conserva las reglas de validación, autorización vigente por empresa, confirmación, prevención de duplicados y generación de resultados. Usar una referencia al trabajo para recuperar su contexto autorizado. Evitar transportar credenciales o el contenido del libro en el mensaje de ejecución.
- Cambiar el mecanismo requiere sustituir el adaptador y su configuración de conexión. Deben permanecer intactos el puerto, el dominio, los casos de uso y los consumidores del contrato. Cada trabajo conserva su empresa y su fase. Una entrega repetida no puede producir una segunda alta ni convertir una validación en una confirmación.

## Recuperación de importaciones

La aplicación define qué se puede reintentar y el límite acordado en FR-027 y FR-028. El adaptador traduce los fallos técnicos a resultados conocidos por el puerto. Cambiar de proveedor debe mantener el mismo límite de tres reintentos automáticos tras el intento inicial, sin sumar intentos por políticas superpuestas. Los errores de datos y las denegaciones de acceso quedan fuera de esa política.

El progreso y los resultados por contacto deben sobrevivir a la interrupción del trabajo. Una reanudación recupera la fase y la confirmación existentes. Si se interrumpe la comunicación después de guardar una ficha, el trabajo reconoce el alta ya realizada y la cuenta una sola vez. Dos solicitudes simultáneas de reanudación deben continuar una sola ejecución.

## Evidencia exigida al planificar y verificar

1. Probar el mismo contrato con el adaptador de la entrega y un adaptador de prueba. Verificar aceptación, rechazo, identificación del trabajo y entrega repetida sin modificar el puerto ni la lógica de importación.
2. Ejecutar un segundo tipo de trabajo de prueba sin datos ni dependencias de terceros para comprobar la reutilización. No se exige incorporar otro módulo de negocio.
3. Comprobar con el adaptador real que salir de la pantalla durante cada fase permite consultar después el resultado, que no se crean contactos sin confirmación y que se respeta el aislamiento entre empresas.
4. Verificar con ambos adaptadores los límites y la recuperación de [SC-007 y SC-008](spec.md#measurable-outcomes). Simular la pérdida de respuesta tras la ficha 3.000 de 5.000, agotar los tres reintentos y reanudar manualmente. Deben completarse las 2.000 pendientes sin volver a crear ni rechazar las anteriores.
5. Interrumpir la validación antes de confirmar y comprobar que la recuperación conserva la revisión sin crear contactos. Verificar que un error de datos o un permiso revocado genera cero reintentos automáticos.

La elección del proveedor corresponde a la planificación técnica.
