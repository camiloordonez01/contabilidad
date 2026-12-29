"""Build review sheets from real captures; never modifies the source PNGs."""
from pathlib import Path
from PIL import Image, ImageDraw

evidence = Path(__file__).resolve().parent
references = evidence.parents[1] / '001-gestionar-terceros/evidence/ui-ux/reference'
cell_width = 430
for theme in ('light', 'dark'):
    rows = []
    for device in ('desktop', 'tablet', 'mobile'):
        sources = [references / f'kivo-{device}-{theme}.png'] + [
            evidence / f'phase4-{flow}-{device}-{theme}.png' for flow in ('c', 'd', 'e')
        ]
        tiles = []
        for index, path in enumerate(sources):
            picture = Image.open(path).convert('RGB')
            width, height = picture.size
            if index == 1:
                picture = picture.crop((max(0, width - 576), 0, width, height))
            elif index == 2 and width > 650:
                left = (width - 650) // 2
                picture = picture.crop((left, 0, left + 650, height))
            elif index == 3 and width > 1024:
                picture = picture.crop((256, 0, width, height))
            picture = picture.resize((cell_width, round(picture.height * cell_width / picture.width)), Image.Resampling.LANCZOS)
            tiles.append(picture)
        row = Image.new('RGB', (4 * cell_width, max(tile.height for tile in tiles) + 30), '#cccccc')
        draw = ImageDraw.Draw(row)
        for index, tile in enumerate(tiles):
            draw.text((index * cell_width + 8, 8), f'{device} {theme} | {("Kivo", "C", "D", "E")[index]}', fill='black')
            row.paste(tile, (index * cell_width, 30))
        rows.append(row)
    sheet = Image.new('RGB', (4 * cell_width, sum(row.height for row in rows)), 'white')
    offset = 0
    for row in rows:
        sheet.paste(row, (0, offset))
        offset += row.height
    sheet.save(evidence / f'phase4-review-{theme}.png')
light = Image.open(evidence / 'phase4-review-light.png')
dark = Image.open(evidence / 'phase4-review-dark.png')
combined = Image.new('RGB', (light.width + dark.width, max(light.height, dark.height)), 'white')
combined.paste(light, (0, 0))
combined.paste(dark, (light.width, 0))
combined.save(evidence / 'phase4-review-final.png')
print('Created three derived review sheets from 18 captures and six Kivo references.')
