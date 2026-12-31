# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-pricing.spec.ts >> H3 pricing interaction acceptance · T055, implementation in block 08 >> withdrawal confirmation shows exact base null; cancellation excludes deletion from the batch
- Location: e2e\product-pricing.spec.ts:146:5

# Error details

```
Test timeout of 10000ms exceeded.
```

```
Error: locator.click: Test timeout of 10000ms exceeded.
Call log:
  - waiting for getByRole('button', { name: 'Retirar tarifa', exact: true })

```

# Page snapshot

```yaml
- generic [ref=f1e3]:
  - link "Saltar al contenido" [ref=f1e4] [cursor=pointer]:
    - /url: "#main-content"
  - generic [ref=f1e7]:
    - list [ref=f1e9]:
      - listitem [ref=f1e10]:
        - button "balance. Toda la compañía Administrador" [ref=f1e11] [cursor=pointer]:
          - generic [ref=f1e12]: balance.
          - generic [ref=f1e17]:
            - generic [ref=f1e18]: Toda la compañía
            - generic [ref=f1e19]: Administrador
    - navigation "Navegación principal" [ref=f1e23]:
      - generic [ref=f1e24]:
        - generic [ref=f1e25]: Mi cuenta
        - list [ref=f1e26]:
          - listitem [ref=f1e27]:
            - button "Terceros" [ref=f1e28] [cursor=pointer]
          - listitem [ref=f1e37]:
            - button "Inventario" [expanded] [ref=f1e38] [cursor=pointer]
            - list [ref=f1e53]:
              - listitem [ref=f1e54]:
                - link "Productos" [ref=f1e55] [cursor=pointer]:
                  - /url: /inventory/products
      - list [ref=f1e57]:
        - listitem [ref=f1e58]:
          - button "¿Necesitas una mano?" [ref=f1e59] [cursor=pointer]
    - list [ref=f1e65]:
      - listitem [ref=f1e66]:
        - button "A Ana ana@example.com" [ref=f1e67] [cursor=pointer]:
          - generic [ref=f1e68]: A
          - generic [ref=f1e70]:
            - generic [ref=f1e71]: Ana
            - generic [ref=f1e72]: ana@example.com
    - button "Toggle Sidebar" [ref=f1e76]
  - generic [ref=f1e77]:
    - banner [ref=f1e78]:
      - generic [ref=f1e79]:
        - generic [ref=f1e80]:
          - button "Alternar barra lateral" [ref=f1e81] [cursor=pointer]:
            - generic [ref=f1e82]: Toggle Sidebar
          - navigation "Ubicación" [ref=f1e83]:
            - generic [ref=f1e84]: Inventario
            - generic [ref=f1e87]: Productos
        - button "Cambiar tema" [ref=f1e89] [cursor=pointer]
    - main [ref=f1e90]:
      - generic [ref=f1e91]:
        - generic [ref=f1e93]:
          - heading "Martillo de prueba" [level=1] [ref=f1e94]
          - paragraph [ref=f1e95]: Ficha del producto y ciclo de vida.
        - region "Detalle del producto" [ref=f1e96]:
          - generic [ref=f1e98]:
            - generic [ref=f1e99]:
              - button "Volver al directorio" [ref=f1e100] [cursor=pointer]
              - button "Editar" [ref=f1e102] [cursor=pointer]
            - generic [ref=f1e103]:
              - generic [ref=f1e104]:
                - heading "Martillo de prueba" [level=2] [ref=f1e105]
                - generic [ref=f1e106]: Activo
              - paragraph [ref=f1e108]: Artículo · UN
            - region "Galería de fotos" [ref=f1e109]: Sin foto guardada. Puedes añadir una al editar el producto.
            - generic [ref=f1e110]:
              - generic [ref=f1e111]:
                - term [ref=f1e112]: Referencia
                - definition [ref=f1e113]: Sin referencia
              - generic [ref=f1e114]:
                - term [ref=f1e115]: Código de barras
                - definition [ref=f1e116]: Sin código
              - generic [ref=f1e117]:
                - term [ref=f1e118]: Marca
                - definition [ref=f1e119]: Sin marca
              - generic [ref=f1e120]:
                - term [ref=f1e121]: Fabricante
                - definition [ref=f1e122]: Sin fabricante
              - generic [ref=f1e123]:
                - term [ref=f1e124]: Ubicación
                - definition [ref=f1e125]: Sin ubicación
              - generic [ref=f1e126]:
                - term [ref=f1e127]: Precio base
                - definition [ref=f1e128]: Sin precio definido
```

# Test source

