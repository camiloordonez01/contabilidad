# Guía de validación de Productos

[Plan](plan.md) · [Contrato HTTP](contracts/http.md) · [Acceso](contracts/access.md) · [Interfaz](ui-ux.md)

Estas pruebas se ejecutan al implementar. En la fase de diseño solo se verifican los documentos y el diagrama. Ejemplos PowerShell desde la raíz del repositorio.

## 1. Validar el diagrama ahora

Instalar el lector en un directorio temporal fuera del proyecto. Se requiere Node 24 y acceso a npm o su caché. El analizador DBML v2 admite bloques `checks`.

```powershell
$tool = Join-Path ([IO.Path]::GetTempPath()) ("balance-dbml-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $tool | Out-Null
npm install --prefix "$tool" --ignore-scripts --no-audit --no-fund '@dbml/core@10.3.1'
$file = (Resolve-Path 'specs/004-gestionar-productos/inventory.dbml').Path
node -e "const m=require(process.argv[1]),s=require('fs').readFileSync(process.argv[2],'utf8'),db=new m.Parser().parse(s,'dbmlv2'),sql=m.ModelExporter.export(db,'postgres'),n=p=>(sql.match(p)||[]).length; const a=[n(/CREATE TABLE/gi),n(/FOREIGN KEY/gi),n(/CHECK\s*\(/gi)]; console.log(a.join(' / ')); if(a.join()!=='11,9,18')process.exitCode=1" "$tool/node_modules/@dbml/core" "$file"
```

