# Investigación de Perfil empresa

Fase 0 · 2026-12-27 · [Especificación](spec.md)

## 1. Propiedad del perfil y dirección de dependencias

**Decisión.** Extender el agregado de Organizations en `modules/organizations`. Publicar la ficha mediante el módulo completo en la raíz de la aplicación. Mantener la entrada de consultas internas limitada a identidad y nombre. Incorporar al implementar una decisión complementaria al [ADR 0008](../../backend/docs/adr/0008-public-capability-modules.md) para registrar la nueva superficie HTTP y actualizar las guías que hoy describen la ausencia de administración.

**Fundamento.** La [entidad actual](../../backend/src/contexts/organizations/modules/organizations/domain/entities/organization.entity.ts) ya posee el nombre y la identidad estable. Identity consume `OrganizationsQueryModule`. Solo el módulo completo de Organizations necesita `IdentityAccessModule`. Separar ambos árboles permite probar la composición sin ciclos y conservar los contratos mínimos.

**Alternativas.** Guardar la ficha en Identity duplicaría la propiedad del nombre. Una nueva entrada Nest pública carece de consumidor. El perfil empresarial no se incorpora a los datos del usuario.

## 2. Permisos y compatibilidad de despliegue

**Decisión.** Introducir `organizations.profile.read` y `organizations.profile.update` en [PERMISSIONS](../../backend/src/contexts/identity/contracts/permissions.ts), separados de `PROFILE_PERMISSIONS`. Para ambos roles iniciales conceder los dos por migración. Exigir lectura en los tres casos de uso y además edición al escribir. Comparar empresa efectiva y solicitada. Consumir `ACCESS_VERIFIER` para autenticar y `CURRENT_ACCESS` para resolver permisos vigentes mediante adaptadores locales. Revalidar antes de escribir tras preparar el archivo y esperar el bloqueo. Identity conserva su propia transacción.

**Fundamento.** La [última migración de permisos](../../backend/src/contexts/identity/infrastructure/persistence/migrations/1798329600000-AddThirdPartyPermissions.ts) ya añade siete códigos de terceros al par personal. El [esquema de sesión](../../frontend/src/modules/identity/session/model/contracts.ts) ya reconoce los nueve permisos vigentes, dos personales y siete de Terceros. Ampliar primero el consumidor con los dos códigos empresariales y comprobar que acepta tanto las respuestas previas como las ampliadas. Verificar también los esquemas de salida y la política de superadministrador. Un nombre de rol no implica acceso.

**Alternativas.** Reutilizar los permisos personales daría facultades sobre recursos compartidos. Confiar en el menú deja sin protección las operaciones directas. Otorgar los permisos antes de actualizar los consumidores puede invalidar sesiones.

## 3. Datos fiscales y normalización

**Decisión.** Conservar el NIT como texto. Compartir únicamente el cálculo puro del dígito colombiano tras documentar el acuerdo de Organizations y Terceros en las dos guías conforme al [criterio del núcleo compartido](../../backend/src/shared-kernel/README.md). El equipo de dominio de Terceros mantiene la regla con revisión conjunta de Organizations. Usar los mismos vectores de prueba en los dos consumidores y en la vista previa. Mantener validación de entrada, errores y formato en sus propietarios.

**Fundamento.** [nitCheckDigit](../../backend/src/shared-kernel/tax-identification/nit-check-digit.ts) se comparte como operación pura sobre 1–15 cifras válidas, sin importar modelos, excepciones ni adaptadores privados. `isUuid` vive junto a los identificadores puros del shared kernel para que los casos de uso no contengan regex de formato. Documentar ambos conceptos en arquitectura. El servidor deriva el resultado siempre.

**Alternativas.** Copiar el cálculo backend facilitaría divergencias. Aplicar todas las reglas de un tercero cambiaría la validación de teléfono y la opcionalidad del documento empresarial.

## 4. Una escritura y recuperación verificable

**Decisión.** Una sola petición de actualización con versión esperada, identificador de cambio y propuesta completa. Bloqueo de la fila de empresa dentro de la transacción de Organizations. Guardar textos, referencia de logo, identificador y versión en la misma operación. Tras perder la respuesta, consultar primero. La ficha devuelve el identificador opaco del último cambio confirmado para reconocer incluso una sustitución de logo con imagen normalizada.

**Fundamento.** Dos editores pueden partir de la misma versión. El segundo debe poder comparar su propuesta con la ficha vigente. Un identificador de cambio generado por el cliente sirve para correlación, nunca para acceso, deduplicación global o autorización. La versión sigue siendo obligatoria y limita la aplicación a una sola vez.

**Alternativas.** Dos peticiones independientes permiten cambios parciales. Un instante de actualización no expresa el orden tan claramente como una revisión monotónica. Comparar bytes del original y el JPEG procesado produce diferencias aunque se haya guardado correctamente.

## 5. Archivos y compensación

**Decisión.** Reutilizar [almacenamiento gestionado](../../backend/docs/adr/0005-managed-files-and-maintenance.md) con un único puerto para `organizations/logos/`, independiente de avatares. Adoptar la [configuración de imagen existente](../../backend/src/platform/storage/README.md) para JPEG y PNG, 2 MiB de entrada, 16 millones de píxeles como límite técnico explícito, encaje en 512 × 512 sin ampliar, JPEG calidad 85 sobre blanco y 2 MiB de lectura. Avisar de la normalización en la vista previa. Reservar el archivo antes de publicar la referencia y reconciliar huérfanos.

**Fundamento.** PostgreSQL y Garage no comparten transacción. Las claves inmutables permiten que un lector autorizado vea la última imagen confirmada mientras se prepara la siguiente. El patrón de [carga de avatar](../../backend/src/contexts/identity/modules/account/application/use-cases/upload-avatar.use-case.ts) muestra cómo resolver el resultado incierto de la confirmación sin borrar una referencia válida.

**Alternativas.** Sobrescribir una clave compartida expone cambios antes de confirmar. Una URL pública eludiría la autorización. Preservar transparencia exigiría otra política de salida en el procesador compartido.

## 6. Composición de pantalla y estado local

**Decisión.** Usar `/settings/company-profile` en el [router](../../frontend/src/app/router.tsx) y un grupo del [menú de área](../../frontend/src/pages/area-navigation.tsx). Una sola ficha con edición contextual mediante panel lateral. Mantener base, propuesta y versión vigente separadas en memoria. La imagen se selecciona localmente y se envía al guardar.

**Fundamento.** El [patrón de formularios](../../frontend/docs/patterns/form-page.md) y la [referencia Kivo](../../frontend/docs/design-system/kivo.md) ya cubren panel, foco y agrupación. La ficha es única. Los controles de listado carecen de una colección que filtrar. Una reconsulta no debe destruir una propuesta.

**Alternativas.** Editar sobre «Mi perfil» confunde propiedad y permisos. Subir el logo inmediatamente impediría descartar todo el formulario.

## Resultado

Quedan elegidos el propietario, la política de acceso, la estrategia de migración, la consistencia del logo, la detección de conflictos y la composición visual. La [especificación](spec.md) recoge el límite de píxeles y el fondo blanco. El [contrato HTTP](contracts/company-profile.md) establece los resultados del guardado y la clasificación de fallos.
