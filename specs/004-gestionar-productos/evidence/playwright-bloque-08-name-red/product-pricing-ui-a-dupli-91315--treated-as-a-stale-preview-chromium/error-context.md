# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-pricing-ui.spec.ts >> a duplicate list name stays editable without being treated as a stale preview
- Location: e2e\product-pricing-ui.spec.ts:21:1

# Error details

```
Error: expect(locator).toContainText(expected) failed

Locator: getByRole('alert')
Expected substring: "Ya existe una lista"
Received string:    "Los datos cambiaron. Revisa los datos actualizados y confirma de nuevo. Cierra este panel y vuelve a editar para revisar la versión actual."
Timeout: 5000ms

Call log:
  - Expect "toContainText" getByRole('alert') with timeout 5000ms
  - waiting for getByRole('alert')
    14 × locator resolved to <p role="alert" class="rounded-lg border border-destructive/40 bg-destructive/10 p-3 text-sm">Los datos cambiaron. Revisa los datos actualizado…</p>
       - unexpected value "Los datos cambiaron. Revisa los datos actualizados y confirma de nuevo. Cierra este panel y vuelve a editar para revisar la versión actual."

```

```yaml
- alert: Los datos cambiaron. Revisa los datos actualizados y confirma de nuevo. Cierra este panel y vuelve a editar para revisar la versión actual.
```

# Test source

