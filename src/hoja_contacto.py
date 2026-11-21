"""Genera hojas de contacto (30 fotos c/u) para revisar a ojo fotos cortadas.
Uso: python3 src/hoja_contacto.py <carpeta_salida>"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parent.parent
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
d = json.load(open(R / 'data/productos.json'))
F = ImageFont.truetype(str(R / "assets/fonts/Inter-Bold.ttf"), 22)
CW, CH, COLS, ROWS = 333, 350, 6, 5
for s in range(0, len(d), COLS * ROWS):
    sh = Image.new('RGB', (CW * COLS, CH * ROWS), 'white'); dr = ImageDraw.Draw(sh)
    for i, p in enumerate(d[s:s + COLS * ROWS]):
        x, y = (i % COLS) * CW, (i // COLS) * CH
        im = Image.open(R / p['imagen_limpia']).convert('RGB')
        im.thumbnail((CW - 30, CH - 50))
        ox, oy = x + (CW - im.width) // 2, y + 8 + (CH - 50 - im.height) // 2
        dr.rectangle([ox - 2, oy - 2, ox + im.width + 1, oy + im.height + 1], fill='#7FB3FF')
        sh.paste(im, (ox, oy))
        dr.text((x + 10, y + CH - 36), p['codigo'], fill='black', font=F)
        dr.rectangle([x, y, x + CW - 1, y + CH - 1], outline='#BBBBBB')
    sh.save(out / f'hoja_{s // (COLS * ROWS) + 1:02d}.jpg', quality=82)
print('hojas:', -(-len(d) // (COLS * ROWS)))
