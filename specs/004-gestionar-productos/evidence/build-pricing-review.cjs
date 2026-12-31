const fs = require('node:fs/promises')
const path = require('node:path')
const { pathToFileURL } = require('node:url')
const root = path.resolve(__dirname, '../../..')
const { chromium } = require(path.join(root, 'frontend/node_modules/@playwright/test'))
const sizes = { desktop: [1440, 900], tablet: [768, 1024], mobile: [390, 844] }
const kinds = ['directory', 'form', 'assignment', 'withdraw', 'unlink', 'product-base', 'quote', 'terceros-after']

async function main() {
  const records = []
  let html = `<!doctype html><html lang="es"><meta charset="utf-8"><title>H3 · Comparación visual</title><style>body{font:14px system-ui;margin:0;background:#ddd;color:#111}section{display:grid;grid-template-columns:repeat(8,var(--width,240px));align-items:start}figure{margin:0;padding:5px;box-sizing:border-box}img{width:100%;height:auto;border:1px solid #aaa}h1,h2,nav{margin:8px}figcaption{min-height:24px}a{color:inherit}details{padding:8px}header{padding:8px;background:#fff}details section{grid-template-columns:repeat(4,var(--width,240px))}</style><header><h1>H3 · Referencia y capturas finales</h1><p>2026-12-30 · Bloque 08. Cada enlace abre la captura original. Las vistas de precios tienen su propio contenido; conservan la carcasa y las composiciones del proyecto.</p><label>Anchura de comparación <input type="range" min="240" max="960" value="240" oninput="document.body.style.setProperty('--width',this.value+'px')"></label></header>`
  for (const theme of ['light', 'dark']) for (const [size, viewport] of Object.entries(sizes)) {
    html += `<h2>${size} · ${theme} · ${viewport.join(' × ')}</h2><section>`
    const overview = ['kivo', 'directory', 'form', 'assignment', 'withdraw', 'unlink', 'quote', 'terceros-after']
    const figure = (rel, label) => `<figure><figcaption>${label}</figcaption><a href="${rel}" target="_blank"><img src="${rel}" alt="${label}"></a></figure>`
    for (const kind of overview) html += figure(kind === 'kivo' ? `ui/kivo-${size}-${theme}.png` : `ui/precios/h3-${size}-${theme}-${kind}.png`, kind)
    html += '</section><details><summary>Base del producto y referencias previas de consumidores y stories</summary><section>'
    for (const [rel, label] of [[`ui/precios/h3-${size}-${theme}-product-base.png`, 'Base exacta del producto'], [`ui/terceros-${size}-${theme}-directory-focus.png`, 'Terceros antes'], [`ui/story-datatable-${size}-${theme}.png`, 'Story DataTable'], [`ui/story-remotedata-${size}-${theme}.png`, 'Story ListResults'], [`ui/story-moneydisplay-${size}-${theme}.png`, 'Story MoneyDisplay']]) html += figure(rel, label)
    if (size === 'desktop' && theme === 'light') html += figure('ui/productos-detalle-desktop.png', 'Ficha de producto antes · T034')
    if (size === 'mobile') html += figure(`ui/product-gallery-real-mobile-${theme}.png`, 'Ficha y galería antes · T051')
    html += '</section></details>'
    for (const kind of kinds) {
      const name = `h3-${size}-${theme}-${kind}`
      const state = JSON.parse(await fs.readFile(path.join(__dirname, `ui/precios/${name}.json`), 'utf8'))
      if (state.overflow || state.viewport.width !== viewport[0] || state.viewport.height !== viewport[1] || state.theme !== theme || !state.font.includes('Instrument Sans') || /customerId|900100|Ana|Beatriz|date=/.test(state.path)) throw new Error(`Evidencia inválida: ${name}`)
      await fs.access(path.join(__dirname, `ui/precios/${name}.png`))
      records.push({ name, ...state })
    }
  }
  html += '</html>'
  const file = path.join(__dirname, 'us3-precios-visual.html')
  await fs.writeFile(file, html, 'utf8')
  await fs.writeFile(path.join(__dirname, 'us3-precios-manifest.json'), JSON.stringify({ date: '2026-12-30', captures: records.length, records }, null, 2))
  const browser = await chromium.launch()
  const page = await browser.newPage({ viewport: { width: 1920, height: 1200 } })
  await page.goto(pathToFileURL(file).href)
  await page.evaluate(() => Promise.all(Array.from(document.images).map((img) => img.decode())))
  await page.screenshot({ path: path.join(__dirname, 'us3-precios-comparacion.png'), fullPage: true })
  await browser.close()
  console.log(`H3: ${records.length} capturas verificadas; seis combinaciones de viewport/tema; sin desbordamiento ni datos de cliente en la URL.`)
}
main().catch((error) => { console.error(error.message); process.exitCode = 1 })
