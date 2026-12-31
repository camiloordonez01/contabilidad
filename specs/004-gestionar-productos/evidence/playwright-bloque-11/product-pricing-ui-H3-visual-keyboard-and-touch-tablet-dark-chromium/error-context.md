# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-pricing-ui.spec.ts >> H3 visual keyboard and touch tablet dark
- Location: e2e\product-pricing-ui.spec.ts:322:5

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: expect(locator).toBeVisible() failed

Locator: getByRole('table', { name: 'Directorio de terceros', exact: true })
Expected: visible
Error: element(s) not found

Call log:
  - Expect "toBeVisible" getByRole('table', { name: 'Directorio de terceros', exact: true }) with timeout 5000ms
  - waiting for getByRole('table', { name: 'Directorio de terceros', exact: true })
  - Test timeout of 30000ms exceeded.

```

```yaml
- link "Saltar al contenido":
  - /url: "#main-content"
- list:
  - listitem:
    - button "balance. Toda la compañía Administrador"
- navigation "Navegación principal":
  - text: Mi cuenta
  - list:
    - listitem:
      - button "Terceros" [expanded]
      - list:
        - listitem:
          - link "Directorio":
            - /url: /third-parties?vista=directorio
        - listitem:
          - link "Categorías":
            - /url: /third-parties?vista=categorias
        - listitem:
          - link "Etiquetas":
            - /url: /third-parties?vista=etiquetas
    - listitem:
      - button "Inventario"
  - list:
    - listitem:
      - button "¿Necesitas una mano?"
- list:
  - listitem:
    - button "A Ana ana@example.com"
- button "Toggle Sidebar"
- banner:
  - button "Alternar barra lateral": Toggle Sidebar
  - navigation "Ubicación": Terceros
  - button "Cambiar tema"
- main:
  - heading "Directorio de terceros" [level=1]
  - paragraph: Gestiona las personas y empresas con las que trabajas.
  - link "Importar":
    - /url: /third-parties?vista=importacion&organizacionEstructura=all&status=active&page=1&pageSize=25
  - link "Nuevo":
    - /url: /third-parties?vista=directorio&organizacionEstructura=all&status=active&page=1&pageSize=25&panel=alta
  - region "Directorio de terceros":
    - 'region "Resultados: Directorio de terceros"':
      - region "Filtros de búsqueda":
        - text: Buscar por nombre o identificación
        - textbox "Buscar por nombre o identificación":
          - /placeholder: Buscar nombre o documento…
        - button "Aplicar buscar por nombre o identificación"
        - button "Más filtros": Filtrar
        - button "Exportar" [disabled]
      - status:
        - paragraph: Cargando terceros…
```

# Test source

```ts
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
  366 |       await page.getByText('Precio base', { exact: true }).scrollIntoViewIfNeeded()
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
> 418 |       ).toBeVisible()
      |         ^ Error: expect(locator).toBeVisible() failed
  419 |       await selectTheme(page, theme)
  420 |       await page.getByRole('link', { name: 'Nuevo', exact: true }).focus()
  421 |       await capture(page, `${name}-terceros-after`)
  422 |     })
  423 |   }
  424 | }
  425 | 
```