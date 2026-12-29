# Revisión de tarjeta de perfil de empresa — 2026-12-28

Referencia: tarjeta Profile de [Kivo Settings](https://nextjs-project-management-dashboard-kivo.shadcnadmin.com/settings) y captura aportada por el usuario. Contrato vigente: [UI/UX](../../ui-ux.md#revisión-vigente-tarjeta-de-ajustes-2026-12-28). Las capturas anteriores de Sheet son históricas.

## Recorridos

La nueva [regresión de ajustes](../../../../frontend/e2e/company-settings.spec.ts) usa sesión y transporte HTTP simulados, con datos sintéticos. Comprueba contacto vacío → null, teléfono válido, formato inválido y foco en error, guardado sin cierre, descarte confirmado sin escritura, conservación del borrador al cancelar salida, navegación al confirmar, orden Terceros → Configuraciones, permiso de solo lectura, rechazo temporal con reintento y conflicto con comparación sin reenviar.

## Evidencia visual

El test recorre 1440 × 1000, 768 × 1024 y 390 × 844, en claro y oscuro. En cada combinación registra el ancho del documento, tema real, teclado Nombre → Tab → NIT y límites de la tarjeta en [observations.json](observations.json). Usa un nombre largo para comprobar que no expande el formulario. Las capturas del pie acreditan el desplazamiento vertical y la disponibilidad de acciones.

| Vista      | Claro                  | Oscuro                | Acciones al pie                                                |
| ---------- | ---------------------- | --------------------- | -------------------------------------------------------------- |
| Escritorio | [1440](1440-light.png) | [1440](1440-dark.png) | [Claro](1440-light-footer.png), [oscuro](1440-dark-footer.png) |
| Tablet     | [768](768-light.png)   | [768](768-dark.png)   | [Claro](768-light-footer.png), [oscuro](768-dark-footer.png)   |
| Móvil      | [390](390-light.png)   | [390](390-dark.png)   | [Claro](390-light-footer.png), [oscuro](390-dark-footer.png)   |

Comparación observada: tarjeta con borde suave, sin título ni subtítulo internos, fila de logo circular, etiquetas separadas de campos, controles redondeados sobre muted, divisores y pie con estado y acciones. En móvil, la misma jerarquía se apila. Diferencias intencionales frente a la referencia: bordes de entrada y foco con los tokens de contraste del proyecto; etiquetas y ayudas fiscales de empresa; dígito NIT calculado; controles móviles de 44 px; ausencia de foto personal, bio y zona horaria ajenas al dominio. El pie sigue el flujo del contenido, sin tapar campos ni conflictos.

Revisión inicial directa: escritorio claro y móvil oscuro; alineación del pie y tamaño táctil corregidos después. Revisión final de las seis combinaciones mediante análisis visual delegado: escritorio claro/oscuro, tablet claro/oscuro y móvil claro/oscuro, incluyendo el pie tras desplazar. Resultado conforme en distribución, contención del contenido, foco y disponibilidad de acciones. Las observaciones sobre mayor énfasis del foco, recorte natural del texto largo dentro del input y contenido superior fuera del viewport al mostrar el pie corresponden a los comportamientos intencionales descritos arriba. Las capturas acreditan composición visual; los recorridos automatizados acreditan interacción por separado.

## Verificaciones

Ajuste posterior solicitado por el usuario: se eliminaron únicamente el título y el subtítulo internos; la tarjeta comienza en el logo. Comparación antes/después: [escritorio anterior](1440-light-with-header.png) → [actual](1440-light.png) y [móvil anterior](390-dark-with-header.png) → [actual](390-dark.png). Revisión directa de escritorio claro y móvil oscuro: margen superior, alineación y foco correctos. Se regeneraron las seis combinaciones y sus pies mediante el recorrido existente. [Playwright del ajuste](playwright-header-removal.log), [checks](frontend-check-header-removal.log) y [build](build-header-removal.log).

- Playwright final: 7/7 pruebas pasaron (`company-settings.spec.ts` y `navigation.spec.ts`, Chromium, un worker), incluyendo cinco recorridos nuevos y dos regresiones de navegación compartida.
- Vitest: 19 archivos, 115 pruebas pasaron.
- `pnpm check`: correcto (Prettier, ESLint, TypeScript, Vitest y comprobación de enlaces/stories). Se invocó pnpm mediante Corepack y un shim temporal de PATH porque el ejecutable global intenta resolver una versión inexistente de Node; no se cambió la configuración del repositorio.
- `pnpm build` y `pnpm build-storybook`: correctos.
- Estados adicionales renderizados: [guardando](1440-sending.png), [guardado](1440-saved.png), [validación](1440-validation.png), [confirmación de descarte](1440-discard.png), [reintento](1440-retry.png), [conflicto](1440-conflict.png) y [solo consulta](1440-read-only.png), todos a 1440 × 1000 en claro.
- Revisión visual adicional: envío, validación, confirmación de descarte, conflicto y consulta. Se amplió la separación del bloque de recuperación y se desplazó su captura para mostrar completos los valores, selección y acciones. El navegador verifica el bloqueo de campos durante el envío y el foco en el campo inválido; la apariencia por sí sola no acredita esas propiedades. Se mantiene deliberadamente la consulta agrupada para cuentas sin edición.
- Logs reproducibles de la última ejecución: [check](frontend-check.log), [build](frontend-build.log), [Storybook](storybook-build.log) y [Playwright](playwright.log).
- Las suites reales de perfil se adaptaron al formulario integrado, sus campos y el ciclo guardar/descartar sin cierre. No se ejecutaron en esta revisión: `TEST_DATABASE_URL` no está configurada en el proceso. Las pruebas simuladas no acreditan persistencia real, almacenamiento de logo ni concurrencia de PostgreSQL.
- T073, evaluación con participantes, conserva su pendiente previo y no forma parte de esta revisión visual.
