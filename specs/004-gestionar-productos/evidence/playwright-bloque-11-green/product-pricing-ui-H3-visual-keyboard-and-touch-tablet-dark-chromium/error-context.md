# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-pricing-ui.spec.ts >> H3 visual keyboard and touch tablet dark
- Location: e2e\product-pricing-ui.spec.ts:322:5

# Error details

```
Error: locator.scrollIntoViewIfNeeded: Element is not attached to the DOM
Call log:
  - attempting scroll into view action
    - waiting for element to be stable

```

# Page snapshot

```yaml
- generic [ref=f2e3]:
  - link "Saltar al contenido" [ref=f2e4] [cursor=pointer]:
    - /url: "#main-content"
  - generic [ref=f2e7]:
    - list [ref=f2e9]:
      - listitem [ref=f2e10]:
        - button "balance. Toda la compañía Administrador" [ref=f2e11] [cursor=pointer]:
          - generic [ref=f2e12]: balance.
          - generic [ref=f2e17]:
            - generic [ref=f2e18]: Toda la compañía
            - generic [ref=f2e19]: Administrador
    - navigation "Navegación principal" [ref=f2e23]:
      - generic [ref=f2e24]:
        - generic [ref=f2e25]: Mi cuenta
        - list [ref=f2e26]:
          - listitem [ref=f2e27]:
            - button "Terceros" [ref=f2e28] [cursor=pointer]
          - listitem [ref=f2e37]:
            - button "Inventario" [expanded] [ref=f2e38] [cursor=pointer]
            - list [ref=f2e53]:
              - listitem [ref=f2e54]:
                - link "Productos" [ref=f2e55] [cursor=pointer]:
                  - /url: /inventory/products
              - listitem [ref=f2e56]:
                - link "Listas de precios" [ref=f2e57] [cursor=pointer]:
                  - /url: /inventory/products?vista=listas
      - list [ref=f2e59]:
        - listitem [ref=f2e60]:
          - button "¿Necesitas una mano?" [ref=f2e61] [cursor=pointer]
    - list [ref=f2e67]:
      - listitem [ref=f2e68]:
        - button "A Ana ana@example.com" [ref=f2e69] [cursor=pointer]:
          - generic [ref=f2e70]: A
          - generic [ref=f2e72]:
            - generic [ref=f2e73]: Ana
            - generic [ref=f2e74]: ana@example.com
    - button "Toggle Sidebar" [ref=f2e78]
  - generic [ref=f2e79]:
    - banner [ref=f2e80]:
      - generic [ref=f2e81]:
        - generic [ref=f2e82]:
          - button "Alternar barra lateral" [ref=f2e83] [cursor=pointer]:
            - generic [ref=f2e84]: Toggle Sidebar
          - navigation "Ubicación" [ref=f2e85]:
            - generic [ref=f2e86]: Productos
        - button "Cambiar tema" [ref=f2e88] [cursor=pointer]
    - main [ref=f2e89]:
      - generic [ref=f2e90]:
        - navigation "Vistas de inventario" [ref=f2e91]:
          - button "Productos" [ref=f2e92] [cursor=pointer]
          - button "Listas de precios" [ref=f2e93] [cursor=pointer]
        - generic [ref=f2e95]:
          - heading "Martillo de prueba" [level=1] [ref=f2e96]
          - paragraph [ref=f2e97]: Ficha del producto y ciclo de vida.
        - region "Detalle del producto" [ref=f2e98]:
          - generic [ref=f2e99]:
            - generic [ref=f2e100]:
              - generic [ref=f2e101]:
                - button "Volver al directorio" [ref=f2e102] [cursor=pointer]
                - button "Editar" [ref=f2e104] [cursor=pointer]
              - generic [ref=f2e105]:
                - generic [ref=f2e106]:
                  - heading "Martillo de prueba" [level=2] [ref=f2e107]
                  - generic [ref=f2e108]: Activo
                - paragraph [ref=f2e110]: Artículo · UN
              - region "Galería de fotos" [ref=f2e111]: Sin foto guardada. Puedes añadir una al editar el producto.
              - generic [ref=f2e112]:
                - generic [ref=f2e113]:
                  - term [ref=f2e114]: Referencia
                  - definition [ref=f2e115]: Sin referencia
                - generic [ref=f2e116]:
                  - term [ref=f2e117]: Código de barras
                  - definition [ref=f2e118]: Sin código
                - generic [ref=f2e119]:
                  - term [ref=f2e120]: Marca
                  - definition [ref=f2e121]: Sin marca
                - generic [ref=f2e122]:
                  - term [ref=f2e123]: Fabricante
                  - definition [ref=f2e124]: Sin fabricante
                - generic [ref=f2e125]:
                  - term [ref=f2e126]: Ubicación
                  - definition [ref=f2e127]: Sin ubicación
                - generic [ref=f2e128]:
                  - term [ref=f2e129]: Precio base
                  - definition [ref=f2e130]:
                    - generic [ref=f2e131]: $ 0,00 COP
            - region "Consulta comercial" [ref=f2e132]:
              - button "Consultar precio" [ref=f2e135] [cursor=pointer]
```