```ts
  53  |       const result = page.getByRole('region', { name: /Resultado de precio/ })
  54  |       await expect(result).not.toContainText('111,11')
  55  |       await page.getByRole('button', { name: 'Consultar', exact: true }).click()
  56  |       await expect(result).toContainText('222,22')
  57  |       const late = page.waitForResponse(
  58  |         (response) =>
  59  |           response.url().endsWith('/price-query') &&
  60  |           response.request().postDataJSON().customerId === pricingIds.customer,
  61  |       )
  62  |       release()
  63  |       await late
  64  |       await page.waitForLoadState('networkidle')
  65  |       await expect(result).not.toContainText('111,11')
  66  |       await expect(result).toContainText('222,22')
  67  |       expect(page.url()).not.toMatch(/Ana|Beatriz|900100|customerId|fecha|date=/)
  68  |     } finally {
  69  |       release()
  70  |     }
  71  |   })
  72  | 
  73  |   test('clears an old amount on 503 and offers a retry without a base fallback', async ({
  74  |     page,
  75  |     context,
  76  |   }) => {
  77  |     const f = await installPricingApi(context)
  78  |     await loginPricing(page)
  79  |     await page.getByRole('button', { name: 'Consultar precio', exact: true }).click()
  80  |     await page.getByRole('button', { name: 'Consultar', exact: true }).click()
  81  |     const result = page.getByRole('region', { name: /Resultado de precio/ })
  82  |     await expect(result).toContainText('COP')
  83  |     f.onQuery = (route) =>
  84  |       route.fulfill({
  85  |         status: 503,
  86  |         json: {
  87  |           code: 'CUSTOMER_DIRECTORY_UNAVAILABLE',
  88  |           message: 'No se pudo consultar el precio. Intenta de nuevo.',
  89  |         },
  90  |       })
  91  |     await page.getByLabel(/Fecha/).fill('2026-12-01')
  92  |     await expect(result).not.toContainText('COP')
  93  |     await page.getByRole('button', { name: 'Consultar', exact: true }).click()
  94  |     await expect(page.getByRole('alert')).toContainText(/consultar|disponible|nuevo/i)
  95  |     await expect(result).not.toContainText('COP')
  96  |     await expect(page.getByRole('button', { name: /Reintentar/ })).toBeVisible()
  97  |   })
  98  | 
  99  |   for (const source of ['list', 'base', 'none'] as const) {
  100 |     test(`distinguishes ${source}: explicit zero, absent base and the origin`, async ({
  101 |       page,
  102 |       context,
  103 |     }) => {
  104 |       const f = await installPricingApi(context)
  105 |       f.product.basePrice = source === 'none' ? null : '0.00'
  106 |       f.quote = {
  107 |         amount: source === 'none' ? null : '0.00',
  108 |         source,
  109 |         reason: source === 'list' ? 'LIST_RATE' : 'NO_RATE',
  110 |         priceList: source === 'list' ? { id: pricingIds.list, name: 'Talleres' } : null,
  111 |       }
  112 |       await loginPricing(page)
  113 |       await page.getByRole('button', { name: 'Consultar precio', exact: true }).click()
  114 |       await page.getByRole('button', { name: 'Consultar', exact: true }).click()
  115 |       const result = page.getByRole('region', { name: /Resultado de precio/ })
  116 |       if (source === 'none') await expect(result).toContainText('Sin precio definido')
  117 |       else {
  118 |         await expect(result).toContainText('0,00')
  119 |         await expect(result).toContainText('COP')
  120 |       }
  121 |       await expect(result).toContainText(
  122 |         source === 'list' ? 'Talleres' : source === 'base' ? /base/i : 'Sin precio definido',
  123 |       )
  124 |     })
  125 |   }
  126 | 
  127 |   test('cancels replacement after identifying both lists, retaining the original association and focus', async ({
  128 |     page,
  129 |     context,
  130 |   }) => {
  131 |     const f = await installPricingApi(context)
  132 |     await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  133 |     const trigger = page.getByRole('button', { name: 'Asignar cliente', exact: true })
  134 |     await trigger.click()
  135 |     await choosePricingCustomer(page)
  136 |     const dialog = page.getByRole('alertdialog')
  137 |     await expect(dialog).toContainText('Minoristas')
  138 |     await expect(dialog).toContainText('Talleres')
  139 |     await dialog.getByRole('button', { name: 'Cancelar', exact: true }).click()
  140 |     expect(f.writes).toHaveLength(0)
  141 |     expect(f.assignment.priceList?.id).toBe(pricingIds.previous)
  142 |     await expect(trigger).toBeFocused()
  143 |   })
  144 | 
  145 |   for (const basePrice of ['0.00', null]) {
  146 |     test(`withdrawal confirmation shows exact base ${basePrice}; cancellation excludes deletion from the batch`, async ({
  147 |       page,
  148 |       context,
  149 |     }) => {
  150 |       const f = await installPricingApi(context)
  151 |       f.product.basePrice = basePrice
  152 |       await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
> 153 |       await page.getByRole('button', { name: 'Retirar tarifa', exact: true }).click()
      |                                                                               ^ Error: locator.click: Test timeout of 10000ms exceeded.
  154 |       const dialog = page.getByRole('alertdialog')
  155 |       await expect(dialog).toContainText('Martillo de prueba')
  156 |       await expect(dialog).toContainText('Talleres')
  157 |       if (basePrice === null) await expect(dialog).toContainText('Sin precio definido')
  158 |       else {
  159 |         await expect(dialog).toContainText('Se aplicará el precio base')
  160 |         await expect(dialog).toContainText('0,00')
  161 |         await expect(dialog).toContainText('COP')
  162 |       }
  163 |       await dialog.getByRole('button', { name: 'Cancelar', exact: true }).click()
  164 |       expect(f.writes).toHaveLength(0)
  165 |       await expect(
  166 |         page.getByRole('button', { name: 'Guardar tarifas', exact: true }),
  167 |       ).toBeDisabled()
  168 |     })
  169 |   }
  170 | 
  171 |   test('customer unlink warns about every product base without enumerating amounts, and cancellation keeps the link', async ({
  172 |     page,
  173 |     context,
  174 |   }) => {
  175 |     const f = await installPricingApi(context)
  176 |     f.assignment.priceList = f.list
  177 |     await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  178 |     await page.getByRole('button', { name: 'Desvincular cliente', exact: true }).click()
  179 |     const dialog = page.getByRole('alertdialog')
  180 |     await expect(dialog).toContainText('Ana Talleres')
  181 |     await expect(dialog).toContainText('Talleres')
  182 |     await expect(dialog).toContainText(
  183 |       'Cada producto volverá a su precio base. Los productos sin base quedarán sin precio definido',
  184 |     )
  185 |     await expect(dialog).not.toContainText('COP')
  186 |     await dialog.getByRole('button', { name: 'Cancelar', exact: true }).click()
  187 |     expect(f.writes).toHaveLength(0)
  188 |   })
  189 | 
  190 |   test('409 requires both list versions and an explicit renewed assignment confirmation', async ({
  191 |     page,
  192 |     context,
  193 |   }) => {
  194 |     const f = await installPricingApi(context)
  195 |     f.conflict = true
  196 |     await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  197 |     await page.getByRole('button', { name: 'Asignar cliente', exact: true }).click()
  198 |     await choosePricingCustomer(page)
  199 |     await page
  200 |       .getByRole('alertdialog')
  201 |       .getByRole('button', { name: /Reemplazar|Confirmar/ })
  202 |       .click()
  203 |     await expect(page.getByRole('alert')).toContainText(/cambi|revisa|confirma/i)
  204 |     expect(f.writes).toHaveLength(1)
  205 |     await page.getByRole('button', { name: 'Asignar cliente', exact: true }).click()
  206 |     await choosePricingCustomer(page)
  207 |     const dialog = page.getByRole('alertdialog')
  208 |     await expect(dialog).toContainText('Minoristas')
  209 |     await expect(dialog).toContainText('Talleres')
  210 |     expect(f.writes).toHaveLength(1)
  211 |     await dialog.getByRole('button', { name: /Reemplazar|Confirmar/ }).click()
  212 |     await expect.poll(() => f.writes.length).toBe(2)
  213 |     expect(f.writes[1]).toMatchObject({
  214 |       expectedVersion: 2,
  215 |       previousListId: pricingIds.previous,
  216 |       expectedPreviousListVersion: 2,
  217 |       priceListId: pricingIds.list,
  218 |       expectedListVersion: 2,
  219 |     })
  220 |     expect(f.writes[1]?.operationId).not.toBe(f.writes[0]?.operationId)
  221 |   })
  222 | 
  223 |   test('409 requires a fresh tariff preview and explicit new confirmation with a new operation id', async ({
  224 |     page,
  225 |     context,
  226 |   }) => {
  227 |     const f = await installPricingApi(context)
  228 |     f.conflict = true
  229 |     await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  230 |     await page.getByRole('button', { name: 'Retirar tarifa', exact: true }).click()
  231 |     await page
  232 |       .getByRole('alertdialog')
  233 |       .getByRole('button', { name: 'Retirar tarifa', exact: true })
  234 |       .click()
  235 |     await page.getByRole('button', { name: 'Guardar tarifas', exact: true }).click()
  236 |     await expect(page.getByRole('alert')).toContainText(/cambi|revisa|confirma/i)
  237 |     expect(f.writes).toHaveLength(1)
  238 |     await page.getByRole('button', { name: 'Retirar tarifa', exact: true }).click()
  239 |     const confirmation = page.getByRole('alertdialog')
  240 |     await expect(confirmation).toContainText('8,00')
  241 |     await confirmation.getByRole('button', { name: 'Retirar tarifa', exact: true }).click()
  242 |     await page.getByRole('button', { name: 'Guardar tarifas', exact: true }).click()
  243 |     await expect.poll(() => f.writes.length).toBe(2)
  244 |     expect(f.writes[1]?.operationId).not.toBe(f.writes[0]?.operationId)
  245 |     expect(f.writes[1]?.changes).toEqual([
  246 |       { productId: pricingIds.product, amount: null, expectedProductVersion: 2 },
  247 |     ])
  248 |   })
  249 | })
  250 | 
```