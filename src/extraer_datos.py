#!/usr/bin/env python3
"""Extrae productos (nombre, código, sección, imagen) del catálogo original.

Uso: python3 src/extraer_datos.py <catalogo_original.pdf>
Salida: data/productos.json + assets/products/*.jpg + assets/logo/*
"""
import io, json, re, sys
from pathlib import Path
import pypdf
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PDF = sys.argv[1]
r = pypdf.PdfReader(PDF)

def img_from(obj):
    o = obj.get_object()
    from pypdf.filters import _xobj_to_image
    ext, data = _xobj_to_image(o)[:2] if False else (None, None)
    return None

def to_pil(xobj):
    from pypdf.generic import IndirectObject
    from pypdf._xobj_image_helpers import _xobj_to_image  # type: ignore
    res = _xobj_to_image(xobj.get_object())
    return res

productos, orden = [], 0
logo_saved = False
for pno in range(1, len(r.pages)):          # página 1 = portada
    page = r.pages[pno]
    xo = page['/Resources']['/XObject']
    ev = []
    def op_before(op, args, cm, tm):
        if op == b'Do':
            ev.append(('img', str(args[0]), cm[4], cm[5]))
    def txt(text, cm, tm, fd, fs):
        if text.strip():
            ev.append(('txt', text, tm[4], tm[5], round(fs, 1)))
    page.extract_text(visitor_operand_before=op_before, visitor_text=txt)
    imgs = [e for e in ev if e[0] == 'img']
    # 0 = fondo, 1 = logo cabecera, resto = productos
    banner = None
    cards = {}
    for e in ev:
        if e[0] != 'txt': continue
        _, t, x, y, fs = e
        if abs(fs - 8.0) < .05 and 750 < y < 765 and banner is None:
            banner = re.sub(r'\s+', ' ', t).strip()
    prod_imgs = imgs[2:]
    def slot(x, y):
        return (int((y_top - y) // 172), int((x - 27) // 184))
    y_top = 744.89
    for im in prod_imgs:
        cards[slot(im[2], im[3])] = {'img': im[1], 'x': im[2], 'y': im[3], 'name': [], 'code': None}
    for e in ev:
        if e[0] != 'txt': continue
        _, t, x, y, fs = e
        if abs(fs - 8.2) < .05 or abs(fs - 7.1) < .05:
            best = cards.get(slot(x, y))
            if best is None:
                print('sin tarjeta', pno + 1, t, x, y); continue
            if abs(fs - 7.1) < .05:
                best['code'] = re.sub(r'^C[óo]d\.\s*', '', t.strip())
            else:
                best['name'].append((y, t.strip()))
    for k, c in sorted(cards.items(), key=lambda kv: (-kv[1]['y'], kv[1]['x'])):
        name = ' '.join(t for _, t in sorted(c['name'], key=lambda z: -z[0]))
        orden += 1
        fn = f"p{pno+1:02d}_{orden:04d}.jpg"
        pil = None
        try:
            pil = page.images[c['img']].image
        except Exception as ex:
            print('img fail', pno + 1, c['img'], ex)
        if pil is not None:
            pil.convert('RGB').save(ROOT / 'assets/products' / fn, quality=95)
        productos.append({'orden': orden, 'pagina_original': pno + 1, 'seccion_pagina': banner,
                          'codigo': c['code'], 'nombre': name, 'imagen': f'assets/products/{fn}'})
    if not logo_saved:
        page.images[imgs[1][1]].image.save(ROOT / 'assets/logo/logo_original_alta_res.png')
        logo_saved = True

(ROOT / 'data/productos.json').write_text(json.dumps(productos, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(productos), 'productos')