```ts
  1   | import { mkdir, writeFile } from 'node:fs/promises'
  2   | import { resolve } from 'node:path'
  3   | import { test, expect, type Page, type Locator } from '@playwright/test'
  4   | import {
  5   |   choosePricingCustomer,
  6   |   installPricingApi,
  7   |   loginPricing,
  8   |   pricingIds,
  9   | } from './fixtures/pricing-api'
  10  | import { selectTheme } from './fixtures/single-identity-evidence'
  11  | import { installThirdPartiesApi } from './fixtures/third-parties-api'
  12  | import { THIRD_PARTY_PERMISSIONS } from '../src/modules/third-parties/permissions'
  13  | 
  14  | async function enter(control: Locator) {
  15  |   await control.focus()
  16  |   await control.press('Enter')
  17  | }
  18  | 
  19  | const evidence = resolve('../specs/004-gestionar-productos/evidence/ui/precios')
  20  | 
  21  | test('a duplicate list name stays editable without being treated as a stale preview', async ({ page, context }) => {
  22  |   await installPricingApi(context)
  23  |   const writes: Record<string, unknown>[] = []
  24  |   await context.route(`**/price-lists/${pricingIds.list}`, async (route) => {
  25  |     if (route.request().method() !== 'PATCH') return route.fallback()
  26  |     writes.push(route.request().postDataJSON())
  27  |     await route.fulfill(writes.length === 1 ? { status: 409, json: { code: 'NAME_CONFLICT', message: 'Ya existe una lista con ese nombre.' } } : { status: 200, json: { data: { id: pricingIds.list, version: 2 } } })
  28  |   })
  29  |   await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  30  |   await page.getByRole('button', { name: 'Editar lista', exact: true }).click()
  31  |   await page.getByRole('button', { name: 'Guardar lista', exact: true }).click()
> 32  |   await expect(page.getByRole('alert')).toContainText('Ya existe una lista')
      |                                         ^ Error: expect(locator).toContainText(expected) failed
  33  |   await expect(page.getByRole('button', { name: 'Guardar lista', exact: true })).toBeEnabled()
  34  |   await page.getByLabel('Nombre', { exact: true }).fill('Nombre disponible')
  35  |   await page.getByRole('button', { name: 'Guardar lista', exact: true }).click()
  36  |   await expect.poll(() => writes.length).toBe(2)
  37  |   expect(writes[1]?.expectedVersion).toBe(1)
  38  |   expect(writes[1]?.operationId).not.toBe(writes[0]?.operationId)
  39  | })
  40  | 
  41  | test('directory retry separates an empty collection from a search without matches', async ({ page, context }) => {
  42  |   await installPricingApi(context)
  43  |   let unavailable = true
  44  |   await context.route('**/price-lists?*', async (route) => route.fulfill(unavailable ? { status: 503, json: { message: 'No disponible' } } : { status: 200, json: { data: { items: [], total: 0, page: 1, pageSize: 25 } } }))
  45  |   await loginPricing(page, '?vista=listas')
  46  |   await expect(page.getByRole('alert')).toBeVisible()
  47  |   unavailable = false
  48  |   await page.getByRole('button', { name: 'Reintentar', exact: true }).click()
  49  |   await expect(page.getByText('Sin listas de precios', { exact: true })).toBeVisible()
  50  |   await page.getByRole('textbox', { name: 'Buscar listas' }).fill('inexistente')
  51  |   await expect(page.getByText('No encontramos listas', { exact: true })).toBeVisible()
  52  |   await page.getByRole('button', { name: 'Limpiar filtros', exact: true }).click()
  53  |   await expect(page.getByRole('textbox', { name: 'Buscar listas' })).toHaveValue('')
  54  | })
  55  | 
  56  | test('typing a tariff keeps the same focused input through every keystroke', async ({
  57  |   page,
  58  |   context,
  59  | }) => {
  60  |   await installPricingApi(context)
  61  |   await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  62  |   const amount = page.getByRole('textbox', { name: 'Tarifa de Martillo de prueba' })
  63  |   await amount.fill('')
  64  |   await amount.pressSequentially('12,34')
  65  |   await expect(amount).toBeFocused()
  66  |   await expect(amount).toHaveValue('12,34')
  67  | })
  68  | 
  69  | test('commercial date defaults to the business day in Bogota at a UTC date boundary', async ({
  70  |   page,
  71  |   context,
  72  | }) => {
  73  |   await page.clock.install({ time: new Date('2027-01-01T02:00:00Z') })
  74  |   await installPricingApi(context)
  75  |   await loginPricing(page)
  76  |   await page.getByRole('button', { name: 'Consultar precio', exact: true }).click()
  77  |   await expect(page.getByLabel('Fecha', { exact: true })).toHaveValue('2026-12-31')
  78  | })
  79  | 
  80  | test('an ambiguous header save retries the identical proposal and operation', async ({
  81  |   page,
  82  |   context,
  83  | }) => {
  84  |   await installPricingApi(context)
  85  |   const writes: Record<string, unknown>[] = []
  86  |   await context.route('**/companies/*/price-lists', async (route) => {
  87  |     if (route.request().method() !== 'POST') return route.fallback()
  88  |     writes.push(route.request().postDataJSON())
  89  |     await route.fulfill(
  90  |       writes.length === 1
  91  |         ? { status: 503, json: { message: 'Resultado desconocido' } }
  92  |         : { status: 201, json: { data: { id: pricingIds.list, version: 1 } } },
  93  |     )
  94  |   })
  95  |   await loginPricing(page, '?vista=listas')
  96  |   await page.getByRole('button', { name: 'Nueva lista', exact: true }).click()
  97  |   await page.getByLabel('Nombre', { exact: true }).fill('Propuesta sin resultado conocido')
  98  |   await page.getByRole('button', { name: 'Guardar lista', exact: true }).click()
  99  |   await expect(page.getByRole('alert')).toContainText('Reintenta la misma operación')
  100 |   await expect(page.getByLabel('Nombre', { exact: true })).toBeDisabled()
  101 |   expect(writes).toHaveLength(1)
  102 |   await page.getByRole('button', { name: 'Reintentar guardado', exact: true }).click()
  103 |   await expect.poll(() => writes.length).toBe(2)
  104 |   expect(writes[1]).toEqual(writes[0])
  105 | })
  106 | 
  107 | test('list status conflict requires a newly reviewed impact and a new operation', async ({
  108 |   page,
  109 |   context,
  110 | }) => {
  111 |   const f = await installPricingApi(context, [
  112 |     'identity.profile.read',
  113 |     'products.read',
  114 |     'price-lists.read',
  115 |     'price-lists.status.update',
  116 |   ])
  117 |   const writes: Record<string, unknown>[] = []
  118 |   await context.route(`**/price-lists/${pricingIds.list}/status`, async (route) => {
  119 |     writes.push(route.request().postDataJSON())
  120 |     if (writes.length === 1) {
  121 |       f.list.version++
  122 |       f.list.impactToken = 'impact-refreshed'
  123 |       return route.fulfill({
  124 |         status: 409,
  125 |         json: { code: 'IMPACT_CHANGED', message: 'El impacto cambió.' },
  126 |       })
  127 |     }
  128 |     f.list.status = 'disabled'
  129 |     await route.fulfill({
  130 |       status: 200,
  131 |       json: { data: { id: f.list.id, version: f.list.version + 1 } },
  132 |     })
```