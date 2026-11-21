#!/usr/bin/env python3
"""Limpia las imágenes de producto extraídas del catálogo original.

- Borra la franja basura (líneas finas) que traían arriba.
- Recorta márgenes blancos para poder centrar y ajustar sin deformar.
- Detecta imágenes que ya vienen cortadas de origen (tocan el borde) y las lista.
- Reescala x2 (LANCZOS) para que se vean más suaves.
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets/products_clean'
OUT.mkdir(exist_ok=True)
THR = 238          # por debajo de esto un pixel cuenta como contenido
datos = json.loads((ROOT / 'data/productos.json').read_text(encoding='utf-8'))

def contenido(a):
    return a.min(axis=2) < THR

n_rec = 0
for p in datos:
    im = Image.open(ROOT / p['imagen']).convert('RGB')
    a = np.array(im)
    m = contenido(a)
    # 1) franja basura superior: filas 0..k con contenido, seguidas de filas vacías
    if m[0].any():
        k = 0
        while k < min(14, m.shape[0]) and m[k].sum() > 0:
            k += 1
        # si tras la franja hay hueco blanco (>=1 fila vacía) y la franja es fina (<=11 filas), es basura
        if k <= 11 and k < m.shape[0] and not m[k:k + 1].any():
            a[:k] = 255
            m = contenido(a)
    ys, xs = np.where(m)
    if len(ys) == 0:
        crop = im
        corte = False
    else:
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        # ¿toca el borde derecho/izquierdo/inferior original? => viene cortada de origen
        H, W = m.shape
        def tramo(v):                       # tramo continuo más largo de contenido sobre un borde
            best = cur = 0
            for z in v:
                cur = cur + 1 if z else 0; best = max(best, cur)
            return best
        toca = {
            'derecha': tramo(m[:, W - 1]) >= max(15, 0.12 * H),
            'izquierda': tramo(m[:, 0]) >= max(15, 0.12 * H),
            'abajo': tramo(m[H - 1]) >= max(15, 0.12 * W),
            'arriba': tramo(m[0]) >= max(15, 0.12 * W),
        }
        p['bordes_cortados'] = [k for k, v in toca.items() if v]
        corte = any(toca.values())
        pad = 3
        y0, x0 = max(0, y0 - pad), max(0, x0 - pad)
        y1, x1 = min(H, y1 + pad), min(W, x1 + pad)
        crop = Image.fromarray(a[y0:y1, x0:x1])
    w, h = crop.size
    crop = crop.resize((w * 2, h * 2), Image.LANCZOS)
    fn = Path(p['imagen']).name
    crop.save(OUT / fn, quality=80, optimize=True)
    p['imagen_limpia'] = f'assets/products_clean/{fn}'
    p['img_ancho'], p['img_alto'] = crop.size
    p['posible_recorte'] = bool(corte)
    n_rec += corte

(ROOT / 'data/productos.json').write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(datos), 'imágenes limpiadas;', n_rec, 'con posible recorte de origen')
