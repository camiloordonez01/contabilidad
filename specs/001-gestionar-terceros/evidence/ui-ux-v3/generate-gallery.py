from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import html
import json

root = Path(__file__).resolve().parent
captures = sorted((root / 'captures').glob('*.png'))
manifest = []
for path in captures:
    with Image.open(path) as image:
        manifest.append({'file': path.relative_to(root).as_posix(), 'width': image.width, 'height': image.height, 'bytes': path.stat().st_size})
(root / 'captures.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
cards = ''.join('<figure><a href="' + item['file'] + '"><img loading="lazy" src="' + item['file'] + '" alt="' + html.escape(Path(item['file']).stem) + '"></a><figcaption>' + html.escape(Path(item['file']).stem) + '</figcaption></figure>' for item in manifest)
(root / 'gallery.html').write_text('''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Revisión de Terceros · 23 diciembre</title><style>body{font:14px system-ui;margin:24px;background:#eee;color:#181818}input{padding:12px;width:min(90%,600px)}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}figure{margin:0;padding:12px;background:white;border-radius:12px}img{width:100%;height:400px;object-fit:contain;object-position:top}figcaption{overflow-wrap:anywhere;padding-top:8px}</style><h1>Segunda revisión visual · Terceros</h1><p>Datos sintéticos. Resultados y límites en README.md. Abrir una imagen para ver su resolución original.</p><label>Filtrar <input id="filter" type="search"></label><p id="count"></p><main>''' + cards + '''</main><script>const input=document.querySelector('#filter');function update(){let n=0;for(const item of document.querySelectorAll('figure')){item.hidden=!item.textContent.toLowerCase().includes(input.value.toLowerCase());if(!item.hidden)n++}document.querySelector('#count').textContent=n+' capturas'}input.addEventListener('input',update);update()</script></html>''', encoding='utf-8')
rows = [('Directorio · acciones y badges', 'directory'), ('Más filtros', 'filters'), ('Ficha · resumen y documentos', 'detail-top'), ('Ficha · contacto', 'detail-contact'), ('Categorías', 'categories'), ('Modal categoría', 'category-modal'), ('Error categoría', 'category-modal-error'), ('Etiquetas', 'labels'), ('Modal etiqueta', 'label-modal'), ('Error etiqueta', 'label-modal-error')]
pairs = ['desktop-light', 'desktop-dark', 'tablet-light', 'tablet-dark', 'mobile-light', 'mobile-dark']
cell_w, cell_h = 400, 360
board = Image.new('RGB', (cell_w * len(pairs), cell_h * len(rows)), '#ddd')
draw = ImageDraw.Draw(board)
try:
    font = ImageFont.truetype('arial.ttf', 14)
except OSError:
    font = ImageFont.load_default()
for y, (label, suffix) in enumerate(rows):
    for x, pair in enumerate(pairs):
        draw.text((x * cell_w + 6, y * cell_h + 5), label + ' · ' + pair, fill='#111', font=font)
        path = root / 'captures' / (pair + '-polish-' + suffix + '.png')
        if path.exists():
            with Image.open(path) as image:
                image = image.convert('RGB')
                image.thumbnail((cell_w - 8, cell_h - 30))
                board.paste(image, (x * cell_w + (cell_w - image.width) // 2, y * cell_h + 27))
board.save(root / 'review-board.jpg', quality=94)
print(str(len(manifest)) + ' capturas indexadas; galería y comparación de seis pares generadas.')
