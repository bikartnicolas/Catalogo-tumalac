#!/usr/bin/env python3
"""Genera el catálogo TUMALAC (v2) a partir de data/productos.json.

Diseño: fondo blanco · tarjetas con borde negro · marco de página con los
colores del logo (verde azulado #52BAAF + carbón #313133) · tipografía Inter.
Uso: python3 src/build_catalogo.py  ->  output/Catalogo_TUMALAC_v2.pdf
"""
import json, sys
from itertools import groupby
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, black

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'output/Catalogo_TUMALAC_v2.pdf'

# ── Marca ───────────────────────────────────────────────────────────────
TEAL = HexColor('#52BAAF')
TEAL_DARK = HexColor('#2E8F85')      # solo para texto pequeño (más contraste)
CARBON = HexColor('#313133')
GREY = HexColor('#6B6F72')
for n, f in [('Inter', 'Regular'), ('Inter-Medium', 'Medium'),
             ('Inter-SemiBold', 'SemiBold'), ('Inter-Bold', 'Bold')]:
    pdfmetrics.registerFont(TTFont(n, str(ROOT / f'assets/fonts/Inter-{f}.ttf')))

W, H = A4
LOGO = ImageReader(str(ROOT / 'assets/logo/logo_tumalac.png'))
LW, LH = Image.open(ROOT / 'assets/logo/logo_tumalac.png').size

datos = json.loads((ROOT / 'data/productos.json').read_text(encoding='utf-8'))

# Fotos cortadas de origen: se reemplazan por un placeholder hasta tener foto completa.
# Grupo A = cortadas a los costados (certeza alta). Grupo B = borde inferior/superior.
# Por defecto solo A; con --incluir-b también B (ver docs/IMAGENES_A_REVISAR.md).
INCLUIR_B = '--incluir-b' in sys.argv

def es_cortada(p):
    b = set(p.get('bordes_cortados', []))
    if b & {'derecha', 'izquierda'}: return True
    return INCLUIR_B and bool(b)

# ── Marco de página ─────────────────────────────────────────────────────
def _chaflan(x0, y0, x1, y1, k):
    """Vértices de un rectángulo con las 4 esquinas cortadas a 45° (cateto k)."""
    return {'TL': ((x0, y1 - k), (x0 + k, y1)), 'TR': ((x1 - k, y1), (x1, y1 - k)),
            'BR': ((x1, y0 + k), (x1 - k, y0)), 'BL': ((x0 + k, y0), (x0, y0 + k))}

def _marco_bicolor(c, x0, y0, x1, y1, k, col_ai, col_bd, grosor):
    """Marco chaflanado bicolor: lados izquierdo/superior en col_ai, derecho/inferior en col_bd;
    las diagonales TR y BL se parten por la mitad."""
    v = _chaflan(x0, y0, x1, y1, k)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    c.setLineWidth(grosor); c.setLineCap(1)
    seg = [
        (v['BL'][1], v['TL'][0], col_ai),                         # lado izquierdo
        (v['TL'][0], v['TL'][1], col_ai),                         # diagonal sup-izq
        (v['TL'][1], v['TR'][0], col_ai),                         # lado superior
        (v['TR'][0], mid(*v['TR']), col_ai),                      # diagonal sup-der (1.ª mitad)
        (mid(*v['TR']), v['TR'][1], col_bd),                      # diagonal sup-der (2.ª mitad)
        (v['TR'][1], v['BR'][0], col_bd),                         # lado derecho
        (v['BR'][0], v['BR'][1], col_bd),                         # diagonal inf-der
        (v['BR'][1], v['BL'][0], col_bd),                         # lado inferior
        (v['BL'][0], mid(*v['BL']), col_bd),                      # diagonal inf-izq (1.ª mitad)
        (mid(*v['BL']), v['BL'][1], col_ai),                      # diagonal inf-izq (2.ª mitad)
    ]
    for (p, q, col) in seg:
        c.setStrokeColor(col); c.line(p[0], p[1], q[0], q[1])
    c.setLineCap(0)

