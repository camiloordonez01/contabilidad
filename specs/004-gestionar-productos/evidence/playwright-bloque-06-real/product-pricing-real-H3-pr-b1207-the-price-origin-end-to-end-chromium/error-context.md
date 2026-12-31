# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-pricing-real.spec.ts >> H3 pricing with real backend · T055, completion in block 08 >> assigns a customer, cancels replacement, withdraws the link and verifies the price origin end to end
- Location: e2e\product-pricing-real.spec.ts:18:3

# Error details

```
Error: expect(received).toBe(expected) // Object.is equality

Expected: 201
Received: 404
```

# Test source

```ts
  1   | import { test, expect } from '@playwright/test'
  2   | import { startIdentity } from './fixtures/real-identity'
  3   | import { randomUUID } from 'node:crypto'
  4   | import { mkdir } from 'node:fs/promises'
  5   | import { resolve } from 'node:path'
  6   | 
  7   | test.describe('H3 pricing with real backend · T055, completion in block 08', () => {
  8   |   let fixture: Awaited<ReturnType<typeof startIdentity>>
  9   |   test.beforeAll(async () => {
  10  |     test.skip(!process.env.TEST_DATABASE_URL, 'Requires isolated TEST_DATABASE_URL')
  11  |     test.setTimeout(90_000)
  12  |     fixture = await startIdentity()
  13  |   })
  14  |   test.afterAll(async () => {
  15  |     await fixture?.stop()
  16  |   })
  17  | 
  18  |   test('assigns a customer, cancels replacement, withdraws the link and verifies the price origin end to end', async ({
  19  |     page,
  20  |   }) => {
  21  |     await page.goto('/login')
  22  |     await page.getByLabel('Correo electrónico').fill(fixture.users.owner.email)
  23  |     await page.getByLabel('Contraseña', { exact: true }).fill(fixture.password)
  24  |     const loggedIn = page.waitForResponse((response) => response.url().endsWith('/auth/login'))
  25  |     await page.getByRole('button', { name: /Ingresar a mi cuenta/ }).click()
  26  |     const session = (await (await loggedIn).json()).data
  27  |     const root = `${fixture.apiOrigin}/api/v1/companies/${fixture.companies.primary}`
  28  |     const headers = { Authorization: `Bearer ${session.accessToken}` }
  29  |     const createList = async (name: string) => {
  30  |       const response = await page.request.post(`${root}/price-lists`, {
  31  |         headers,
  32  |         data: { operationId: randomUUID(), name },
  33  |       })
> 34  |       expect(response.status()).toBe(201)
      |                                 ^ Error: expect(received).toBe(expected) // Object.is equality
  35  |       return (await response.json()).data
  36  |     }
  37  |     const productResponse = await page.request.post(`${root}/products`, {
  38  |       headers,
  39  |       multipart: {
  40  |         payload: JSON.stringify({
  41  |           operationId: randomUUID(),
  42  |           kind: 'article',
  43  |           name: `Martillo H3 ${randomUUID()}`,
  44  |           unitCode: 'UN',
  45  |           basePrice: '45.67',
  46  |         }),
  47  |       },
  48  |     })
  49  |     expect(productResponse.status()).toBe(201)
  50  |     const product = (await productResponse.json()).data
  51  |     const customerResponse = await page.request.post(`${root}/third-parties`, {
  52  |       headers,
  53  |       data: {
  54  |         personType: 'natural',
  55  |         givenNames: 'Cliente comercial H3',
  56  |         surnames: 'Prueba',
  57  |         classifications: ['customer'],
  58  |         identification: {
  59  |           issuerCountryCode: 'CO',
  60  |           type: 'citizenship_card',
  61  |           numberOriginal: '900300001',
  62  |         },
  63  |       },
  64  |     })
  65  |     expect(customerResponse.status()).toBe(201)
  66  |     const customer = (await customerResponse.json()).data
  67  |     const origin = await createList('Talleres H3')
  68  |     const destination = await createList('Minoristas H3')
  69  |     const tariff = await page.request.put(`${root}/price-lists/${origin.id}/items`, {
  70  |       headers,
  71  |       data: {
  72  |         operationId: randomUUID(),
  73  |         expectedVersion: origin.version,
  74  |         changes: [{ productId: product.id, amount: '0.00' }],
  75  |       },
  76  |     })
  77  |     expect(tariff.status()).toBe(200)
  78  |     const readAssignment = async () =>
  79  |       (
  80  |         await (
  81  |           await page.request.get(`${root}/product-customers/${customer.id}/price-list`, { headers })
  82  |         ).json()
  83  |       ).data
  84  |     const quote = async () =>
  85  |       (
  86  |         await (
  87  |           await page.request.post(`${root}/products/${product.id}/price-query`, {
  88  |             headers,
  89  |             data: { customerId: customer.id },
  90  |           })
  91  |         ).json()
  92  |       ).data
  93  |     await page.goto(`/inventory/products?vista=listas&id=${origin.id}`)
  94  |     await page.getByRole('button', { name: 'Asignar cliente', exact: true }).click()
  95  |     await page.getByRole('combobox', { name: /Cliente/ }).fill('Cliente comercial H3')
  96  |     await page.getByRole('option', { name: /Cliente comercial H3/ }).click()
  97  |     await page
  98  |       .getByRole('alertdialog')
  99  |       .getByRole('button', { name: /Asignar cliente|Confirmar/ })
  100 |       .click()
  101 |     await expect.poll(async () => (await readAssignment()).priceList?.id).toBe(origin.id)
  102 |     expect(await quote()).toMatchObject({
  103 |       source: 'list',
  104 |       reason: 'LIST_RATE',
  105 |       amount: '0.00',
  106 |       priceList: { id: origin.id },
  107 |     })
  108 | 
  109 |     await page.goto(`/inventory/products?vista=listas&id=${destination.id}`)
  110 |     await page.getByRole('button', { name: 'Asignar cliente', exact: true }).click()
  111 |     await page.getByRole('combobox', { name: /Cliente/ }).fill('Cliente comercial H3')
  112 |     await page.getByRole('option', { name: /Cliente comercial H3/ }).click()
  113 |     const replacement = page.getByRole('alertdialog')
  114 |     await expect(replacement).toContainText('Talleres H3')
  115 |     await expect(replacement).toContainText('Minoristas H3')
  116 |     await replacement.getByRole('button', { name: 'Cancelar', exact: true }).click()
  117 |     expect((await readAssignment()).priceList.id).toBe(origin.id)
  118 | 
  119 |     await page.goto(`/inventory/products?vista=listas&id=${origin.id}`)
  120 |     await page.getByRole('button', { name: 'Desvincular cliente', exact: true }).click()
  121 |     const unlink = page.getByRole('alertdialog')
  122 |     await expect(unlink).toContainText(
  123 |       'Cada producto volverá a su precio base. Los productos sin base quedarán sin precio definido',
  124 |     )
  125 |     await unlink.getByRole('button', { name: 'Desvincular cliente', exact: true }).click()
  126 |     await expect.poll(async () => (await readAssignment()).priceList).toBeNull()
  127 |     expect(await quote()).toMatchObject({
  128 |       source: 'base',
  129 |       reason: 'NO_ASSIGNMENT',
  130 |       amount: '45.67',
  131 |       priceList: null,
  132 |     })
  133 | 
  134 |     await page.goto(`/inventory/products?id=${product.id}`)
```