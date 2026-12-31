# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-taxonomy-real.spec.ts >> V6 · H4 taxonomy with real backend · T075, completion in block 10 >> warns, cancels and requires a second confirmation when the linked set changes with the same count
- Location: e2e\product-taxonomy-real.spec.ts:166:3

# Error details

```
Error: expect(locator).toBeVisible() failed

Locator: getByRole('heading', { name: /Exterior/, level: 1 })
Expected: visible
Timeout: 5000ms
Error: element(s) not found

Call log:
  - Expect "toBeVisible" getByRole('heading', { name: /Exterior/, level: 1 }) with timeout 5000ms
  - waiting for getByRole('heading', { name: /Exterior/, level: 1 })

```

```yaml
- link "Saltar al contenido":
  - /url: "#main-content"
- list:
  - listitem:
    - button "balance. Toda la compañía Fixture fixture-company-owner"
- navigation "Navegación principal":
  - text: Mi cuenta
  - list:
    - listitem:
      - button "Terceros"
    - listitem:
      - button "Inventario" [expanded]
      - list:
        - listitem:
          - link "Productos":
            - /url: /inventory/products
        - listitem:
          - link "Listas de precios":
            - /url: /inventory/products?vista=listas
    - listitem:
      - button "Configuraciones"
  - list:
    - listitem:
      - button "¿Necesitas una mano?"
- list:
  - listitem:
    - button "CP Cuenta principal 05ac994d-0fb2-4afc-ad85-18c3f1fdaa4e@example.com"
- button "Toggle Sidebar"
- banner:
  - button "Alternar barra lateral": Toggle Sidebar
  - navigation "Ubicación": Inventario Productos
  - button "Cambiar tema"
- main:
  - navigation "Vistas de inventario":
    - button "Productos"
    - button "Listas de precios"
  - heading "Productos" [level=1]
  - paragraph: Administra artículos y servicios con una identidad estable.
  - region "Directorio de productos":
    - heading "Productos" [level=2]
    - paragraph: Artículos y servicios de toda la compañía.
    - button "Nuevo producto"
    - text: Buscar productos
    - textbox "Buscar productos":
      - /placeholder: Buscar por nombre, referencia o código
    - combobox "Estado":
      - option "Activos" [selected]
      - option "Inactivos"
      - option "Todos"
    - button "Más filtros"
    - 'region "Desplazar tabla: Directorio de productos"':
      - table "Directorio de productos":
        - caption: Directorio de productos
        - rowgroup:
          - row "Producto Referencia Tipo Unidad Precio base Estado":
            - columnheader "Producto":
              - button "Producto"
            - columnheader "Referencia":
              - button "Referencia"
            - columnheader "Tipo":
              - button "Tipo"
            - columnheader "Unidad":
              - button "Unidad"
            - columnheader "Precio base":
              - button "Precio base"
            - columnheader "Estado":
              - button "Estado"
        - rowgroup:
          - row "Sin foto Características 6f52adf5-25a6-47cb-aca9-41d20febc7c8 — Artículo UN Sin precio definido Activo":
            - cell "Sin foto Características 6f52adf5-25a6-47cb-aca9-41d20febc7c8":
              - text: Sin foto
              - button "Características 6f52adf5-25a6-47cb-aca9-41d20febc7c8"
            - cell "—"
            - cell "Artículo"
            - cell "UN"
            - cell "Sin precio definido"
            - cell "Activo"
          - row "Sin foto Exterior A 7ef876a7-3fd0-4040-af5d-8f5bbc25cd1e — Artículo UN Sin precio definido Activo":
            - cell "Sin foto Exterior A 7ef876a7-3fd0-4040-af5d-8f5bbc25cd1e":
              - text: Sin foto
              - button "Exterior A 7ef876a7-3fd0-4040-af5d-8f5bbc25cd1e"
            - cell "—"
            - cell "Artículo"
            - cell "UN"
            - cell "Sin precio definido"
            - cell "Activo"
          - row "Sin foto Exterior B 980e8268-8e4e-43dc-8b9b-ab5e428b11be — Artículo UN Sin precio definido Activo":
            - cell "Sin foto Exterior B 980e8268-8e4e-43dc-8b9b-ab5e428b11be":
              - text: Sin foto
              - button "Exterior B 980e8268-8e4e-43dc-8b9b-ab5e428b11be"
            - cell "—"
            - cell "Artículo"
            - cell "UN"
            - cell "Sin precio definido"
            - cell "Activo"
          - row "Sin foto Servicio V6 0e87590c-d758-4cde-977b-f9e54242a419 — Servicio UN Sin precio definido Activo":
            - cell "Sin foto Servicio V6 0e87590c-d758-4cde-977b-f9e54242a419":
              - text: Sin foto
              - button "Servicio V6 0e87590c-d758-4cde-977b-f9e54242a419"
            - cell "—"
            - cell "Servicio"
            - cell "UN"
            - cell "Sin precio definido"
            - cell "Activo"
    - text: 1–4 de 4
    - button "Anterior" [disabled]
    - button "Siguiente" [disabled]
```