def marco(c):
    """Marco chaflanado (esquinas cortadas como las facetas del logo) y bicolor:
    exterior verde azulado arriba/izquierda + carbón abajo/derecha; filete interior con los colores invertidos."""
    ins, k, d = 14, 20, 7.5
    c.setFillColor(white); c.rect(0, 0, W, H, stroke=0, fill=1)
    _marco_bicolor(c, ins, ins, W - ins, H - ins, k, TEAL, CARBON, 4)
    _marco_bicolor(c, ins + d, ins + d, W - ins - d, H - ins - d, k - d * (2 - 2 ** 0.5), CARBON, TEAL, 1)

def texto_envuelto(c, txt, font, size, ancho, max_lineas):
    palabras, lineas, cur = txt.split(), [], ''
    for w in palabras:
        t = (cur + ' ' + w).strip()
        if pdfmetrics.stringWidth(t, font, size) <= ancho: cur = t
        else:
            lineas.append(cur); cur = w
    lineas.append(cur)
    if len(lineas) > max_lineas:
        lineas = lineas[:max_lineas]
        while pdfmetrics.stringWidth(lineas[-1] + '…', font, size) > ancho:
            lineas[-1] = lineas[-1][:-1]
        lineas[-1] += '…'
    return lineas

# ── Portada ─────────────────────────────────────────────────────────────
RUBROS = ['Lácteos', 'Fiambres y embutidos', 'Pastas', 'Dulces', 'Frutos secos', 'Aderezos y aceites',
          'Almacén', 'Aceitunas', 'Snacks', 'Café, té y yerba', 'Bebidas', 'Condimentos',
          'Golosinas', 'Mascotas', 'Papel', 'Higiene', 'Limpieza']

def icono_whatsapp(c, cx, cy, r):
    c.setFillColor(TEAL); c.circle(cx, cy, r, stroke=0, fill=1)
    c.setStrokeColor(white); c.setFillColor(white); c.setLineWidth(1.6)
    c.circle(cx, cy + 0.5, r * 0.52, stroke=1, fill=0)
    p = c.beginPath(); p.moveTo(cx - r * 0.5, cy - r * 0.62); p.lineTo(cx - r * 0.38, cy - r * 0.1)
    p.lineTo(cx - r * 0.1, cy - r * 0.42); p.close(); c.drawPath(p, stroke=0, fill=1)

def icono_pin(c, cx, cy, r):
    c.setFillColor(TEAL); c.circle(cx, cy, r, stroke=0, fill=1)
    c.setFillColor(white)
    p = c.beginPath(); p.moveTo(cx, cy - r * 0.62)
    p.curveTo(cx - r * 0.8, cy + r * 0.05, cx - r * 0.55, cy + r * 0.6, cx, cy + r * 0.6)
    p.curveTo(cx + r * 0.55, cy + r * 0.6, cx + r * 0.8, cy + r * 0.05, cx, cy - r * 0.62)
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(TEAL); c.circle(cx, cy + r * 0.1, r * 0.2, stroke=0, fill=1)

