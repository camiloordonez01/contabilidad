# Referencia previa a cambios compartidos · T003

Fecha: 2026-12-29. Capturador reproducible: `frontend/e2e/inventory-foundations-baseline.spec.ts`.

## Ejecución

Desde frontend, con Vite en 5173 y Storybook en 6006:

```powershell
npm exec --yes --package=pnpm@11.20.0 -- pnpm exec playwright test inventory-foundations-baseline.spec.ts --workers=1 --reporter=line
```

Resultado final: **12 passed (1.1m)**, salida 0. Log: [baseline-playwright.txt](baseline-playwright.txt). Los intentos de preparación están conservados en `baseline-playwright-inicial.txt` y `baseline-playwright-ajuste-kivo.txt`: corrigieron selectores del capturador (Nuevo es enlace; Toggle theme de Kivo solo está visible en escritorio), sin cambios al producto.

## Matriz de referencia

Cada combinación de `desktop` 1440×900, `tablet` 768×1024 y `mobile` 390×844 con `light` y `dark` incluye:

| Recurso en `ui/` | Contenido |
| --- | --- |
| `kivo-{tamaño}-{tema}.png` | Dashboard publicado de Kivo en el mismo viewport y tema. |
| `terceros-{tamaño}-{tema}-directory-focus.png` | Directorio con nombres largos, etiquetas y clasificaciones sintéticas; acción Nuevo enfocada. |
| `terceros-{tamaño}-{tema}-pagination-focus.png` | Pie con Siguiente enfocado; se verificó Enter, segunda página y navegación. |
| `terceros-{tamaño}-{tema}-form-focus.png` | Panel Nuevo tercero, Tab contenido en el diálogo y Escape para cerrarlo. |
| `story-datatable-{tamaño}-{tema}.png` | `sistema-datos-datatable--default`. |
| `story-remotedata-{tamaño}-{tema}.png` | `sistema-datos-remotedata--default`. |
| `story-moneydisplay-{tamaño}-{tema}.png` | `sistema-datos-moneydisplay--default`. |

Total: **42 PNG y 42 JSON**. Cada manifiesto registra URL, viewport, tema real, foco, familia tipográfica y desbordamiento de página. Los 42 manifiestos indican ausencia de desbordamiento horizontal de página y tema coincidente. Las cuentas y contactos son los fixtures simulados de Terceros; no se crearon usuarios de ejecución normal.

## Comparación visual realizada

Se inspeccionaron visualmente `kivo-desktop-light.png` y `terceros-desktop-light-directory-focus.png` antes de tocar componentes o permisos compartidos. Ambos presentan sidebar gris de aproximadamente 256 px, superficie principal blanca con borde y esquina superior redondeada, encabezado compacto, título alineado con el contenido, Instrument Sans y botones compactos redondeados. Terceros conserva el marco gris del listado y una superficie interior blanca con borde, coherente con las tarjetas de Kivo. Los textos largos permanecen dentro de la columna y se distribuyen en varias líneas.

Diferencias de dominio justificadas: el dashboard de proyectos muestra indicadores y gráficos; el directorio contable muestra una tabla con identidad, clasificaciones, estado y acciones, sin replicar indicadores ajenos. La sidebar contiene la navegación de Balance y el alcance de compañía. No se declara igualdad de píxeles ni conformidad final de Productos.

El foco de Nuevo se registra por DOM; la captura no acredita por sí sola contraste del anillo. El teclado de paginación y el foco dentro del formulario se verificaron con interacción real en las seis combinaciones. La inspección visual manual detallada de los demás tamaños, oscuro y estados futuros de Productos continúa en los bloques de interfaz y cierre; las capturas actuales constituyen la referencia previa, no su aprobación.

Referencia publicada: [Kivo](https://nextjs-project-management-dashboard-kivo.shadcnadmin.com/). La herramienta web no pudo abrirla, pero Chromium obtuvo HTTP 200 y capturó las seis combinaciones. El modelo PAL disponible no admite imágenes; no se atribuye a PAL una revisión visual.
