# Guía de validación de Perfil empresa

Aplicar tras implementar la feature. [Modelo de datos](data-model.md) · [Contrato HTTP](contracts/company-profile.md) · [Recorridos A–G](ui-ux.md). Esta guía describe pruebas previstas y resultados esperados.

## Preparar el entorno aislado

Partir de la raíz del repositorio en PowerShell con Node.js 24.11 o superior de la rama 24, npm, pnpm 11.20 y Docker para contenedores Linux. Disponer de `TEST_DB_PASSWORD` en el entorno con la clave del PostgreSQL de pruebas. Usar exclusivamente servicios locales de prueba y datos sintéticos. Seguir [backend](../../backend/README.md) y [frontend](../../frontend/README.md). Reservar los puertos 55433, 53900, 4175, 4176 y 5173. Mantener `VITE_API_BASE_URL` sin definir para el servidor del entorno real de Playwright o apuntando a `http://127.0.0.1:4176/api/v1`.

```powershell
$root = (Get-Location).Path
if (-not $env:TEST_DB_PASSWORD) { throw 'Falta TEST_DB_PASSWORD de pruebas' }
$encodedPassword = [Uri]::EscapeDataString($env:TEST_DB_PASSWORD)
$env:TEST_DATABASE_URL = "postgresql://test:$encodedPassword@localhost:55433/contabilidad_test"

Set-Location (Join-Path $root 'backend')
npm ci
npm run db:test:up
npm run storage:test:up
npm run verify:all
```

Esperar disponibilidad de PostgreSQL y Garage antes de ejecutar las suites. Detener la secuencia ante un fallo. `verify:all` incluye `verify`, integración y e2e. Confirmar instalación limpia, evolución desde la versión anterior, restricciones, rollback, barrido de huérfanos y concurrencia sobre PostgreSQL y Garage reales. No ejecutar simultáneamente suites que compartan base. Las bases deben terminar en `_test`. No usar `DATABASE_URL` como sustituto de la URL aislada.

## Interfaz y extremo a extremo

Desde la misma sesión, una vez finalizado el backend.

```powershell
Set-Location (Join-Path $root 'frontend')
pnpm install --frozen-lockfile
pnpm exec playwright install chromium
pnpm check
pnpm build
pnpm build-storybook
pnpm test:e2e --workers=1
pnpm exec playwright test --config playwright.real.config.ts
Set-Location $root
```

Las pruebas reales usan el [entorno de Identity](../../frontend/e2e/fixtures/real-identity.ts) con servicio y cuentas sintéticas. La configuración real selecciona todos los archivos `company-profile-*.spec.ts` y `*-real*.spec.ts`, con un solo worker y origen 4175 autorizado por el fixture que escucha en 4176. La configuración simulada los excluye para evitar abortos por falta de base o CORS. Exportar `TEST_DATABASE_URL` al proceso frontend antes de ejecutar la configuración real; no se hereda de otro shell ni de backend. Verificar que se ejecutaron las suites de perfil, login, Terceros y «Mi perfil», sin omisiones por entorno. Los escenarios con interceptores fuerzan latencia, pérdida de respuesta y fallos controlados sin sustituir las pruebas de persistencia. Ejecutar `pnpm storybook` dentro de frontend para revisar estados aislados. Para la regresión optativa de zoom nativo de Terceros, usar `RUN_NATIVE_ZOOM=1` al ejecutar Playwright simulado.

## Migraciones y OpenAPI en desarrollo local

En un entorno local separado, con `.env` de desarrollo configurado según [configuración](../../backend/docs/configuration.md), secretos propios, `LOCAL_DB_PASSWORD`, base local y Garage local. Desde backend ejecutar en orden antes de arrancar la aplicación.

```powershell
npm run db:up
npm run storage:local:up
$env:APP_ENV = 'local'
$env:NODE_ENV = 'development'
npm run migration:run -- --all
npm run openapi:export
```

Comprobar en el documento generado las tres operaciones del [contrato](contracts/company-profile.md), respuestas binarias, envolturas y permisos. Verificar que los contratos anteriores siguen disponibles y que una segunda ejecución de migraciones no repite concesiones. Las migraciones no crean cuentas de demostración. Para validar con actores, utilizar las pruebas reales aisladas.

## Escenarios de aceptación

Antes de cargar datos, comprobar que las migraciones de prueba terminaron y que el proveedor de logos está conectado a Garage aislado. T013 solo define funciones. T029 las ejecuta por suite después de T016, T022 y T025. Crear una ficha con solo nombre y otra con un logo de prueba. Restaurar las condiciones iniciales de cada escenario y retirar exclusivamente los datos y objetos de la suite al finalizar.

