# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-pricing-ui.spec.ts >> typing a tariff keeps the same focused input through every keystroke
- Location: e2e\product-pricing-ui.spec.ts:14:1

# Error details

```
Error: expect(locator).toBeFocused() failed

Locator:  getByRole('textbox', { name: 'Tarifa de Martillo de prueba' })
Expected: focused
Received: inactive
Timeout:  5000ms

Call log:
  - Expect "toBeFocused" getByRole('textbox', { name: 'Tarifa de Martillo de prueba' }) with timeout 5000ms
  - waiting for getByRole('textbox', { name: 'Tarifa de Martillo de prueba' })
    14 × locator resolved to <input value="1" data-slot="input" inputmode="decimal" aria-invalid="false" aria-label="Tarifa de Martillo de prueba" class="h-9 w-full min-w-0 rounded-md border border-input bg-transparent px-3 py-1 text-base shadow-xs transition-[color,box-shadow] outline-none selection:bg-primary selection:text-primary-foreground file:inline-flex file:h-7 file:border-0 file:bg-transparent file:text-sm file:font-medium file:text-foreground placeholder:text-muted-foreground disabled:pointer-events-none disabled:curs…/>
       - unexpected value "inactive"

```

```yaml
- textbox "Tarifa de Martillo de prueba": "1"
```

# Test source

```ts
  1   | import { mkdir, writeFile } from 'node:fs/promises'
  2   | import { resolve } from 'node:path'
  3   | import { test, expect, type Page } from '@playwright/test'
  4   | import {
  5   |   choosePricingCustomer,
  6   |   installPricingApi,
  7   |   loginPricing,
  8   |   pricingIds,
  9   | } from './fixtures/pricing-api'
  10  | import { selectTheme } from './fixtures/single-identity-evidence'
  11  | 
  12  | const evidence = resolve('../specs/004-gestionar-productos/evidence/ui/precios')
  13  | 
  14  | test('typing a tariff keeps the same focused input through every keystroke', async ({ page, context }) => {
  15  |   await installPricingApi(context)
  16  |   await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  17  |   const amount = page.getByRole('textbox', { name: 'Tarifa de Martillo de prueba' })
  18  |   await amount.fill('')
  19  |   await amount.pressSequentially('12,34')
> 20  |   await expect(amount).toBeFocused()
      |                        ^ Error: expect(locator).toBeFocused() failed
  21  |   await expect(amount).toHaveValue('12,34')
  22  | })
  23  | 
  24  | test('commercial date defaults to the business day in Bogota at a UTC date boundary', async ({
  25  |   page,
  26  |   context,
  27  | }) => {
  28  |   await page.clock.install({ time: new Date('2027-01-01T02:00:00Z') })
  29  |   await installPricingApi(context)
  30  |   await loginPricing(page)
  31  |   await page.getByRole('button', { name: 'Consultar precio', exact: true }).click()
  32  |   await expect(page.getByLabel('Fecha', { exact: true })).toHaveValue('2026-12-31')
  33  | })
  34  | 
  35  | test('an ambiguous header save retries the identical proposal and operation', async ({
  36  |   page,
  37  |   context,
  38  | }) => {
  39  |   await installPricingApi(context)
  40  |   const writes: Record<string, unknown>[] = []
  41  |   await context.route('**/companies/*/price-lists', async (route) => {
  42  |     if (route.request().method() !== 'POST') return route.fallback()
  43  |     writes.push(route.request().postDataJSON())
  44  |     await route.fulfill(
  45  |       writes.length === 1
  46  |         ? { status: 503, json: { message: 'Resultado desconocido' } }
  47  |         : { status: 201, json: { data: { id: pricingIds.list, version: 1 } } },
  48  |     )
  49  |   })
  50  |   await loginPricing(page, '?vista=listas')
  51  |   await page.getByRole('button', { name: 'Nueva lista', exact: true }).click()
  52  |   await page.getByLabel('Nombre', { exact: true }).fill('Propuesta sin resultado conocido')
  53  |   await page.getByRole('button', { name: 'Guardar lista', exact: true }).click()
  54  |   await expect(page.getByRole('alert')).toContainText('Reintenta la misma operación')
  55  |   await expect(page.getByLabel('Nombre', { exact: true })).toBeDisabled()
  56  |   expect(writes).toHaveLength(1)
  57  |   await page.getByRole('button', { name: 'Reintentar guardado', exact: true }).click()
  58  |   await expect.poll(() => writes.length).toBe(2)
  59  |   expect(writes[1]).toEqual(writes[0])
  60  | })
  61  | 
  62  | test('list status conflict requires a newly reviewed impact and a new operation', async ({
  63  |   page,
  64  |   context,
  65  | }) => {
  66  |   const f = await installPricingApi(context, [
  67  |     'identity.profile.read',
  68  |     'products.read',
  69  |     'price-lists.read',
  70  |     'price-lists.status.update',
  71  |   ])
  72  |   const writes: Record<string, unknown>[] = []
  73  |   await context.route(`**/price-lists/${pricingIds.list}/status`, async (route) => {
  74  |     writes.push(route.request().postDataJSON())
  75  |     if (writes.length === 1) {
  76  |       f.list.version++
  77  |       f.list.impactToken = 'impact-refreshed'
  78  |       return route.fulfill({
  79  |         status: 409,
  80  |         json: { code: 'IMPACT_CHANGED', message: 'El impacto cambió.' },
  81  |       })
  82  |     }
  83  |     f.list.status = 'disabled'
  84  |     await route.fulfill({
  85  |       status: 200,
  86  |       json: { data: { id: f.list.id, version: f.list.version + 1 } },
  87  |     })
  88  |   })
  89  |   await loginPricing(page, `?vista=listas&id=${pricingIds.list}`)
  90  |   await page.getByRole('button', { name: 'Deshabilitar lista', exact: true }).click()
  91  |   await page
  92  |     .getByRole('alertdialog')
  93  |     .getByRole('button', { name: 'Deshabilitar lista', exact: true })
  94  |     .click()
  95  |   await expect(page.getByRole('alert')).toContainText('confirma de nuevo')
  96  |   expect(writes).toHaveLength(1)
  97  |   expect(writes[0]).toMatchObject({ expectedVersion: 1, expectedImpactToken: 'impact-initial' })
  98  |   await page.getByRole('button', { name: 'Deshabilitar lista', exact: true }).click()
  99  |   await page
  100 |     .getByRole('alertdialog')
  101 |     .getByRole('button', { name: 'Deshabilitar lista', exact: true })
  102 |     .click()
  103 |   await expect(page.getByRole('button', { name: 'Reactivar lista', exact: true })).toBeVisible()
  104 |   expect(writes[1]).toMatchObject({ expectedVersion: 2, expectedImpactToken: 'impact-refreshed' })
  105 |   expect(writes[1]?.operationId).not.toBe(writes[0]?.operationId)
  106 | })
  107 | 
  108 | test('header conflict never resends the proposal with a silently refreshed version', async ({
  109 |   page,
  110 |   context,
  111 | }) => {
  112 |   const f = await installPricingApi(context)
  113 |   const writes: Record<string, unknown>[] = []
  114 |   await context.route(`**/price-lists/${pricingIds.list}`, async (route) => {
  115 |     if (route.request().method() !== 'PATCH') return route.fallback()
  116 |     writes.push(route.request().postDataJSON())
  117 |     if (writes.length === 1) {
  118 |       f.list.version++
  119 |       f.list.name = 'Cabecera externa'
  120 |       return route.fulfill({
```