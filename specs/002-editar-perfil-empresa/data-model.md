# Modelo de datos y consistencia

[Plan](plan.md) · [Contrato HTTP](contracts/company-profile.md) · [Decisiones](research.md)

## Empresa y perfil único · FR-002–FR-008, FR-012–FR-014

La fila actual de `organizations.organizations` es el agregado y el límite de escritura. Una empresa tiene exactamente un perfil y cero o un logo vigente. La relación cuenta–empresa de Identity continúa intacta. Las lecturas internas simples y por lote mantienen su proyección de identificador y nombre. No introducir una ficha de tercero, otra empresa ni una segunda fuente del nombre.

| Atributo | Persistencia propuesta | Invariante |
|---|---|---|
| id | uuid, clave primaria existente | Inmutable. No editable ni sustituible mediante el cuerpo de la petición. |
| name | varchar(120) existente | Obligatorio, sin extremos en blanco, 1–120 puntos de código Unicode. |
| nit | varchar(15), admite nulo | De 1 a 15 cifras ASCII, sin separadores ni dígito de verificación. Conservar ceros iniciales. |
| verificationDigit | Derivado, sin columna | Cadena de un dígito según el NIT o nulo si falta. Ejemplo de Terceros, `800197268` produce `4`. |
| address, city | varchar(200), varchar(100), admiten nulo | Independientes, longitud en puntos de código tras limpiar. |
| phone | text, admite nulo | Al menos una cifra. Solo cifras, espacios, guiones, paréntesis y un signo + opcional al inicio. |
| email | text, admite nulo | Una arroba, parte local no vacía, dominio con dos o más partes no vacías separadas por puntos, sin espacios. |
| logo_key | text, admite nulo | Referencia privada, exclusiva, inmutable por objeto. Solo procede de una preparación confirmada. |
| version | bigint, obligatorio, inicial 1 | Mayor que cero. Incremento único por modificación efectiva. Viaja como cadena decimal. |
| last_change_id | uuid, admite nulo | Nulo en la versión inicial. Identificador de la última propuesta aplicada. Nunca sustituye la versión. |
| created_at, updated_at | timestamptz existentes | Preservar creación. Actualización UTC al cambiar, nunca anterior a creación ni a la actualización previa. |

Normalizar extremos de todos los textos. Un opcional vacío se convierte en nulo. En el NIT admitir grupos de cifras separados por puntos o espacios internos. Rechazar guiones, letras o separadores sin cifras a ambos lados antes de eliminarlos. Derivar el dígito después de normalizar. Los demás textos conservan mayúsculas, acentos y espacios internos. Sin unicidad global de NIT, correo o nombre. No introducir restricciones del directorio de terceros sobre empresas.

`OrganizationEntity` reconstruye y protege invariantes. Un objeto de valor del perfil agrupa los datos opcionales. Mantener métodos explícitos para crear, restaurar y aplicar cambios, con instante suministrado por el caso de uso. Separar entidad, modelo decorado y mapper estático. Las lecturas mínimas no exponen estado extendido. Dominio rechaza estado inválido y aplicación distingue validación, ausencia, denegación y conflicto.

## Autorización · FR-001–FR-003, FR-012

| Concesiones efectivas sobre la empresa propia | Ficha y logo | Guardado |
|---|---|---|
| Ninguna o solo permisos personales | Denegado | Denegado |
| Solo edición empresarial | Denegado | Denegado |
| Solo lectura empresarial | Permitido | Denegado |
| Lectura y edición empresarial | Permitido | Permitido |

Sin sesión válida se rechaza cualquier acceso. Con otra empresa, denegar antes de buscarla. Los permisos se asocian a roles en Identity. La versión de la ficha y `roleRevision` evolucionan por separado. No copiar permisos, usuarios ni sesiones a Organizations. El punto de autorización de la escritura es la última consulta vigente bajo bloqueo, antes de modificar. La lectura de Identity se resuelve en su transacción independiente.

## Propuesta y cambios de estado · FR-007–FR-010, FR-014

1. **Consulta.** Leer la instantánea autorizada con versión y presencia de logo. En la edición guardar una base inmutable, una propuesta local y, cuando haya conflicto, otra instantánea vigente. No persistir borradores en el navegador.
2. **Preparación.** Validar actor, alcance, propuesta y acción de imagen. Para `keep` mantener la referencia de la fila. Para `remove` proponer nulo. Para `replace` validar y preparar primero una clave nueva mediante `FileStoragePort.prepare`. Un fallo antes de confirmación no publica datos.
3. **Escritura.** Dentro de una transacción de Organizations bloquear por id, volver a comprobar acceso, existencia y versión. Si difiere, finalizar con conflicto sin actualizar. Si coincide y la propuesta normalizada no cambia nada, devolver la ficha actual sin incrementar versión. Una sustitución válida crea una referencia nueva. Actualizar todos los campos, referencia, instante, versión e identificador de cambio conjuntamente. Confirmar antes de devolver éxito.
4. **Confirmación y limpieza.** Tras confirmar, retirar la clave anterior solo si cambió y quedó sin referencia. Un fallo de limpieza no revierte ni invalida el éxito. Tras rechazo confirmado retirar la nueva clave sin referencia. Si el resultado de la transacción es incierto, esperar el bloqueo de la empresa en una transacción nueva y comprobar referencias ya confirmadas antes de eliminar. Ante duda conservar el objeto. Liberar siempre la reserva mediante `release` en `finally`.
5. **Reconciliación.** Una tarea diaria de mantenimiento usa la misma instancia para candidatos con más de 24 horas. Limitar al prefijo propio, comprobar ausencia de referencias en Organizations y llamar a `removeOrphan` con el umbral. Omitir objetos en uso o de estado incierto. Mantener la semántica de reserva del adaptador compartido y probar recuperación tras interrupción.
6. **Lectura del logo.** Verificar acceso y versión solicitada. Si falta el objeto referido, volver a comprobar la fila para distinguir un cambio concurrente de un fallo de lectura. Nunca borrar la referencia por un fallo transitorio. El cliente descarta respuestas de una versión anterior.

## Evolución y recuperación

- **Organizations.** Migración nueva sobre la [tabla original](../../backend/src/contexts/organizations/infrastructure/persistence/migrations/1792000000000-CreateInitialOrganizations.ts). Añadir columnas opcionales y valor inicial de versión sin modificar el nombre, fechas ni id. Comprobar formato de NIT persistido, versión positiva, opcionales no vacíos y referencia exclusiva cuando existe. Indexar la clave no nula para limpieza. Mantener alineados migración, metadatos y registro del contexto.
- **Identity.** Migración posterior a `AddThirdPartyPermissions`. Ampliar `role_permissions_code` conservando los nueve permisos existentes. Insertar lectura y edición empresarial para `admin` y `super-admin` sin duplicados. Incrementar revisión de roles afectados y actualizar instante. Revertir solo concesiones nuevas, restaurar la restricción previa y avanzar revisiones, sin tocar permisos anteriores.
- **Operación.** Ensayar instalación limpia y evolución con empresas y roles previos. Aplicar por CLI antes de servir la versión nueva, sin sincronización automática. Para retroceder, retirar tráfico de escritura y desactivar las concesiones nuevas antes de volver a consumidores antiguos. Conservar las columnas aditivas y objetos. Restringir la reversión que pierde datos a una base desechable o a recuperación con copia consistente verificada. El retroceso de esquema nunca elimina automáticamente objetos.
