# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-taxonomy-real.spec.ts >> V6 · H4 taxonomy with real backend · T075, completion in block 10 >> combines category and label, counts active filters, shares the URL, resets page and clears criteria
- Location: e2e\product-taxonomy-real.spec.ts:71:3

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.selectOption: Test timeout of 30000ms exceeded.
Call log:
  - waiting for getByLabel('Categoría', { exact: true })

```

# Test source

```ts
  1   | import { test, expect, type Page } from '@playwright/test'
  2   | import { randomUUID } from 'node:crypto'
  3   | import { startIdentity } from './fixtures/real-identity'
  4   | 
  5   | test.use({ screenshot: 'only-on-failure' })
  6   | 
  7   | // T075: executable acceptance contract. Classification UI and visual acceptance close in T085.
  8   | test.describe('V6 · H4 taxonomy with real backend · T075, completion in block 10', () => {
  9   |   let fixture: Awaited<ReturnType<typeof startIdentity>>
  10  |   let root: string
  11  |   let headers: { Authorization: string }
  12  |   test.beforeAll(async () => {
  13  |     test.skip(!process.env.TEST_DATABASE_URL, 'Requires isolated TEST_DATABASE_URL ending in _test')
  14  |     test.setTimeout(90_000)
  15  |     fixture = await startIdentity()
  16  |     root = `${fixture.apiOrigin}/api/v1/companies/${fixture.companies.primary}`
  17  |   })
  18  |   test.afterAll(async () => {
  19  |     await fixture?.stop()
  20  |   })
  21  |   test.beforeEach(async ({ page }) => {
  22  |     await page.goto('/login')
  23  |     await page.getByLabel('Correo electrónico').fill(fixture.users.owner.email)
  24  |     await page.getByLabel('Contraseña', { exact: true }).fill(fixture.password)
  25  |     const login = page.waitForResponse((r) => r.url().endsWith('/auth/login'))
  26  |     await page.getByRole('button', { name: /Ingresar a mi cuenta/ }).click()
  27  |     const session = (await (await login).json()).data
  28  |     headers = { Authorization: `Bearer ${session.accessToken}` }
  29  |     page.on('request', (r) => {
  30  |       const authorization = r.headers()['authorization']
  31  |       if (authorization && r.url().startsWith(root)) headers.Authorization = authorization
  32  |     })
  33  |   })
  34  |   const create = async (page: Page, path: string, data: Record<string, unknown>) => {
  35  |     const response = await page.request.post(`${root}${path}`, {
  36  |       headers,
  37  |       data: { operationId: randomUUID(), ...data },
  38  |     })
  39  |     expect(response.status()).toBe(201)
  40  |     return (await response.json()).data as { id: string; version: number }
  41  |   }
  42  |   const article = (name: string, categoryId: string | null = null, labelIds: string[] = []) => ({
  43  |     name,
  44  |     kind: 'article',
  45  |     unitCode: 'UN',
  46  |     categoryId,
  47  |     labelIds,
  48  |   })
  49  | 
  50  |   test('creates Telas, Lavable and Exterior through the independent taxonomy directories', async ({
  51  |     page,
  52  |   }) => {
  53  |     for (const [view, heading, action, name] of [
  54  |       ['categorias', 'Categorías', 'Nueva categoría', `Telas ${randomUUID()}`],
  55  |       ['etiquetas', 'Etiquetas', 'Nueva etiqueta', `Lavable ${randomUUID()}`],
  56  |       ['etiquetas', 'Etiquetas', 'Nueva etiqueta', `Exterior ${randomUUID()}`],
  57  |     ]) {
  58  |       await page.goto(`/inventory/products?vista=${view}`)
  59  |       await expect(
  60  |         page.getByRole('heading', { level: 1, name: heading, exact: true }),
  61  |       ).toBeVisible()
  62  |       await page.getByRole('button', { name: action, exact: true }).click()
  63  |       const sheet = page.getByRole('dialog', { name: action, exact: true })
  64  |       await sheet.getByLabel('Nombre', { exact: true }).fill(name)
  65  |       await sheet.getByRole('button', { name: /Guardar/ }).click()
  66  |       await expect(sheet).not.toBeVisible()
  67  |       await expect(page.getByText(name, { exact: true }).first()).toBeVisible()
  68  |     }
  69  |   })
  70  | 
  71  |   test('combines category and label, counts active filters, shares the URL, resets page and clears criteria', async ({
  72  |     page,
  73  |   }) => {
  74  |     const category = await create(page, '/product-categories', { name: `Telas ${randomUUID()}` })
  75  |     const label = await create(page, '/product-labels', { name: `Lavable ${randomUUID()}` })
  76  |     const name = `Tela V6 ${randomUUID()}`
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
> 89  |     await page.getByLabel('Categoría', { exact: true }).selectOption(category.id)
      |                                                         ^ Error: locator.selectOption: Test timeout of 30000ms exceeded.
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
  177 |     ).toBeVisible()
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
```