"""Build review sheets and an index from unmodified Playwright captures."""
import html
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'integrated-manifest.json').read_text(encoding='utf-8'))
conditions = [(1440, 'light', 'desktop'), (1440, 'dark', 'desktop'),
              (768, 'light', 'tablet'), (768, 'dark', 'tablet'),
              (390, 'light', 'mobile'), (390, 'dark', 'mobile')]
groups = [
    ['kivo', 'h1-form', 'h1-detail', 'h2-search', 'h2-gallery', 'third-parties-before'],
    ['kivo', 'h1-detail', 'h2-gallery', 'h2-error', 'h3-list', 'h4-directory', 'third-parties-before', 'third-parties-after', 'shared-read-only', 'shared-denied'],
]
for number, states in enumerate(groups, 1):
    sheet = Image.new('RGB', (2400, len(states) * 330), '#dddde1')
    draw = ImageDraw.Draw(sheet)
    for row, state in enumerate(states):
        for column, (width, theme, device) in enumerate(conditions):
            if state == 'kivo':
                path = root / f'ui/kivo-{device}-{theme}.png'
            elif state == 'shared-read-only':
                path = root / f'ui/shared-datatable-inventory-read-only-{width}-{theme}.png'
            elif state == 'shared-denied':
                path = root / f'ui/shared-remotedata-inventory-access-revoked-{width}-{theme}.png'
            else:
                path = root / f'ui/integrated-{state}-{width}-{theme}.png'
            draw.text((column * 400 + 8, row * 330 + 5), f'{state} / {width} / {theme}', fill='black')
            if not path.exists():
                draw.text((column * 400 + 8, row * 330 + 40), 'Missing capture', fill='red')
                continue
            with Image.open(path) as source:
                thumb = ImageOps.contain(source.convert('RGB'), (390, 300))
                sheet.paste(thumb, (column * 400 + (400 - thumb.width) // 2, row * 330 + 25))
    sheet.save(root / f'bloque-11-review-{number}.jpg', quality=94)

cards = []
for record in manifest:
    path = html.escape(record['file'])
    label = html.escape(f"{record['journey']} · {record['viewport']['width']} · {record['theme']} · {record['input']}")
    cards.append(f'<article><a href="{path}"><img loading="lazy" src="{path}" alt="{label}"></a><p>{label}</p></article>')
for path in sorted((root / 'ui').glob('shared-*.png')):
    relative = html.escape(path.relative_to(root).as_posix())
    cards.append(f'<article><a href="{relative}"><img loading="lazy" src="{relative}" alt="{html.escape(path.stem)}"></a><p>{html.escape(path.stem)}</p></article>')
(root / 'bloque-11-visual.html').write_text('''<!doctype html><html lang="es"><meta charset="utf-8"><title>Bloque 11 · evidencia integrada</title>
<style>body{font:15px system-ui;background:#eee;color:#222;margin:24px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}article{background:white;padding:12px}img{width:100%;height:300px;object-fit:contain}a{color:inherit}</style>
<h1>Evidencia integrada H1–H4</h1><p>Capturas originales. Abrir cada imagen para revisar a resolución completa. El manifiesto registra recorrido, tamaño, tema, interacción y URL sintética.</p><p><a href="integrated-manifest.json">Manifiesto</a> · <a href="us4-clasificacion-visual.html">Comparación anterior y Kivo</a></p><main>''' + ''.join(cards) + '</main></html>', encoding='utf-8')
print(json.dumps({'integrated': len(manifest), 'shared': len(list((root / 'ui').glob('shared-*.png'))), 'review_sheets': 2}))
