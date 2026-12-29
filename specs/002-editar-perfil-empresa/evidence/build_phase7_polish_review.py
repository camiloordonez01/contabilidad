"""Compare untouched before screenshots with the final rendered evidence."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path(__file__).resolve().parent
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 16)
devices = [('desktop', 1440, 900), ('tablet', 768, 1024), ('mobile', 390, 844)]
sheet = Image.new('RGB', (1840, 3300), '#dddddd')
draw = ImageDraw.Draw(sheet)
for row, (device, _, _) in enumerate(devices):
    for theme_index, theme in enumerate(['light', 'dark']):
        for stage_index, stage in enumerate(['before', 'after']):
            name = f'phase7-before-g-{device}-{theme}.png' if stage == 'before' else f'phase6-g-{device}-{theme}.png'
            with Image.open(root / name) as original:
                panel = original.crop((max(0, original.width - 576), 0, original.width, original.height))
                panel = ImageOps.contain(panel.convert('RGB'), (460, 1065))
            col = theme_index * 2 + stage_index
            draw.text((col * 460 + 5, row * 1100 + 6), f'G {device} {theme} {stage}', font=font, fill='black')
            sheet.paste(panel, (col * 460, row * 1100 + 30))
sheet.save(root / 'phase7-g-polish-comparison.png')

rows = [json.loads(line) for line in (root / 'phase7-avatar-contrast.jsonl').read_text().splitlines()]
sheet = Image.new('RGB', (1920, 660), '#dddddd')
draw = ImageDraw.Draw(sheet)
for row, (device, _, height) in enumerate(devices):
    for consumer_index, consumer in enumerate(['account', 'company', 'third-parties']):
        for theme_index, theme in enumerate(['light', 'dark']):
            record = next(item for item in rows if item['consumer'] == consumer and item['theme'] == theme and item['viewport']['height'] == height)
            col = consumer_index * 2 + theme_index
            draw.text((col * 320 + 4, row * 220 + 4), f'{device} {consumer} {theme}', font=font, fill='black')
            draw.text((col * 320 + 4, row * 220 + 25), f"Contrast {record['previousRatio']:.2f} -> {record['ratio']:.2f}", font=font, fill='black')
            with Image.open(root / record['file']) as original:
                footer = original.crop((0, max(0, height - 170), min(320, original.width), height))
                sheet.paste(footer.convert('RGB'), (col * 320, row * 220 + 48))
sheet.save(root / 'phase7-avatar-polish-comparison.png')
print(f'G before/after: 12 panels; avatar consumers: {len(rows)} rendered cases.')
