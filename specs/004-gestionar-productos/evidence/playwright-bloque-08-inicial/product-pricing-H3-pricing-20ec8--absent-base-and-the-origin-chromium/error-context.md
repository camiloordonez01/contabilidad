# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-pricing.spec.ts >> H3 pricing interaction acceptance · T055, implementation in block 08 >> distinguishes none: explicit zero, absent base and the origin
- Location: e2e\product-pricing.spec.ts:100:5

# Error details

```
Error: expect(locator).toBeVisible() failed

Locator: getByRole('heading', { name: 'Martillo de prueba', exact: true, level: 1 })
Expected: visible
Timeout: 5000ms
Error: element(s) not found

Call log:
  - Expect "toBeVisible" getByRole('heading', { name: 'Martillo de prueba', exact: true, level: 1 }) with timeout 5000ms
  - waiting for getByRole('heading', { name: 'Martillo de prueba', exact: true, level: 1 })

```

```yaml
- strong: Something went wrong!
- button "Hide Error"
- code: The requested module '/src/modules/inventory/products/components/pricing-confirmation.tsx' does not provide an export named 'pricingConflict'
```

# Test source

```ts
  102 |   })
  103 |   await context.route('**/api/v1/companies/**', async (route) => {
  104 |     const request = route.request()
  105 |     const path = new URL(request.url()).pathname
  106 |     const json = (data: unknown) => route.fulfill({ status: 200, json: { data } })
  107 |     if (path.endsWith('/price-query')) {
  108 |       const body = request.postDataJSON() as Record<string, unknown>
  109 |       queries.push(body)
  110 |       if (state.onQuery) return state.onQuery(route, body)
  111 |       return json({
  112 |         productId: product.id,
  113 |         customerId: body.customerId ?? null,
  114 |         date: body.date ?? '2026-12-29',
  115 |         unitCode: 'UN',
  116 |         currency: 'COP',
  117 |         ...state.quote,
  118 |       })
  119 |     }
  120 |     if (path.endsWith('/product-customers/search')) return json(page(customers))
  121 |     if (/\/product-customers\/[^/]+\/price-list$/.test(path)) {
  122 |       if (request.method() === 'GET') return json(state.assignment)
  123 |       const body = request.postDataJSON() as Record<string, unknown>
  124 |       writes.push(body)
  125 |       if (state.conflict) {
  126 |         state.conflict = false
  127 |         list.version++
  128 |         previous.version++
  129 |         state.assignment.version++
  130 |         return route.fulfill({
  131 |           status: 409,
  132 |           json: {
  133 |             statusCode: 409,
  134 |             code: 'STALE_VERSION',
  135 |             message: 'La asociación cambió. Revisa los datos y confirma de nuevo.',
  136 |           },
  137 |         })
  138 |       }
  139 |       state.assignment = {
  140 |         ...state.assignment,
  141 |         version: state.assignment.version + 1,
  142 |         priceList: body.priceListId === null ? null : list,
  143 |       }
  144 |       return json({ customerId: pricingIds.customer, version: state.assignment.version })
  145 |     }
  146 |     if (/\/price-lists\/[^/]+\/customers$/.test(path))
  147 |       return json(
  148 |         page([
  149 |           {
  150 |             ...customers[0],
  151 |             customerId: pricingIds.customer,
  152 |             version: state.assignment.version,
  153 |             priceListVersion: list.version,
  154 |           },
  155 |         ]),
  156 |       )
  157 |     if (/\/price-lists\/[^/]+\/items$/.test(path)) {
  158 |       if (request.method() === 'GET')
  159 |         return json(
  160 |           page([
  161 |             { ...product, productId: product.id, productVersion: product.version, amount: '12.34' },
  162 |           ]),
  163 |         )
  164 |       const body = request.postDataJSON() as Record<string, unknown>
  165 |       writes.push(body)
  166 |       if (state.conflict) {
  167 |         state.conflict = false
  168 |         product.version++
  169 |         product.basePrice = '8.00'
  170 |         return route.fulfill({
  171 |           status: 409,
  172 |           json: {
  173 |             code: 'STALE_VERSION',
  174 |             message: 'El precio base cambió. Revisa y confirma de nuevo.',
  175 |           },
  176 |         })
  177 |       }
  178 |       list.version++
  179 |       return json({ id: list.id, version: list.version })
  180 |     }
  181 |     if (/\/price-lists\/[^/]+$/.test(path))
  182 |       return json(path.endsWith(previous.id) ? previous : list)
  183 |     if (path.endsWith('/price-lists')) return json(page([list, previous]))
  184 |     if (path.endsWith('/product-units')) return json([{ code: 'UN', name: 'Unidad' }])
  185 |     if (path.endsWith('/products')) return json(page([product]))
  186 |     if (/\/products\/[^/]+$/.test(path)) return json(product)
  187 |     return route.fallback()
  188 |   })
  189 |   return state
  190 | }
  191 | 
  192 | export async function loginPricing(page: Page, search = `?id=${pricingIds.product}`) {
  193 |   await page.goto(`/inventory/products${search}`)
  194 |   await page.getByLabel('Correo electrónico').fill(account.email)
  195 |   await page.getByLabel('Contraseña', { exact: true }).fill('password123')
  196 |   await page.getByRole('button', { name: /Ingresar a mi cuenta/ }).click()
  197 |   await expect(page).toHaveURL(/\/inventory\/products/)
  198 |   await page.goto(`/inventory/products${search}`)
  199 |   if (!search.includes('vista=')) {
  200 |     await expect(
  201 |       page.getByRole('heading', { name: 'Martillo de prueba', exact: true, level: 1 }),
> 202 |     ).toBeVisible()
      |       ^ Error: expect(locator).toBeVisible() failed
  203 |   }
  204 | }
  205 | 
  206 | export async function choosePricingCustomer(page: Page, name = 'Ana Talleres') {
  207 |   await page.getByRole('combobox', { name: /Cliente/ }).fill(name.split(' ')[0])
  208 |   await page.getByRole('option', { name: new RegExp(name) }).click()
  209 | }
  210 | 
```