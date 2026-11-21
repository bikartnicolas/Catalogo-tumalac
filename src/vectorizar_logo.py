"""Vectoriza assets/logo/logo_tumalac.png (2 colores: carbón y verde azulado) -> assets/logo/logo_vector.json.
Cada capa = lista de contornos (curvas Bézier). Se dibuja nítido a cualquier tamaño en el PDF."""
import json, numpy as np, potrace
from PIL import Image
from pathlib import Path
R = Path(__file__).resolve().parent.parent
im = Image.open(R / 'assets/logo/logo_tumalac.png').convert('RGBA')
S = 4
im = im.resize((im.width * S, im.height * S), Image.LANCZOS)
a = np.asarray(im).astype(float)
alpha = a[..., 3] / 255.0
rgb = a[..., :3]
CARBON = np.array([0x31, 0x31, 0x33]); TEAL = np.array([0x52, 0xBA, 0xAF])
dc = np.linalg.norm(rgb - CARBON, axis=2); dt = np.linalg.norm(rgb - TEAL, axis=2)
vis = alpha > 0.5
sat = rgb.max(axis=2) - rgb.min(axis=2)
es_teal = sat > 38
capas = {'carbon': vis & ~es_teal, 'teal': vis & es_teal}
out = {'w': im.width / S, 'h': im.height / S, 'capas': {}}
for nom, m in capas.items():
    bm = potrace.Bitmap(~m)
    pl = bm.trace(turdsize=6, alphamax=1.0, opticurve=True, opttolerance=0.4)
    conts = []
    for c in pl:
        seg = [[c.start_point.x / S, c.start_point.y / S]]
        items = []
        for s in c.segments:
            if s.is_corner:
                items.append(['L', s.c.x / S, s.c.y / S, s.end_point.x / S, s.end_point.y / S])
            else:
                items.append(['C', s.c1.x / S, s.c1.y / S, s.c2.x / S, s.c2.y / S, s.end_point.x / S, s.end_point.y / S])
        conts.append({'start': seg[0], 'segs': items})
    out['capas'][nom] = conts
json.dump(out, open(R / 'assets/logo/logo_vector.json', 'w'))
print({k: len(v) for k, v in out['capas'].items()}, out['w'], out['h'])