# Test source

```ts
  77  |     await create(page, '/products', {
  78  |       ...article(name, category.id, [label.id]),
  79  |       fields: [
  80  |         { name: 'Ancho', value: '150 cm' },
  81  |         { name: 'Composición', value: 'algodón' },
  82  |       ],
  83  |     })
  84  |     for (let index = 0; index < 26; index++)
  85  |       await create(page, '/products', article(`Relleno V6 ${randomUUID()}`))
  86  |     await page.goto('/inventory/products?page=2')
  87  |     await expect(page.getByRole('button', { name: 'Anterior', exact: true })).toBeEnabled()
  88  |     await page.getByRole('button', { name: /Más filtros/ }).click()
  89  |     await page.getByLabel('Categoría', { exact: true }).selectOption(category.id)
  90  |     await page.getByLabel('Etiqueta', { exact: true }).selectOption(label.id)
  91  |     const apply = page.getByRole('button', { name: 'Aplicar filtros', exact: true })
  92  |     if (await apply.isVisible()) await apply.click()
  93  |     await expect(page.getByRole('button', { name: /Más filtros.*2/ })).toBeVisible()
  94  |     await expect(page).toHaveURL(new RegExp(`categoryId=${category.id}`))
  95  |     await expect(page).toHaveURL(new RegExp(`labelId=${label.id}`))
  96  |     expect(new URL(page.url()).searchParams.get('page') ?? '1').toBe('1')
  97  |     await expect(page.getByRole('link', { name, exact: true })).toBeVisible()
  98  |     await expect(page.getByRole('button', { name: 'Anterior', exact: true })).toBeDisabled()
  99  |     await page.reload()
  100 |     await expect(page.getByRole('link', { name, exact: true })).toBeVisible()
  101 |     await page.getByRole('button', { name: 'Limpiar filtros', exact: true }).click()
  102 |     expect(new URL(page.url()).searchParams.get('categoryId')).toBeNull()
  103 |     expect(new URL(page.url()).searchParams.get('labelId')).toBeNull()
  104 |     await expect(
  105 |       page.getByRole('button', { name: 'Limpiar filtros', exact: true }),
  106 |     ).not.toBeVisible()
  107 |   })
  108 | 
  109 |   test('rejects a repeated field name, preserves written values and removes the last service field', async ({
  110 |     page,
  111 |   }) => {
  112 |     const product = await create(page, '/products', {
  113 |       ...article(`Características ${randomUUID()}`),
  114 |       fields: [
  115 |         { name: 'Ancho', value: '150 cm' },
  116 |         { name: 'Composición', value: 'algodón' },
  117 |       ],
  118 |     })
  119 |     await page.goto(`/inventory/products?id=${product.id}`)
  120 |     await page.getByRole('button', { name: 'Editar', exact: true }).click()
  121 |     const sheet = page.getByRole('dialog', { name: 'Editar producto', exact: true })
  122 |     await sheet.getByRole('button', { name: 'Añadir campo', exact: true }).click()
  123 |     const fields = sheet
  124 |       .getByRole('list', { name: 'Características del producto' })
  125 |       .getByRole('listitem')
  126 |     await fields.nth(2).getByLabel('Nombre', { exact: true }).fill(' ancho ')
  127 |     await fields.nth(2).getByLabel('Valor escrito', { exact: true }).fill('001,50 kg')
  128 |     await sheet.getByRole('button', { name: 'Guardar producto', exact: true }).click()
  129 |     await expect(
  130 |       sheet.getByText('No repitas el nombre de una característica.').first(),
  131 |     ).toBeVisible()
  132 |     await fields.nth(2).getByLabel('Nombre', { exact: true }).fill('Peso')
  133 |     await sheet.getByRole('button', { name: 'Guardar producto', exact: true }).click()
  134 |     await expect(sheet).not.toBeVisible()
  135 |     const saved = await page.request.get(`${root}/products/${product.id}`, { headers })
  136 |     expect((await saved.json()).data.fields).toEqual(
  137 |       expect.arrayContaining([
  138 |         expect.objectContaining({ name: 'Ancho', value: '150 cm' }),
  139 |         expect.objectContaining({ name: 'Composición', value: 'algodón' }),
  140 |         expect.objectContaining({ name: 'Peso', value: '001,50 kg' }),
  141 |       ]),
  142 |     )
  143 |     const service = await create(page, '/products', {
  144 |       ...article(`Servicio V6 ${randomUUID()}`),
  145 |       kind: 'service',
  146 |       fields: [],
  147 |     })
  148 |     await page.goto(`/inventory/products?id=${service.id}`)
  149 |     await page.getByRole('button', { name: 'Editar', exact: true }).click()
  150 |     await sheet.getByRole('button', { name: 'Añadir campo', exact: true }).click()
  151 |     await fields.first().getByLabel('Nombre', { exact: true }).fill('Duración')
  152 |     await fields.first().getByLabel('Valor escrito', { exact: true }).fill('0030 minutos')
  153 |     await sheet.getByRole('button', { name: 'Guardar producto', exact: true }).click()
  154 |     await expect(sheet).not.toBeVisible()
  155 |     await page.getByRole('button', { name: 'Editar', exact: true }).click()
  156 |     await fields.first().getByRole('button', { name: 'Retirar', exact: true }).click()
  157 |     await sheet.getByRole('button', { name: 'Guardar producto', exact: true }).click()
  158 |     await expect(sheet).not.toBeVisible()
  159 |     const final = await page.request.get(`${root}/products/${service.id}`, { headers })
  160 |     expect((await final.json()).data.fields).toEqual([])
  161 |     await expect(
  162 |       page.getByRole('heading', { name: 'Características', exact: true }),
  163 |     ).not.toBeVisible()
  164 |   })
  165 | 
  166 |   test('warns, cancels and requires a second confirmation when the linked set changes with the same count', async ({
  167 |     page,
  168 |   }) => {
  169 |     const label = await create(page, '/product-labels', { name: `Exterior ${randomUUID()}` })
  170 |     const firstData = article(`Exterior A ${randomUUID()}`, null, [label.id])
  171 |     const secondData = article(`Exterior B ${randomUUID()}`)
  172 |     const first = await create(page, '/products', firstData)
  173 |     const second = await create(page, '/products', secondData)
  174 |     await page.goto(`/inventory/products?vista=etiquetas&id=${label.id}`)
  175 |     await expect(
  176 |       page.getByRole('heading', { level: 1, name: new RegExp('Exterior') }),
> 177 |     ).toBeVisible()
      |       ^ Error: expect(locator).toBeVisible() failed
  178 |     await page.getByRole('button', { name: 'Deshabilitar etiqueta', exact: true }).click()
  179 |     const dialog = page.getByRole('alertdialog')
  180 |     await expect(dialog).toContainText(/1 producto/)
  181 |     await dialog.getByRole('button', { name: 'Cancelar', exact: true }).click()
  182 |     expect(
  183 |       (await (await page.request.get(`${root}/product-labels/${label.id}`, { headers })).json())
  184 |         .data.status,
  185 |     ).toBe('active')
  186 |     await page.getByRole('button', { name: 'Deshabilitar etiqueta', exact: true }).click()
  187 |     for (const [id, data] of [
  188 |       [first.id, { ...firstData, labelIds: [] }],
  189 |       [second.id, { ...secondData, labelIds: [label.id] }],
  190 |     ] as const) {
  191 |       const response = await page.request.patch(`${root}/products/${id}`, {
  192 |         headers,
  193 |         data: { ...data, operationId: randomUUID(), expectedVersion: 1 },
  194 |       })
  195 |       expect(response.status()).toBe(200)
  196 |     }
  197 |     await dialog.getByRole('button', { name: 'Deshabilitar etiqueta', exact: true }).click()
  198 |     await expect(
  199 |       page.getByText('Los vínculos cambiaron. Revisa el impacto antes de confirmar', {
  200 |         exact: false,
  201 |       }),
  202 |     ).toBeVisible()
  203 |     expect(
  204 |       (await (await page.request.get(`${root}/product-labels/${label.id}`, { headers })).json())
  205 |         .data.status,
  206 |     ).toBe('active')
  207 |     const cancel = dialog.getByRole('button', { name: 'Cancelar', exact: true })
  208 |     if (await cancel.isVisible()) await cancel.click()
  209 |     await page.getByRole('button', { name: 'Deshabilitar etiqueta', exact: true }).click()
  210 |     await dialog.getByRole('button', { name: 'Deshabilitar etiqueta', exact: true }).click()
  211 |     await expect(
  212 |       page.getByRole('button', { name: 'Reactivar etiqueta', exact: true }),
  213 |     ).toBeVisible()
  214 |     const linked = await page.request.get(`${root}/products/${second.id}`, { headers })
  215 |     expect((await linked.json()).data.labels).toEqual([
  216 |       expect.objectContaining({ id: label.id, status: 'disabled' }),
  217 |     ])
  218 |   })
  219 | })
  220 | 
```