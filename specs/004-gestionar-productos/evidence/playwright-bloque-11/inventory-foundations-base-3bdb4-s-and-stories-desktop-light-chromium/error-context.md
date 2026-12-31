# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: inventory-foundations-baseline.spec.ts >> T003 Terceros and stories desktop light
- Location: e2e\inventory-foundations-baseline.spec.ts:33:5

# Error details

```
Error: page.goto: net::ERR_CONNECTION_REFUSED at http://127.0.0.1:6006/iframe.html?id=sistema-datos-datatable--default&viewMode=story&globals=theme:light
Call log:
  - navigating to "http://127.0.0.1:6006/iframe.html?id=sistema-datos-datatable--default&viewMode=story&globals=theme:light", waiting until "load"

```

# Test source

```ts
  1   | import { mkdir, writeFile } from 'node:fs/promises'
  2   | import { resolve } from 'node:path'
  3   | import { expect, test, type Page } from '@playwright/test'
  4   | import { installThirdPartiesApi, signInThirdParties } from './fixtures/third-parties-api'
  5   | import { selectTheme } from './fixtures/single-identity-evidence'
  6   | 
  7   | const evidence = resolve('../specs/004-gestionar-productos/evidence/ui')
  8   | const sizes = [
  9   |   { name: 'desktop', width: 1440, height: 900 },
  10  |   { name: 'tablet', width: 768, height: 1024 },
  11  |   { name: 'mobile', width: 390, height: 844 },
  12  | ] as const
  13  | 
  14  | async function capture(page: Page, name: string) {
  15  |   await mkdir(evidence, { recursive: true })
  16  |   await page.evaluate(() => document.fonts.ready)
  17  |   await page.screenshot({ path: resolve(evidence, `${name}.png`), animations: 'disabled' })
  18  |   const state = await page.evaluate(() => ({
  19  |     url: location.href,
  20  |     viewport: { width: innerWidth, height: innerHeight },
  21  |     theme: document.documentElement.classList.contains('dark') ? 'dark' : 'light',
  22  |     horizontalOverflow: document.documentElement.scrollWidth > innerWidth + 1,
  23  |     focus:
  24  |       document.activeElement?.getAttribute('aria-label') ??
  25  |       document.activeElement?.textContent?.trim().slice(0, 100),
  26  |     font: getComputedStyle(document.body).fontFamily,
  27  |   }))
  28  |   await writeFile(resolve(evidence, `${name}.json`), JSON.stringify(state, null, 2) + '\n')
  29  | }
  30  | 
  31  | for (const size of sizes)
  32  |   for (const theme of ['light', 'dark'] as const) {
  33  |     test(`T003 Terceros and stories ${size.name} ${theme}`, async ({ page, context }) => {
  34  |       await page.setViewportSize(size)
  35  |       const state = await installThirdPartiesApi(context)
  36  |       const template = state.parties[0]
  37  |       for (let index = 0; index < 29; index++)
  38  |         state.parties.push({
  39  |           ...template,
  40  |           id: `00000000-0000-4000-8000-${String(index + 500).padStart(12, '0')}`,
  41  |           legalName: `Referencia sintética de nombre extenso para lectura y navegación ${index + 1}`,
  42  |           identificationNumber: String(900100000 + index),
  43  |         })
  44  |       await signInThirdParties(page)
  45  |       await selectTheme(page, theme)
  46  |       await expect(
  47  |         page.getByRole('table', { name: 'Directorio de terceros', exact: true }),
  48  |       ).toBeVisible()
  49  |       const create = page.getByRole('link', { name: 'Nuevo', exact: true })
  50  |       await create.focus()
  51  |       await capture(page, `terceros-${size.name}-${theme}-directory-focus`)
  52  |       const pager = page.getByRole('navigation', { name: /Paginación/ }).last()
  53  |       const next = pager.getByRole('button', { name: 'Siguiente', exact: true })
  54  |       await next.scrollIntoViewIfNeeded()
  55  |       await expect(next).toBeEnabled()
  56  |       await next.focus()
  57  |       await capture(page, `terceros-${size.name}-${theme}-pagination-focus`)
  58  |       await page.keyboard.press('Enter')
  59  |       await expect(pager.getByText(/Página 2 de/)).toBeVisible()
  60  |       await create.click()
  61  |       const dialog = page.getByRole('dialog', { name: 'Nuevo tercero', exact: true })
  62  |       await expect(dialog).toBeVisible()
  63  |       await page.keyboard.press('Tab')
  64  |       expect(await dialog.evaluate((element) => element.contains(document.activeElement))).toBe(
  65  |         true,
  66  |       )
  67  |       await capture(page, `terceros-${size.name}-${theme}-form-focus`)
  68  |       await page.keyboard.press('Escape')
  69  |       await expect(dialog).not.toBeVisible()
  70  | 
  71  |       for (const story of ['datatable', 'remotedata', 'moneydisplay']) {
> 72  |         await page.goto(
      |                    ^ Error: page.goto: net::ERR_CONNECTION_REFUSED at http://127.0.0.1:6006/iframe.html?id=sistema-datos-datatable--default&viewMode=story&globals=theme:light
  73  |           `http://127.0.0.1:6006/iframe.html?id=sistema-datos-${story}--default&viewMode=story&globals=theme:${theme}`,
  74  |         )
  75  |         await expect(page.locator('#storybook-root')).not.toBeEmpty()
  76  |         await expect(page.locator('html')).toHaveClass(theme === 'dark' ? /dark/ : /light/)
  77  |         await capture(page, `story-${story}-${size.name}-${theme}`)
  78  |       }
  79  |     })
  80  | 
  81  |     test(`T003 Kivo ${size.name} ${theme}`, async ({ page }) => {
  82  |       test.setTimeout(60_000)
  83  |       await page.setViewportSize({ width: 1440, height: 900 })
  84  |       await page.emulateMedia({ colorScheme: theme })
  85  |       const response = await page.goto(
  86  |         'https://nextjs-project-management-dashboard-kivo.shadcnadmin.com/',
  87  |       )
  88  |       expect(response?.status()).toBe(200)
  89  |       await expect(page.getByRole('button', { name: 'Toggle theme', exact: true })).toBeVisible()
  90  |       if (
  91  |         (await page.locator('html').getAttribute('class'))?.includes('dark') !==
  92  |         (theme === 'dark')
  93  |       )
  94  |         await page.getByRole('button', { name: 'Toggle theme', exact: true }).click()
  95  |       await expect(page.locator('html')).toHaveClass(theme === 'dark' ? /dark/ : /light/)
  96  |       await page.setViewportSize(size)
  97  |       await capture(page, `kivo-${size.name}-${theme}`)
  98  |     })
  99  |   }
  100 | 
```