def icono_instagram(c, cx, cy, r):
    c.setFillColor(TEAL); c.circle(cx, cy, r, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(1.6)
    c.roundRect(cx - r * 0.5, cy - r * 0.5, r, r, r * 0.28, stroke=1, fill=0)
    c.circle(cx, cy, r * 0.24, stroke=1, fill=0)
    c.setFillColor(white); c.circle(cx + r * 0.3, cy + r * 0.3, r * 0.06, stroke=0, fill=1)

def icono_mail(c, cx, cy, r):
    c.setFillColor(TEAL); c.circle(cx, cy, r, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(1.3)
    w, h = r * 1.1, r * 0.78
    c.roundRect(cx - w / 2, cy - h / 2, w, h, 1.5, stroke=1, fill=0)
    p = c.beginPath(); p.moveTo(cx - w / 2, cy + h / 2); p.lineTo(cx, cy - h * 0.05); p.lineTo(cx + w / 2, cy + h / 2)
    c.drawPath(p, stroke=1, fill=0)

def columna(c, cx, ico, rotulo, lineas, tam=11.5, fuente='Inter-SemiBold'):
    ico(c, cx, 162, 14)
    c.setFillColor(TEAL_DARK); c.setFont('Inter-Bold', 8.5)
    c.drawCentredString(cx, 133, rotulo)
    c.setFillColor(CARBON); c.setFont(fuente, tam)
    for i, t in enumerate(lineas):
        sz = tam
        while pdfmetrics.stringWidth(t, fuente, sz) > 112: sz -= 0.2
        c.setFont(fuente, sz)
        c.drawCentredString(cx, 116 - i * 15, t)

def portada(c):
    marco(c)
    # logo: protagonista
    lw = 470; lh = lw * LH / LW
    ly = H - 215 - lh
    c.drawImage(LOGO, (W - lw) / 2, ly, lw, lh, mask='auto')
    # título
    y = ly - 62
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 28)
    c.drawCentredString(W / 2, y, 'CATÁLOGO DE PRODUCTOS')
    c.setFillColor(TEAL_DARK); c.setFont('Inter-SemiBold', 13)
    c.drawCentredString(W / 2, y - 25, 'Todo para tu negocio, en un solo lugar')
    c.setStrokeColor(TEAL); c.setLineWidth(2.4)
    c.line(W / 2 - 60, y - 42, W / 2 + 60, y - 42)
    c.setFillColor(CARBON); c.setFont('Inter-Medium', 10.5)
    c.drawCentredString(W / 2, y - 63, 'Venta mayorista y minorista')
    # contacto: franja limpia de 4 columnas
    c.setStrokeColor(HexColor('#D9DCDD')); c.setLineWidth(0.7)
    c.line(48, 205, W / 2 - 42, 205); c.line(W / 2 + 42, 205, W - 48, 205)
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 10)
    c.drawCentredString(W / 2, 202, 'CONTACTO')
    ancho = (W - 96) / 4
    xs = [48 + ancho * (i + 0.5) for i in range(4)]
    columna(c, xs[0], icono_whatsapp, 'ADMINISTRACIÓN', ['2284 716374', '2284 740640'], tam=14, fuente='Inter-Bold')
    columna(c, xs[1], icono_mail, 'E-MAIL', ['admtumalac@gmail.com'])
    columna(c, xs[2], icono_instagram, 'INSTAGRAM', ['@tumalacdistribuidora'])
    columna(c, xs[3], icono_pin, 'DIRECCIÓN', ['Av. Pellegrini 4900', 'Olavarría, Bs. As.', 'Argentina'])
    c.setStrokeColor(HexColor('#D9DCDD')); c.setLineWidth(0.5)
    for i in (1, 2, 3):
        c.line(48 + ancho * i, 84, 48 + ancho * i, 182)
    c.showPage()

# ── Página de productos ─────────────────────────────────────────────────
M = 34                       # margen de contenido (dentro del marco)
GAP = 9
COLS, ROWS = 3, 4
CARD_W = (W - 2 * M - GAP * (COLS - 1)) / COLS
TOP = H - 116                # base de la cabecera
BOT = 62
CARD_H = (TOP - BOT - GAP * (ROWS - 1)) / ROWS
BAND_H, TOP_PAG = 20, H - 86          # banda por marca y tope del área de contenido
SIN_MARCA = 'OTROS PRODUCTOS'

def _agrupar():
    grupos, vistos = {}, set()
    for p in datos:
        k = (p['codigo'], p['nombre'])
        if not p['codigo'].upper().startswith('NUEVO'):
            if k in vistos: continue          # repetido en el catálogo original
            vistos.add(k)
        grupos.setdefault((p.get('marca') or '').strip() or SIN_MARCA, []).append(p)
    def clave(p):
        c = p['codigo'].strip()
        return (0, int(c), '') if c.isdigit() else (1, 0, c)   # menor a mayor; 'NUEVO INGRESO' al final
    for m in grupos: grupos[m].sort(key=clave)
    nombres = sorted((m for m in grupos if m != SIN_MARCA), key=lambda m: m.upper())
    if SIN_MARCA in grupos: nombres.append(SIN_MARCA)
    return grupos, nombres