# Test source

```ts
  266 |   })
  267 |   await loginPricing(page, '?vista=listas')
  268 |   await expect(page.getByRole('heading', { name: 'Listas de precios', level: 1 })).toBeVisible()
  269 |   await page.getByRole('link', { name: 'Talleres', exact: true }).click()
  270 |   await expect(page.getByRole('button', { name: 'Editar lista', exact: true })).toBeVisible()
  271 |   await expect(page.getByRole('tab')).toHaveCount(0)
  272 |   await page.getByRole('button', { name: 'Volver a listas', exact: true }).click()
  273 |   await expect(page.getByRole('link', { name: 'Talleres', exact: true })).toBeFocused()
  274 |   await expect(page.getByRole('link', { name: 'Listas de precios', exact: true })).toHaveAttribute(
  275 |     'aria-current',
  276 |     'page',
  277 |   )
  278 |   expect(productRequests).toHaveLength(0)
  279 | })
  280 | 
  281 | test('fixed tariff validation never accepts an empty, rounded or percentage amount', async ({
  282 |   page,
  283 |   context,
  284 | }) => {
  285 |   const f = await installPricingApi(context)
  286 |   await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  287 |   const amount = page.getByRole('textbox', { name: 'Tarifa de Martillo de prueba' })
  288 |   for (const invalid of ['', '-1', '1.001', '12%', '1000000000000']) {
  289 |     await amount.fill(invalid)
  290 |     await expect(amount).toHaveAttribute('aria-invalid', 'true')
  291 |     await expect(page.getByRole('button', { name: 'Guardar tarifas', exact: true })).toBeDisabled()
  292 |   }
  293 |   await amount.fill('0,01')
  294 |   await page.getByRole('button', { name: 'Guardar tarifas', exact: true }).click()
  295 |   await expect.poll(() => f.writes.length).toBe(1)
  296 |   expect(f.writes[0]?.changes).toEqual([{ productId: pricingIds.product, amount: '0.01' }])
  297 | })
  298 | 
  299 | test('header validation preserves entries and distinguishes inclusive dates from state', async ({
  300 |   page,
  301 |   context,
  302 | }) => {
  303 |   await installPricingApi(context)
  304 |   await loginPricing(page, '?vista=listas')
  305 |   await page.getByRole('button', { name: 'Nueva lista', exact: true }).click()
  306 |   await page.getByLabel('Nombre', { exact: true }).fill('Lista futura')
  307 |   await page.getByLabel('Fecha inicial').fill('2027-06-30')
  308 |   await page.getByLabel('Fecha final').fill('2027-06-01')
  309 |   await page.getByRole('button', { name: 'Guardar lista', exact: true }).click()
  310 |   await expect(page.getByText('La fecha final debe ser igual o posterior al inicio.')).toBeVisible()
  311 |   await expect(page.getByLabel('Nombre', { exact: true })).toHaveValue('Lista futura')
  312 |   await page.getByRole('button', { name: 'Cancelar', exact: true }).click()
  313 |   await expect(page.getByRole('button', { name: 'Nueva lista', exact: true })).toBeFocused()
  314 | })
  315 | 
  316 | for (const size of [
  317 |   { name: 'desktop', width: 1440, height: 900 },
  318 |   { name: 'tablet', width: 768, height: 1024 },
  319 |   { name: 'mobile', width: 390, height: 844 },
  320 | ] as const) {
  321 |   for (const theme of ['light', 'dark'] as const) {
  322 |     test(`H3 visual keyboard and touch ${size.name} ${theme}`, async ({ page, context }) => {
  323 |       await page.setViewportSize(size)
  324 |       const f = await installPricingApi(context)
  325 |       f.list.name =
  326 |         'Talleres · mantenimiento y suministro especializado para empresas de toda la compañía'
  327 |       f.product.name = 'Martillo de prueba'
  328 |       await loginPricing(page, '?vista=listas')
  329 |       await selectTheme(page, theme)
  330 |       const name = `h3-${size.name}-${theme}`
  331 |       await page.getByRole('textbox', { name: 'Buscar listas' }).focus()
  332 |       await page.keyboard.press('Tab')
  333 |       await capture(page, `${name}-directory`)
  334 |       await enter(page.getByRole('button', { name: 'Nueva lista', exact: true }))
  335 |       await expect(page.getByLabel('Nombre', { exact: true })).toBeFocused()
  336 |       await capture(page, `${name}-form`)
  337 |       await enter(page.getByRole('button', { name: 'Cancelar', exact: true }))
  338 |       await expect(page.getByRole('button', { name: 'Nueva lista', exact: true })).toBeFocused()
  339 |       await enter(page.getByRole('link', { name: f.list.name, exact: true }))
  340 |       await enter(page.getByRole('button', { name: 'Retirar tarifa', exact: true }))
  341 |       await expect(
  342 |         page.getByRole('alertdialog').getByRole('button', { name: 'Cancelar', exact: true }),
  343 |       ).toBeFocused()
  344 |       await capture(page, `${name}-withdraw`)
  345 |       await page.keyboard.press('Escape')
  346 |       await expect(page.getByRole('button', { name: 'Retirar tarifa', exact: true })).toBeFocused()
  347 |       await page.getByRole('tab', { name: 'Productos', exact: true }).focus()
  348 |       await page.keyboard.press('ArrowRight')
  349 |       await expect(page.getByRole('tab', { name: 'Clientes', exact: true })).toBeFocused()
  350 |       await enter(page.getByRole('button', { name: 'Asignar cliente', exact: true }))
  351 |       const search = page.getByRole('combobox', { name: 'Cliente', exact: true })
  352 |       await search.fill('Ana')
  353 |       await expect(page.getByRole('option', { name: /Ana Talleres/ })).toBeVisible()
  354 |       await search.press('Enter')
  355 |       await expect(page.getByRole('alertdialog')).toContainText('Minoristas')
  356 |       await capture(page, `${name}-assignment`)
  357 |       await enter(
  358 |         page.getByRole('alertdialog').getByRole('button', { name: 'Reemplazar', exact: true }),
  359 |       )
  360 |       await expect.poll(() => f.writes.length).toBe(1)
  361 |       f.assignment.priceList = f.list
  362 |       await enter(page.getByRole('button', { name: 'Desvincular cliente', exact: true }))
  363 |       await capture(page, `${name}-unlink`)
  364 |       await page.keyboard.press('Escape')
  365 |       await page.goto(`/inventory/products?id=${pricingIds.product}`)
> 366 |       await page.getByText('Precio base', { exact: true }).scrollIntoViewIfNeeded()
      |                                                            ^ Error: locator.scrollIntoViewIfNeeded: Element is not attached to the DOM
  367 |       await capture(page, `${name}-product-base`)
  368 |       await enter(page.getByRole('button', { name: 'Consultar precio', exact: true }))
  369 |       await enter(page.getByRole('button', { name: 'Consultar', exact: true }))
  370 |       await expect(page.getByRole('region', { name: 'Resultado de precio' })).toContainText('COP')
  371 |       await page.getByRole('region', { name: 'Resultado de precio' }).scrollIntoViewIfNeeded()
  372 |       await capture(page, `${name}-quote`)
  373 |       await page.reload()
  374 |       await expect(
  375 |         page.getByRole('heading', { level: 1, name: 'Martillo de prueba', exact: true }),
  376 |       ).toBeVisible()
  377 |       if (size.name === 'mobile') {
  378 |         const client = await context.newCDPSession(page)
  379 |         await client.send('Emulation.setTouchEmulationEnabled', { enabled: true })
  380 |         const tap = async (control: Locator) => {
  381 |           await control.scrollIntoViewIfNeeded()
  382 |           const box = await control.boundingBox()
  383 |           expect(box).not.toBeNull()
  384 |           await client.send('Input.dispatchTouchEvent', {
  385 |             type: 'touchStart',
  386 |             touchPoints: [{ x: box!.x + box!.width / 2, y: box!.y + box!.height / 2 }],
  387 |           })
  388 |           await client.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] })
  389 |         }
  390 |         await tap(page.getByRole('button', { name: 'Consultar precio', exact: true }))
  391 |         await tap(page.getByRole('button', { name: 'Consultar', exact: true }))
  392 |         await expect(page.getByRole('region', { name: 'Resultado de precio' })).toContainText('COP')
  393 |         await tap(page.getByRole('button', { name: 'Listas de precios', exact: true }))
  394 |         await tap(page.getByRole('link', { name: f.list.name, exact: true }))
  395 |         await tap(page.getByRole('button', { name: 'Retirar tarifa', exact: true }))
  396 |         await tap(
  397 |           page.getByRole('alertdialog').getByRole('button', { name: 'Cancelar', exact: true }),
  398 |         )
  399 |         const amount = page.getByRole('textbox', { name: 'Tarifa de Martillo de prueba' })
  400 |         await tap(amount)
  401 |         await amount.fill('0,01')
  402 |         await tap(page.getByRole('button', { name: 'Guardar tarifas', exact: true }))
  403 |         await expect.poll(() => f.writes.length).toBe(2)
  404 |         await tap(page.getByRole('tab', { name: 'Clientes', exact: true }))
  405 |         await tap(page.getByRole('button', { name: 'Desvincular cliente', exact: true }))
  406 |         await tap(
  407 |           page.getByRole('alertdialog').getByRole('button', { name: 'Cancelar', exact: true }),
  408 |         )
  409 |       }
  410 |       await installThirdPartiesApi(context, [
  411 |         ...Object.values(THIRD_PARTY_PERMISSIONS),
  412 |         'products.read',
  413 |         'price-lists.read',
  414 |       ])
  415 |       await signInThirdParties(page)
  416 |       await expect(
  417 |         page.getByRole('table', { name: 'Directorio de terceros', exact: true }),
  418 |       ).toBeVisible()
  419 |       await selectTheme(page, theme)
  420 |       await page.getByRole('link', { name: 'Nuevo', exact: true }).focus()
  421 |       await capture(page, `${name}-terceros-after`)
  422 |     })
  423 |   }
  424 | }
  425 | 
```