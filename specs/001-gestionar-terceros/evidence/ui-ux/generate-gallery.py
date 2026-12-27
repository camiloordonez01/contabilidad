from pathlib import Path
import html
import json
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
files = sorted(root.glob('captures/*.png')) + sorted(root.glob('reference/*.png'))
manifest = []
for path in files:
    with Image.open(path) as image:
        manifest.append({'file': path.relative_to(root).as_posix(), 'width': image.width, 'height': image.height, 'bytes': path.stat().st_size})
(root / 'captures.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
cards = ''.join('<figure><a href="' + html.escape(item['file']) + '"><img loading="lazy" src="' + html.escape(item['file']) + '" alt="' + html.escape(Path(item['file']).stem) + '"></a><figcaption>' + html.escape(Path(item['file']).stem) + '</figcaption></figure>' for item in manifest)
(root / 'gallery.html').write_text('''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Evidencia UI/UX · Terceros</title><style>body{font:14px system-ui;margin:24px;background:#ececec;color:#161616}h1{font-size:24px}input{padding:12px;width:min(90%,600px)}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}figure{margin:0;padding:12px;background:white;border-radius:12px}img{width:100%;height:340px;object-fit:contain;object-position:top}figcaption{overflow-wrap:anywhere;padding-top:8px}</style><h1>Evidencia UI/UX · Terceros</h1><p>Capturas de Chromium con datos sintéticos. Haz clic para abrir el archivo original. Consulta README.md y results.md para alcance, resultados y limitaciones.</p><label>Filtrar por recorrido, estado, tamaño o tema <input id="filter" type="search"></label><p id="count"></p><main>''' + cards + '''</main><script>const input=document.querySelector('#filter');function filter(){let n=0;for(const item of document.querySelectorAll('figure')){item.hidden=!item.textContent.toLowerCase().includes(input.value.toLowerCase());if(!item.hidden)n++}document.querySelector('#count').textContent=n+' capturas visibles'}input.addEventListener('input',filter);filter()</script></html>''', encoding='utf-8')

pairs = ['desktop-light', 'desktop-dark', 'tablet-light', 'tablet-dark', 'mobile-light', 'mobile-dark']
rows = [('Referencia Kivo', None), ('AX01 Directorio', 'AX01-directory'), ('AX02 Alta', 'AX02-create-validation'), ('AX03 Ficha', 'AX03-detail'), ('AX04 Historial', 'AX04-history'), ('AX05 Estado', 'AX05-status'), ('AX06 Categorías', 'AX06-categories'), ('AX06 Árbol profundo', 'AX06-deep-tree'), ('AX06 Cascada', 'AX06-disabled-branch'), ('AX07 Etiquetas', 'AX07-label-conflict'), ('AX08 Revisión', 'AX08-review'), ('AX09 Reanudación', 'AX09-resume'), ('AX10 Exportación', 'AX10-export')]
cell_w, cell_h = 360, 285
board = Image.new('RGB', (cell_w * 6, cell_h * len(rows)), '#dedede')
draw = ImageDraw.Draw(board)
try:
    font = ImageFont.truetype('arial.ttf', 13)
except OSError:
    font = ImageFont.load_default()
for row, (title, suffix) in enumerate(rows):
    for column, pair in enumerate(pairs):
        path = root / ('reference/kivo-' + pair + '.png' if suffix is None else 'captures/' + pair + '-' + suffix + '.png')
        x, y = column * cell_w, row * cell_h
        draw.text((x + 6, y + 4), title + ' · ' + pair, fill='#111111', font=font)
        if path.exists():
            with Image.open(path) as source:
                source = source.convert('RGB')
                source.thumbnail((cell_w - 8, cell_h - 24))
                board.paste(source, (x + (cell_w - source.width) // 2, y + 23))
board.save(root / 'review-board.jpg', quality=92)
print(str(len(manifest)) + ' capturas indexadas; gallery.html y review-board.jpg generados.')