def armar_paginas():
    """Marcas alfabéticas ('Otros productos' al final). Las puntas de marca (1-2 productos) se juntan
    en la misma fila con la marca siguiente. Fila = [(marca, etiqueta_o_None, productos)].
    Devuelve páginas = lista de filas."""
    grupos, nombres = _agrupar()
    filas, abierta, libre = [], [], COLS
    def cerrar():
        nonlocal abierta, libre
        if abierta: filas.append(abierta)
        abierta, libre = [], COLS
    for m in nombres:
        prods = grupos[m]
        chunks = [prods[i:i + COLS] for i in range(0, len(prods), COLS)]
        for i, ch in enumerate(chunks):
            etiqueta = m if i == 0 else None
            if len(ch) == COLS:
                cerrar(); filas.append([(m, etiqueta, ch)])
            else:
                if libre < len(ch): cerrar()
                abierta.append((m, etiqueta, ch)); libre -= len(ch)
                if libre == 0: cerrar()
    cerrar()
    pags, cur, y = [], [], TOP_PAG
    for fila in filas:
        h = CARD_H + (BAND_H + GAP if any(e for _, e, _ in fila) else 0)
        if cur and y - h < BOT - 0.01:
            pags.append(cur); cur, y = [], TOP_PAG
        if not cur and any(e is None for _, e, _ in fila):          # continuación de marca en hoja nueva
            fila = [(m, e or (m + '  ·  continuación'), ch) for m, e, ch in fila if True]
            fila = [(m, e, ch) if i == 0 or e != m + '  ·  continuación' else (m, None, ch) for i, (m, e, ch) in enumerate(fila)]
            h = CARD_H + BAND_H + GAP
        cur.append(fila); y -= h + GAP
    if cur: pags.append(cur)
    return pags

PAGINAS = armar_paginas()
TOTAL = len(PAGINAS) + 1


def cabecera(c, seccion):
    lh = 40; lw = lh * LW / LH
    c.drawImage(LOGO, M - 4, H - M - lh - 2, lw, lh, mask='auto')
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 13)
    c.drawRightString(W - M, H - M - 14, 'CATÁLOGO COMERCIAL')
    c.setFillColor(GREY); c.setFont('Inter', 8)
    c.drawRightString(W - M, H - M - 27, 'Productos sin precios')

def banda(c, y_top, texto, x, ancho):
    bh = 20
    by = y_top - bh
    c.setFillColor(CARBON); c.setStrokeColor(black); c.setLineWidth(0.9)
    c.roundRect(x, by, ancho, bh, 5, stroke=1, fill=1)
    c.setFillColor(TEAL); c.roundRect(x, by, 7, bh, 3, stroke=0, fill=1)
    c.setFillColor(white)
    tam = 9
    while pdfmetrics.stringWidth(texto, 'Inter-SemiBold', tam) > ancho - 22 and tam > 6: tam -= 0.25
    c.setFont('Inter-SemiBold', tam)
    c.drawString(x + 15, by + 6.5, texto)

def pie(c, n):
    c.setStrokeColor(TEAL); c.setLineWidth(0.8)
    c.line(M, 46, W - M, 46)
    c.setFillColor(GREY); c.setFont('Inter', 7.5)
    c.drawString(M, 34, 'TUMALAC DISTRIBUIDORA  ·  Instagram @tumalacdistribuidora')
    c.setFillColor(CARBON); c.setFont('Inter-SemiBold', 8)
    c.drawRightString(W - M, 34, f'{n} / {TOTAL}')

def placeholder(c, x, y, w, h):
    c.setFillColor(HexColor('#F3F5F5')); c.setStrokeColor(HexColor('#D9DCDD')); c.setLineWidth(0.6)
    c.roundRect(x + 6, y + 4, w - 12, h - 8, 5, stroke=1, fill=1)
    cx, cy = x + w / 2, y + h / 2
    c.setFillColor(TEAL); c.roundRect(cx - 14, cy + 4, 28, 3, 1.5, stroke=0, fill=1)
    c.setFillColor(GREY); c.setFont('Inter-SemiBold', 7.5)
    c.drawCentredString(cx, cy - 10, 'IMAGEN')
    c.drawCentredString(cx, cy - 20, 'NO DISPONIBLE')

