# Evidencia · Bloque 05 · Identificación · interfaz

Fecha de verificación: 2026-12-29.

## Recorridos verificados

- T047: `productFieldsSchema` acepta pares escritos (`Capacidad · 750 ml`), rechaza valores vacíos y detecta nombres repetidos sin distinguir mayúsculas; `ProductFields` permite añadir, retirar y enfoca los mensajes mediante `aria-invalid` y `role=alert`.
- T048: `ProductImagePicker` conserva el orden, limita a cinco archivos antes del envío, anuncia formato/tamaño/píxeles, permite cambiar principal y retirar, libera las previsualizaciones al cambiar la selección y muestra reintento por archivo rechazado.
- T049: API y consultas incluyen URL privada, descarga de miniaturas como `Blob`, clave por empresa/permisos y revocación de `ObjectURL`; el directorio usa exclusivamente `thumbnailKey`.
- T050: formulario, ficha y directorio integran campos, galería, miniatura y coincidencias de campos sin duplicar productos. La ficha distingue ausencia de foto de un fallo recuperable y conserva la navegación.

## Pruebas y resultados

- `tsc -b frontend/tsconfig.json --pretty false`: **OK**.
- ESLint dirigido a `frontend/src/modules/inventory/products`: **OK**.
- Vitest frontend: **25 archivos, 129 pruebas OK** (incluye `product-fields.test.ts`).
- Playwright local Vite, `product-gallery-real.spec.ts`: **1 prueba OK**. Se seleccionaron seis archivos, se conservaron cinco, se cambió la principal, se retiró una y se comprobó el foco al cancelar.
- Jest backend `product-images.e2e-spec.ts`: **1 suite, 3 pruebas OK** (T035).
- Jest backend `product-images.integration-spec.ts` y `product-search.integration-spec.ts`: **2 suites, 6 pruebas OK** (T036–T037).

## Evidencia visual

El recorrido generó capturas comparables en claro y oscuro para 1440×900, 768×1024 y 390×844, junto con el estado reproducible en [`ui/product-gallery-real.json`](ui/product-gallery-real.json):

- [`desktop-light`](ui/product-gallery-real-desktop-light.png) · [`desktop-dark`](ui/product-gallery-real-desktop-dark.png)
- [`tablet-light`](ui/product-gallery-real-tablet-light.png) · [`tablet-dark`](ui/product-gallery-real-tablet-dark.png)
- [`mobile-light`](ui/product-gallery-real-mobile-light.png) · [`mobile-dark`](ui/product-gallery-real-mobile-dark.png)

El fixture usa datos sintéticos y no expone credenciales. Las pruebas de binarios privados, Garage, PostgreSQL y barrido corresponden a T035–T037 y están registradas en [`bloque-04-identificacion.md`](bloque-04-identificacion.md); este bloque verifica su integración en la interfaz.
