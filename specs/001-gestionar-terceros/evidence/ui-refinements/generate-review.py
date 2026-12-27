from pathlib import Path
from PIL import Image, ImageDraw

root = Path(__file__).parent
board = Image.new('RGB', (1130, 1890), '#e5e5e5')
draw = ImageDraw.Draw(board)

for name, label, x, y, width in [
    ('desktop-light-directory', 'Directorio / escritorio claro', 0, 0, 720),
    ('desktop-light-categorías', 'Categorias paginadas / escritorio claro', 0, 470, 720),
    ('desktop-light-import', 'Importacion / escritorio claro', 0, 940, 720),
    ('desktop-dark-etiquetas', 'Etiquetas paginadas / escritorio oscuro', 0, 1410, 720),
    ('mobile-light-directory', 'Directorio / movil 390 px', 740, 0, 390),
    ('mobile-dark-filters-modal', 'Modal / movil oscuro 390 px', 740, 940, 390),
]:
    shot = Image.open(root / (name + '.png')).convert('RGB')
    shot = shot.resize((width, round(shot.height * width / shot.width)))
    draw.text((x + 8, y + 7), label, fill='#18181b')
    board.paste(shot, (x, y + 24))

board.save(root / 'review-board.jpg', quality=90)
print('review-board.jpg generado')