def tarjeta(c, x, y, p):
    # y = base de la tarjeta
    c.setFillColor(white); c.setStrokeColor(black); c.setLineWidth(0.9)
    c.roundRect(x, y, CARD_W, CARD_H, 6, stroke=1, fill=1)
    # zona de imagen (se ajusta sin deformar: "contain")
    pad = 8
    img_h = CARD_H * 0.67
    bx, bw = x + pad, CARD_W - 2 * pad
    by = y + CARD_H - pad - img_h
    if es_cortada(p):
        placeholder(c, bx, by, bw, img_h)
    else:
      iw, ih = p['img_ancho'], p['img_alto']
      esc = min(bw / iw, img_h / ih)
      dw, dh = iw * esc, ih * esc
      c.drawImage(str(ROOT / p['imagen_limpia']), bx + (bw - dw) / 2, by + (img_h - dh) / 2, dw, dh)
    # nombre (principal) + presentación (gris, línea aparte)
    import re as _re
    toks = p['nombre'].split()
    k = next((i for i, t in enumerate(toks) if i > 0 and (t.upper() == 'X' or _re.search(r'\d', t))), len(toks))
    princ, pres = ' '.join(toks[:k]), ' '.join(toks[k:])
    marca = (p.get('marca') or '').strip()
    # quitar la cantidad por bulto: "(24U X 180GR)" -> "180GR"
    pres = _re.sub(r'\(\s*\d+\s*(?:U|UN|UNID)?\.?\s*X\s*([^)]+?)\s*\)', r'\1', pres, flags=_re.I)
    if marca:
        for campo in ('pres', 'princ'):
            v = pres if campo == 'pres' else princ
            if v.upper().endswith(marca.upper()):
                v = v[:len(v) - len(marca)].rstrip()
                if campo == 'pres': pres = v
                else: princ = v
                break
    size, lead = 8.6, 10
    lineas = texto_envuelto(c, princ, 'Inter-Bold', size, CARD_W - 2 * pad, 2)
    ty = by - 12
    c.setFillColor(CARBON); c.setFont('Inter-Bold', size)
    for i, l in enumerate(lineas):
        c.drawCentredString(x + CARD_W / 2, ty - i * lead, l)
    if pres:
        pl = texto_envuelto(c, pres, 'Inter', 7.8, CARD_W - 2 * pad, 1)[0]
        c.setFillColor(GREY); c.setFont('Inter', 7.8)
        c.drawCentredString(x + CARD_W / 2, ty - len(lineas) * lead + 0.5, pl)
    # código discreto en la esquina inferior derecha
    cod = p['codigo']
    txt = cod if cod.upper().startswith('NUEVO') else f'Cód. {cod}'
    c.setFillColor(GREY); c.setFont('Inter-Medium', 6.8)
    c.drawRightString(x + CARD_W - pad, y + 6, txt)

def main():
    OUT.parent.mkdir(exist_ok=True)
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle('Catálogo comercial TUMALAC'); c.setAuthor('TUMALAC Distribuidora')
    c.setSubject('Catálogo de productos sin precios · Noviembre 2026')
    portada(c)
    for n, filas in enumerate(PAGINAS, start=2):
        marco(c)
        cabecera(c, '')
        y = TOP_PAG
        for fila in filas:
            if any(e for _, e, _ in fila):
                col = 0
                for _, e, ch in fila:
                    if e:
                        banda(c, y, e, M + col * (CARD_W + GAP), len(ch) * CARD_W + (len(ch) - 1) * GAP)
                    col += len(ch)
                y -= BAND_H + GAP
            col = 0
            for _, _, ch in fila:
                for p in ch:
                    tarjeta(c, M + col * (CARD_W + GAP), y - CARD_H, p); col += 1
            y -= CARD_H + GAP
        pie(c, n)
        c.showPage()
    c.save()
    print('OK', OUT, TOTAL, 'páginas')

if __name__ == '__main__':
    main()
