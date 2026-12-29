import { createRequire } from 'node:module'
import { writeFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'

const require = createRequire(new URL('../../../frontend/package.json', import.meta.url))
const { chromium } = require('@playwright/test')
const browser = await chromium.launch({ headless: true })
const observations = []
try {
  for (const viewport of [
    { name: 'desktop', width: 1440, height: 900 },
    { name: 'tablet', width: 768, height: 1024 },
    { name: 'mobile', width: 390, height: 844 },
  ]) {
    for (const theme of ['light', 'dark']) {
      const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: theme })
      const page = await context.newPage()
      await page.goto('https://nextjs-project-management-dashboard-kivo.shadcnadmin.com/', { waitUntil: 'networkidle' })
      await page.evaluate(() => document.fonts.ready)
      if ((await page.locator('html').getAttribute('class') ?? '').includes('dark') !== (theme === 'dark')) {
        await page.getByRole('button', { name: 'Toggle theme', exact: true }).click()
        const option = page.getByRole('menuitem', { name: theme === 'dark' ? 'Dark' : 'Light', exact: true })
        if (await option.isVisible()) await option.click()
        await page.waitForFunction((dark) => document.documentElement.classList.contains('dark') === dark, theme === 'dark')
      }
      await page.setViewportSize({ width: viewport.width, height: viewport.height })
      await page.evaluate(() => new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve))))
      const observation = await page.evaluate(() => ({
        url: location.href,
        theme: document.documentElement.classList.contains('dark') ? 'dark' : 'light',
        viewport: { width: innerWidth, height: innerHeight },
        documentWidth: document.documentElement.scrollWidth,
        font: getComputedStyle(document.body).fontFamily,
        background: getComputedStyle(document.body).backgroundColor,
        timestamp: new Date().toISOString(),
      }))
      if (observation.theme !== theme) throw new Error(`Kivo theme mismatch: ${theme}`)
      const file = `phase5-kivo-${viewport.name}-${theme}.png`
      await page.screenshot({ path: fileURLToPath(new URL(file, import.meta.url)) })
      observations.push({ file, ...observation })
      await context.close()
    }
  }
  await writeFile(new URL('phase5-kivo-captures.json', import.meta.url), JSON.stringify(observations, null, 2) + '\n')
  process.stdout.write(`Kivo: ${observations.length} rendered viewport/theme captures saved.\n`)
} finally { await browser.close() }
