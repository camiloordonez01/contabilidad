const fs = require('node:fs/promises')
const path = require('node:path')
const { pathToFileURL } = require('node:url')
const root = path.resolve(__dirname, '../../..')
const { chromium } = require(path.join(root, 'frontend/node_modules/@playwright/test'))
const sizes = { desktop: [1440, 900], tablet: [768, 1024], mobile: [390, 844] }
const kinds = ['directory', 'form-error', 'confirmation', 'associations', 'filters', 'products-after', 'third-parties-after']
const figure = (rel, label) => `<figure><figcaption>${label}</figcaption><a href="${rel}" target="_blank"><img src="${rel}" alt="${label}"></a></figure>`
const style = '<style>body{font:14px system-ui;margin:0;background:#ddd;color:#111}section{display:grid;grid-template-columns:repeat(4,var(--width,360px));align-items:start}figure{margin:0;padding:6px;box-sizing:border-box}img{width:100%;height:auto;border:1px solid #aaa}h1,h2,header{margin:10px}figcaption{min-height:24px}a{color:inherit}details{padding:10px}</style>'
async function main() {
  const records = []
  let html = `<!doctype html><html lang="es"><meta charset="utf-8"><title>H4 · Comparación visual</title>${style}<header><h1>H4 · Clasificación · Bloque 10</h1><p>Referencia Kivo heredada de T004, mismos tamaños y temas. Composición propia con los componentes y tokens existentes. Abrir cada imagen para revisar a tamaño original.</p><label>Ancho de comparación <input type="range" min="240" max="960" value="360" oninput="document.body.style.setProperty('--width',this.value+'px')"></label></header>`
  let overview = `<!doctype html><html><meta charset="utf-8">${style}<h1>Referencia, directorio, formulario y consumidor · H4</h1>`
  let details = `<!doctype html><html><meta charset="utf-8">${style}<h1>Confirmación, filtros, asociaciones y Terceros · H4</h1>`
  for (const [size, viewport] of Object.entries(sizes)) for (const theme of ['light', 'dark']) {
    const heading = `<h2>${size} · ${theme} · ${viewport.join(' × ')}</h2>`
    const rel = (kind) => `ui/clasificacion/h4-${size}-${theme}-${kind}.png`
    html += heading + '<section>' + figure(`ui/kivo-${size}-${theme}.png`, 'Referencia Kivo')
    for (const kind of kinds) {
      const name = `h4-${size}-${theme}-${kind}`
      await fs.access(path.join(__dirname, rel(kind)))
      const state = JSON.parse(await fs.readFile(path.join(__dirname, `ui/clasificacion/${name}.json`), 'utf8'))
      if (state.overflow || state.viewport.width !== viewport[0] || state.viewport.height !== viewport[1] || state.theme !== theme) throw new Error(`Evidencia no válida: ${name}`)
      records.push({ name, ...state })
      html += figure(rel(kind), kind)
    }
    html += '</section><details><summary>Consumidores antes y stories compartidas</summary><section>'
    for (const [source, label] of [[`ui/precios/h3-${size}-${theme}-product-base.png`, 'Producto antes · H3'], [`ui/precios/h3-${size}-${theme}-terceros-after.png`, 'Terceros antes · H3'], [`ui/story-datatable-${size}-${theme}.png`, 'DataTable'], [`ui/story-remotedata-${size}-${theme}.png`, 'ListResults'], [`ui/story-moneydisplay-${size}-${theme}.png`, 'MoneyDisplay']]) {
      await fs.access(path.join(__dirname, source))
      html += figure(source, label)
    }
    html += '</section></details>'
    overview += heading + '<section>' + figure(`ui/kivo-${size}-${theme}.png`, 'Kivo') + ['directory', 'form-error', 'products-after'].map((kind) => figure(rel(kind), kind)).join('') + '</section>'
    details += heading + '<section>' + ['confirmation', 'filters', 'associations', 'third-parties-after'].map((kind) => figure(rel(kind), kind)).join('') + '</section>'
  }
  html += '<h2>Errores y recuperación</h2><section>' + ['h4-error', 'h4-empty-search'].map((name) => figure(`ui/clasificacion/${name}.png`, name)).join('') + '</section></html>'
  await fs.writeFile(path.join(__dirname, 'us4-clasificacion-visual.html'), html)
  await fs.writeFile(path.join(__dirname, 'us4-clasificacion-overview.html'), overview)
  await fs.writeFile(path.join(__dirname, 'us4-clasificacion-details.html'), details)
  const extraRecords = []
  for (const name of ['h4-error', 'h4-empty-search', 'h4-read-only', 'h4-rename-reactivate', 'h4-loading', 'h4-empty-collection', 'h4-ambiguous-save', 'h4-restricted-impact']) {
    await fs.access(path.join(__dirname, `ui/clasificacion/${name}.png`))
    const state = JSON.parse(await fs.readFile(path.join(__dirname, `ui/clasificacion/${name}.json`), 'utf8'))
    if (state.overflow || state.dialogOverflow) throw new Error(`Estado auxiliar recortado: ${name}`)
    extraRecords.push({ name, ...state })
  }
  await fs.writeFile(path.join(__dirname, 'us4-clasificacion-manifest.json'), JSON.stringify({ date: '2026-12-30', captures: records.length, extraCaptures: extraRecords.length, records, extraRecords }, null, 2) + '\n')
  const browser = await chromium.launch({ headless: true })
  const page = await browser.newPage({ viewport: { width: 1460, height: 900 }, deviceScaleFactor: 1 })
  for (const kind of ['overview', 'details']) {
    await page.goto(pathToFileURL(path.join(__dirname, `us4-clasificacion-${kind}.html`)).href)
    await page.locator('img').evaluateAll(async (images) => Promise.all(images.map((image) => image.decode().catch(() => undefined))))
    await page.screenshot({ path: path.join(__dirname, `us4-clasificacion-${kind}.png`), fullPage: true })
  }
  await browser.close()
  console.log(`H4: ${records.length} capturas verificadas; galería y dos láminas comparativas generadas.`)
}
main().catch((error) => { console.error(error.message); process.exitCode = 1 })