Se esperan 12 tablas, 10 FK y 18 checks exportados. Revisar aparte los [índices de expresión y parciales](data-model.md#unicidad-y-recuperación-del-producto). El comando no conecta a PostgreSQL. Comparar el [diagrama](inventory.svg) con la [fuente](inventory.dbml) si cambia el modelo.

## 2. Preparar entornos aislados

Usar Node 24.11 o superior dentro de la rama 24, npm, pnpm 11 y Docker con contenedores Linux. Seguir [configuración del backend](../../backend/README.md) para las variables locales de Identity, orígenes permitidos, PostgreSQL y Garage. Conservar archivos locales ya configurados. Preparar `LOCAL_DB_PASSWORD` y `TEST_DB_PASSWORD` mediante el entorno, sin versionar credenciales. No usar datos, bases ni almacenamiento de producción.

```powershell
Push-Location backend
npm ci
if (!(Test-Path .env)) { Copy-Item .env.example .env }
Pop-Location
Push-Location frontend
pnpm install --frozen-lockfile
pnpm exec playwright install chromium
Pop-Location
```

Con la configuración local completa, instalar o actualizar solo la base local de desarrollo. Verificar que la CLI registra Inventory y que las migraciones de Identity preservan los permisos existentes.

```powershell
Push-Location backend
npm run db:up
npm run storage:local:up
npm run migration:run -- --all
npm run migration:show -- --context inventory
npm run openapi:export
npm run start:dev
```

Esperar disponibilidad en `http://localhost:3000/api/v1/health/ready` y consultar `/api/docs`. En otra terminal desde la raíz, para la revisión manual con cuentas sintéticas locales autorizadas:

```powershell
Set-Location frontend
$env:VITE_API_BASE_URL = 'http://localhost:3000/api/v1'
pnpm dev
```

La aplicación no ofrece registro público. Para validación repetible, preparar en los fixtures de integración y del harness real dos empresas, dos sedes, dos clientes activos con lista, un tercero sin lista, un proveedor sin clasificación Cliente y cuentas con acceso completo, consulta comercial, lectura simple y ningún acceso. Usar nombres y documentos sintéticos. Registrar el caso real de Productos con nombre que coincida con `*-real*.spec.ts`. Extender setup y limpieza del harness para el esquema inventory y los dos prefijos de archivos.

## 3. Ejecutar controles automáticos

Usar otra terminal desde la raíz sin sobrescribir el destino del harness real con `VITE_API_BASE_URL` de desarrollo. Se requiere la contraseña de pruebas configurada para Docker. Si se personalizó el puerto, ajustar a la base aislada correspondiente. Ejecutar en secuencia las suites que comparten base y detenerse ante fallo.

**Orden de T091.** Con la base de desarrollo preparada, ejecutar los pasos de migración y `npm run openapi:export` de la sección 2 con el código definitivo. Revisar `backend/artifacts/openapi.json` y comprobar las rutas de Inventario y la compatibilidad de las existentes. Si falla la exportación o cambia un DTO o controlador, regenerar antes de `npm run verify`, que incluye las pruebas de arquitectura y el contrato T087. Las suites con datos usan únicamente la base aislada indicada abajo.

```powershell
if (!$env:TEST_DB_PASSWORD) { throw 'Falta la contraseña local de pruebas' }
$pw = [Uri]::EscapeDataString($env:TEST_DB_PASSWORD)
$env:TEST_DATABASE_URL = "postgresql://test:$pw@localhost:55433/contabilidad_test"
Push-Location backend
npm run db:test:up
npm run storage:test:up
npm run verify
npm run test:integration
npm run test:e2e
Pop-Location
Push-Location frontend
pnpm check
pnpm build
pnpm build-storybook
pnpm test:e2e
pnpm exec playwright test --config playwright.real.config.ts
Pop-Location
```

Exigir salida satisfactoria de cada control y confirmar que las pruebas de Productos se descubren. El [harness real](../../frontend/playwright.real.config.ts) usa su propio servidor y cuentas creadas para la suite. Seguir [testing](../../backend/docs/testing.md), [frontend](../../frontend/README.md) y [verificación visual](../../frontend/docs/engineering/verification.md). Registrar fallos y verificaciones no ejecutadas por separado.

## 4. Recorridos de aceptación

| Prueba | Preparación y acción | Resultado esperado |
| --- | --- | --- |
| V1 · H1 | Crear artículo y servicio solo con nombre, tipo y unidad. Cambiar ubicación y sede. Repetir nombre y referencia, probar código de barras duplicado, renombrar y deshabilitar. | Unidad y tipo fijos, base ausente, sede sin efecto. Código automático estable y código de barras único incluso en inactivos. Reactivación conserva la identidad. |
| V2 · H2 | Crear las dos botellas de la especificación. Buscar el código con y sin ceros, `00127`, `750 ml`, nombre sin tilde y texto coincidente en dos campos. Combinar filtros y volver desde la ficha. | Prioridad de identificador exacto, resultado sin duplicados, texto coincidente visible, URL, página y foco restaurados. |
| V3 · H2 | Cargar JPEG, PNG y WebP estáticos, cinco fotos válidas, sexta foto, formato falso e ilegible. Probar por separado 5 000 000 y 5 000 001 bytes, 5 000 × 5 000 y 5 001 × 5 000 píxeles con archivo dentro del límite de bytes, y WebP animado. Cambiar y retirar principal, cancelar y reabrir. | Aceptar ambos máximos exactos. Exceso de bytes da 413. Exceso de píxeles y animación dan 422. Señalar el archivo, conservar los demás y la principal guardada ante fallo. Sin cambios parciales ni regresiones de otros perfiles. |
| V4 · H3 | Base 120 000 COP y lista Talleres 105 000 del 1 al 30 de junio de 2027. Probar 31 de mayo, ambos extremos y 1 de julio. Variar base a 130 000 y luego NULL. Repetir con tarifa 0, 125 000 y sin tarifa. Retirar una tarifa con base positiva, cero y ausente. Probar cancelar y confirmar. | En vigencia gana la tarifa manual independientemente de la base. Fuera de vigencia se muestra base o «Sin precio definido». El aviso identifica el producto y su base exacta o «Sin precio definido». Probar 0,01 y máximo exacto. Rechazar negativos, tres decimales y exceso. |
| V5 · H3 | Reemplazar o quitar lista de un cliente, cancelar una sustitución, deshabilitar lista, cliente o producto, quitar y recuperar clasificación. Simular fallo de Terceros y respuesta tardía del cliente anterior. | La desvinculación muestra nombre de cliente, lista y consecuencia general, sin enumerar precios. Solo cambia el vínculo confirmado. Comprobar todos los motivos del contrato. Una indisponibilidad nunca publica un importe de respaldo. |
| V6 · H4 | Crear Telas, Lavable y Exterior. Registrar Ancho y Composición. Repetir « ancho », corregirlo, filtrar y deshabilitar una etiqueta asociada. Añadir y retirar Duración en servicio. | Los valores se conservan por ficha. Sin nuevas asociaciones inactivas ni campos sectoriales. |
| V7 · Transversal | Usar rutas y binarios con otra empresa, perder permiso durante edición, cambiar de compañía, abrir una página inexistente y restaurar filtros. | Sin fugas, datos caducados ni acciones indebidas. Mensajes y salidas de recuperación según el contrato. |

## 5. Integridad, rendimiento y evidencia

- PostgreSQL real con sufijo `_test`. Verificar instalación, actualización desde la versión previa, reversión en base vacía y ausencia de diferencias de esquema. Probar FK cruzadas, dos altas simultáneas sin referencia con el mismo nombre, dos pestañas sobre una versión y dos asignaciones al mismo cliente. Debe ganar una operación y la otra devolver conflicto.
- V5 y FR-016. Abrir la confirmación en dos sesiones y cambiar por separado el vínculo, una tarifa de origen y una de destino. Probar asignación inicial, sustitución y retiro, incluidas las combinaciones nulas válidas. Exigir 400 al omitir una versión obligatoria y 409 `STALE_VERSION` si queda obsoleta. Cambiar la base después de previsualizar el retiro de una tarifa y comprobar que se rechaza todo el lote. En cada conflicto conservar los datos de la sesión ganadora y permitir cancelar o confirmar de nuevo tras recargar.
- V1, V5 y V6 con la integración completa. Abrir el detalle de un producto, una categoría, una etiqueta y una lista. En otra sesión añadir, retirar o sustituir un vínculo. Probar tanto totales distintos como iguales. La primera confirmación debe detenerse con 409 `IMPACT_CHANGED` si solo cambió el conjunto, o `STALE_VERSION` si cambió la versión. Verificar que no se deshabilita el recurso ni se exponen relaciones restringidas. Actualizar, confirmar de nuevo y repetir el envío exitoso sin aplicar un segundo cambio.
- Repetir una mutación idéntica tras perder la respuesta. Verificar una sola escritura y versión. Cambiar cuerpo con el mismo UUID debe fallar. Simular rollback tras preparar fotos, fallo de una miniatura, commit incierto y barrido posterior. Ningún objeto todavía referenciado puede eliminarse.
- SC-001 y SC-003. Con diez participantes registrar tiempos y aciertos de alta de ambos tipos y reconocimiento de presentaciones, además de facilidad de identificación sobre cinco. Exigir 9 de 10 altas sin ayuda por debajo de tres minutos por ficha, 9 de 10 identificaciones en menos de un minuto y 8 de 10 valoraciones de 4 o 5.
- SC-002. Ejecutar el [protocolo de búsqueda](#medición-de-sc-002) y publicar los 40 resultados, sin descartar errores ni sustituir consultas lentas.
- SC-004 a SC-006. Cumplir el 100 % de la matriz de precios, cero exposiciones o pérdidas y los cuatro recorridos en ambos temas. Registrar evidencia visual y de interacción siguiendo [UI/UX](ui-ux.md#evidencia-exigida-al-implementar). Las pruebas automáticas no cierran la revisión visual.

### Medición de SC-002

1. Sembrar 10 000 productos sintéticos. Preparar 20 consultas con resultados esperados conocidos y no vacíos, cinco de identificador, cinco de nombre, cinco de valor personalizado y cinco con filtros. Repetir la serie en escritorio (1440 × 900) y móvil táctil (390 × 844). Conservar datos y orden.
2. Autenticar y esperar a que el directorio inicial esté estable. Usar el backend real local y la misma máquina, navegador y red local sin limitación artificial. Desactivar caché HTTP y evitar resultados precargados para esas consultas en el cliente. Mantener la base y el servidor en ejecución sin vaciar sus cachés internas. Registrar equipo, versión del navegador, red, viewport y estado de caché.
3. Iniciar el reloj con el último evento de entrada que provoca la búsqueda o el clic en **Aplicar filtros**. Incluir la espera automática. Terminar en el primer cuadro renderizado con la página esperada, sin filas anteriores, con identificación visible y enlaces de ficha habilitados. Verificar que se abre una ficha después de detener el reloj. No esperar miniaturas ni medir solo la respuesta HTTP.
4. Registrar consulta, dispositivo, tiempo y acierto. Un error, una ficha inaccesible, un resultado incorrecto o un tiempo superior a 2 000 ms cuentan como fallo. Exigir al menos 38 aciertos de 40 y ninguna fila duplicada en las 40 consultas. Repetir la serie completa después de cualquier corrección.

## Evolución de la 004

Probar instalación limpia y migración con productos, recibos y vínculos. Verificar códigos por empresa, 50 altas simultáneas, reintento, rollback y paso a siete dígitos. Buscar por código, referencia repetida y texto con tildes. Crear, mover y deshabilitar ramas, probar ciclos, impacto obsoleto y la carrera entre alta de hija y asignación. Repetir H1–H4, SC-002, SC-004, SC-005 y SC-006 con evidencia actualizada.
