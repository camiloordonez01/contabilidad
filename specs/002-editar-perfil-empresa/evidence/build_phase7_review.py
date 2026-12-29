"""Build review sheets from original screenshots; never modify the originals."""
from pathlib import Path
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path(__file__).resolve().parent
devices = [('desktop', 1440, 900), ('tablet', 768, 1024), ('mobile', 390, 844)]
sources = {
    'Kivo': 'phase5-kivo-{device}-{theme}.png',
    'A': 'phase7-a-{device}-{theme}.png',
    'B': 'phase6-b-{device}-{theme}.png',
    'F': 'phase5-f-transparent-{device}-{theme}.png',
    'G': 'phase6-g-{device}-{theme}.png',
}
additional_sources = {
    'C': 'phase4-c-{device}-{theme}.png',
    'D': 'phase5-d-{device}-{theme}.png',
    'E': 'phase5-e-{device}-{theme}.png',
}
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 14)
manifest = []
for theme in ['light', 'dark']:
    sheet = Image.new('RGB', (2100, 1950), '#dddddd')
    draw = ImageDraw.Draw(sheet)
    for row, (device, width, height) in enumerate(devices):
        for col, (route, pattern) in enumerate(sources.items()):
            file = root / pattern.format(device=device, theme=theme)
            if not file.is_file():
                raise FileNotFoundError(file.name)
            with Image.open(file) as original:
                manifest.append({
                    'file': file.name,
                    'route': route,
                    'viewport': {'width': width, 'height': height},
                    'theme': theme,
                    'pngSize': list(original.size),
                    'sha256': hashlib.sha256(file.read_bytes()).hexdigest(),
                })
                tile = ImageOps.contain(original.convert('RGB'), (420, 620))
                sheet.paste(tile, (col * 420, row * 650 + 30))
            draw.text((col * 420 + 5, row * 650 + 6), f'{device} {theme} | {route}', font=font, fill='black')
        for route, pattern in additional_sources.items():
            file = root / pattern.format(device=device, theme=theme)
            with Image.open(file) as original:
                manifest.append({
                    'file': file.name,
                    'route': route,
                    'viewport': {'width': width, 'height': height},
                    'theme': theme,
                    'pngSize': list(original.size),
                    'sha256': hashlib.sha256(file.read_bytes()).hexdigest(),
                })
    sheet.save(root / f'phase7-review-{theme}.png')
(root / 'phase7-review-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
combined = Image.new('RGB', (2100, 3900), '#dddddd')
for row, theme in enumerate(['light', 'dark']):
    with Image.open(root / f'phase7-review-{theme}.png') as panel:
        combined.paste(panel, (0, row * 1950))
combined.save(root / 'phase7-review-combined.png')
print(f'Review sheets: 2; source screenshots: {len(manifest)}; original files unchanged.')