Preparar dos empresas A y B. En A disponer de dos cuentas con edición simultánea y una de consulta. Probar también ausencia de lectura, solo edición y revocación durante la sesión mediante concesiones de prueba aisladas. Restaurar los roles al finalizar cada caso. Colocar en B datos sintéticos distintos.

| Prueba | Acción | Resultado esperado |
|---|---|---|
| US1 · A y B | Entrar con una empresa que solo tenga nombre. Abrir desde menú, recargar, abrir por enlace y repetir con los permisos de la matriz. Cambiar el UUID por el de B y por uno inexistente. | Estados vacíos utilizables. Sin lectura no hay menú ni datos. Los dos intentos ajenos se deniegan igual, incluidos logo y guardado. La consulta autorizada de B permanece intacta. |
| US2 · C–E | Editar nombre, NIT `800.197.268` y teléfono. Probar espacios, nombre de 120 y 121 caracteres, NIT de 15 y 16 cifras, ceros iniciales, correo inválido y ubicación en sus límites. Cancelar, seguir editando, volver a valores originales y pulsar Guardar dos veces. | Dígito 4 para el ejemplo. Los errores indican campo y conservan la propuesta. Un cambio válido incrementa una sola vez la versión. Verificar desde la segunda cuenta, borrar opcionales y confirmar que «Mi perfil» no cambia. |
| US3 · F | Añadir PNG transparente, sustituir por JPEG vertical, deshacer y quitar. Aceptar un PNG válido de 4000 × 4000 con 2 MiB exactos. Probar 2 MiB más un byte con dimensiones permitidas (413), 4001 × 4000 por debajo de 2 MiB (422), archivo dañado y tipo falseado (422). Simular fallo de preparación, fallo de descarga y rechazo tras preparar. | Imagen proporcionada sobre blanco, operable por teclado. Solo se publica al confirmar. Un fallo conserva la ficha anterior y el texto propuesto. Guardar texto con imagen inaccesible conserva la referencia. El barrido respeta objetos vigentes y ajenos. |
| US4 · G | Abrir versión idéntica desde dos cuentas. Guardar primero en una y después en otra, con cambio de logo incluido. Interrumpir la respuesta antes y después de confirmar. | Un éxito y un 409 al competir. Comparación por campo con decisión explícita. Comprobar antes de reintentar. Si el cambio ya se aplicó, no duplicarlo. Si no se aplicó, conservar la propuesta. |
| Validación multipart | Enviar a la empresa propia una petición sin parte `profile`, otra con dos partes `profile` y otra con JSON inválido. Después probar JSON válido de tipo incorrecto, logo duplicado y acción incompatible. | Las tres primeras reciben 400 y las últimas 422. Comprobar códigos y errores de campo del [contrato](contracts/company-profile.md). La versión no cambia. |
| US4 · Fallo temporal | Simular un rechazo antes de escribir y una reversión confirmada. Repetir con pérdida de respuesta, 500 o 503 genérico y hacer fallar temporalmente la consulta de comprobación. | Solo el 503 con `organizations.profile.not_applied` ofrece reintentar la escritura. Ante incertidumbre se comprueba el estado. Si falla la consulta, se conserva la propuesta y solo se puede repetir el GET. |
| Seguridad y sesión | Revocar edición tras preparar el archivo, revocar lectura y cambiar de cuenta durante la descarga. Invocar los casos de uso sin pasar por el controlador. | Escritura rechazada sin cambio parcial. Limpiar datos y vistas previas al perder acceso. Ninguna respuesta tardía cruza cuentas. Sin autorización tampoco se opera fuera de HTTP. |

## Evidencia para el cierre

- SC-001 y SC-002 requieren diez participantes, cinco por dispositivo entre móvil y escritorio. Medir desde Inicio hasta verificar el teléfono y preguntar a quién afecta el cambio y si ya se guardó. Registrar por separado cada umbral de 9/10 y el límite de 90 segundos.
- Para SC-003 y SC-004 registrar valores anteriores y posteriores con datos sintéticos y versiones. Exigir coincidencia del 100 % de las consultas aplicables y cero lecturas indebidas, actualizaciones parciales o sobrescrituras.
- Para SC-005 completar la matriz de [UI/UX](ui-ux.md) con comparaciones, capturas y pruebas de interacción. Indicar expresamente cualquier recorrido pendiente.
