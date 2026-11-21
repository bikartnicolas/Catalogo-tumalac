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
paginas = [(k, list(g)) for k, g in groupby(datos, key=lambda p: p['pagina_original'])]
TOTAL = paginas[-1][0]

# Fotos cortadas de origen: se reemplazan por un placeholder hasta tener foto completa.
# Grupo A = cortadas a los costados (certeza alta). Grupo B = borde inferior/superior.
# Por defecto solo A; con --incluir-b también B (ver docs/IMAGENES_A_REVISAR.md).
INCLUIR_B = '--incluir-b' in sys.argv

def es_cortada(p):
    b = set(p.get('bordes_cortados', []))
    if b & {'derecha', 'izquierda'}: return True
    return INCLUIR_B and bool(b)

# ── Marco de página ─────────────────────────────────────────────────────
def marco(c):
    ins, grosor = 13, 5
    c.setFillColor(white); c.rect(0, 0, W, H, stroke=0, fill=1)
    # banda verde azulado
    c.setStrokeColor(TEAL); c.setLineWidth(grosor)
    c.roundRect(ins, ins, W - 2 * ins, H - 2 * ins, 9, stroke=1, fill=0)
    # filete interior carbón
    c.setStrokeColor(CARBON); c.setLineWidth(0.9)
    i2 = ins + 6.5
    c.roundRect(i2, i2, W - 2 * i2, H - 2 * i2, 5, stroke=1, fill=0)
    # esquinas carbón sobre la banda (guiño al logo bicolor)
    c.setStrokeColor(CARBON); c.setLineWidth(grosor); c.setLineCap(1)
    L = 34
    for (x, y, dx, dy) in [(ins, ins, 1, 1), (W - ins, ins, -1, 1),
                           (ins, H - ins, 1, -1), (W - ins, H - ins, -1, -1)]:
        p = c.beginPath(); p.moveTo(x + dx * L, y); p.lineTo(x + dx * 9, y)
        p.curveTo(x + dx * 2.5, y, x, y + dy * 2.5, x, y + dy * 9); p.lineTo(x, y + dy * L)
        c.drawPath(p, stroke=1, fill=0)
    c.setLineCap(0)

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

def portada(c):
    marco(c)
    lw = 400; lh = lw * LH / LW
    ly = H - 78 - lh
    c.drawImage(LOGO, (W - lw) / 2, ly, lw, lh, mask='auto')
    # título
    y = ly - 70
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 31)
    c.drawCentredString(W / 2, y, 'CATÁLOGO DE PRODUCTOS')
    c.setFillColor(TEAL_DARK); c.setFont('Inter-SemiBold', 13)
    c.drawCentredString(W / 2, y - 26, 'Todo para tu negocio, en un solo lugar')
    c.setStrokeColor(TEAL); c.setLineWidth(2.4)
    c.line(W / 2 - 60, y - 44, W / 2 + 60, y - 44)
    c.setFillColor(CARBON); c.setFont('Inter-Medium', 10.5)
    c.drawCentredString(W / 2, y - 66, 'Venta mayorista y minorista  ·  Distribución regional')
    c.setFillColor(GREY); c.setFont('Inter-SemiBold', 8)
    c.drawCentredString(W / 2, y - 100, 'NUESTROS RUBROS')
    # rubros en pastillas
    c.setFont('Inter-Medium', 8)
    fila, filas, ancho_max = [], [], W - 2 * 62
    def ancho(t): return pdfmetrics.stringWidth(t, 'Inter-Medium', 8) + 16
    for r in RUBROS:
        if sum(ancho(t) + 6 for t in fila) + ancho(r) > ancho_max:
            filas.append(fila); fila = []
        fila.append(r)
    filas.append(fila)
    ry = y - 128
    for f in filas:
        tot = sum(ancho(t) for t in f) + 6 * (len(f) - 1)
        x = (W - tot) / 2
        for t in f:
            w = ancho(t)
            c.setStrokeColor(black); c.setFillColor(white); c.setLineWidth(0.8)
            c.roundRect(x, ry - 5, w, 18, 9, stroke=1, fill=1)
            c.setFillColor(CARBON); c.drawCentredString(x + w / 2, ry + 1, t)
            x += w + 6
        ry -= 27
    # frase comercial
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 12.5)
    c.drawCentredString(W / 2, 306, 'Comprando por cantidad, hacemos el mejor precio.')
    # bloque de contacto destacado
    bx, bw, bh = 52, W - 104, 206; by = 82
    c.setFillColor(CARBON); c.setStrokeColor(black); c.setLineWidth(1)
    c.roundRect(bx, by, bw, bh, 12, stroke=1, fill=1)
    c.setFillColor(TEAL); c.roundRect(bx, by + bh - 26, bw, 26, 12, stroke=0, fill=1)
    c.rect(bx, by + bh - 26, bw, 12, stroke=0, fill=1)
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 11)
    c.drawCentredString(W / 2, by + bh - 18, 'HACÉ TU PEDIDO')
    LBL = HexColor('#9FD9D2'); SEP = HexColor('#5A5C5F')
    # fila 1: WhatsApp
    icono_whatsapp(c, bx + 40, by + 138, 17)
    c.setFillColor(LBL); c.setFont('Inter-SemiBold', 8)
    c.drawString(bx + 66, by + 154, 'WHATSAPP · PEDIDOS Y CONSULTAS')
    c.setFillColor(white); c.setFont('Inter-Bold', 32)
    c.drawString(bx + 66, by + 124, '2284 716374')
    c.setStrokeColor(SEP); c.setLineWidth(0.6)
    c.line(bx + 24, by + 108, bx + bw - 24, by + 108)
    # fila 2: dirección
    icono_pin(c, bx + 40, by + 78, 17)
    c.setFillColor(LBL); c.setFont('Inter-SemiBold', 8)
    c.drawString(bx + 66, by + 90, 'NUESTRA DIRECCIÓN')
    c.setFillColor(white); c.setFont('Inter-Bold', 14)
    c.drawString(bx + 66, by + 70, 'Av. Pellegrini 4900')
    c.setFont('Inter', 9.5)
    c.drawString(bx + 66 + pdfmetrics.stringWidth('Av. Pellegrini 4900', 'Inter-Bold', 14) + 10, by + 70,
                 'Olavarría, Buenos Aires, Argentina')
    c.setStrokeColor(SEP)
    c.line(bx + 24, by + 54, bx + bw - 24, by + 54)
    # fila 3: Instagram
    icono_instagram(c, bx + 40, by + 28, 17)
    c.setFillColor(LBL); c.setFont('Inter-SemiBold', 8)
    c.drawString(bx + 66, by + 40, 'SEGUINOS EN INSTAGRAM')
    c.setFillColor(white); c.setFont('Inter-Bold', 14)
    c.drawString(bx + 66, by + 20, '@tumalacdistribuidora')
    c.setFillColor(GREY); c.setFont('Inter', 8)
    c.drawCentredString(W / 2, 54, 'Catálogo ilustrado sin precios  ·  Edición Noviembre 2026')
    c.showPage()

# ── Página de productos ─────────────────────────────────────────────────
M = 34                       # margen de contenido (dentro del marco)
GAP = 9
COLS, ROWS = 3, 4
CARD_W = (W - 2 * M - GAP * (COLS - 1)) / COLS
TOP = H - 116                # base de la cabecera
BOT = 62
CARD_H = (TOP - BOT - GAP * (ROWS - 1)) / ROWS

def cabecera(c, seccion):
    lh = 40; lw = lh * LW / LH
    c.drawImage(LOGO, M - 4, H - M - lh - 2, lw, lh, mask='auto')
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 13)
    c.drawRightString(W - M, H - M - 14, 'CATÁLOGO COMERCIAL')
    c.setFillColor(GREY); c.setFont('Inter', 8)
    c.drawRightString(W - M, H - M - 27, 'Productos sin precios')
    # banda de sección: carbón con acento verde azulado (borde negro como las tarjetas)
    by, bh = H - 104, 20
    c.setFillColor(CARBON); c.setStrokeColor(black); c.setLineWidth(0.9)
    c.roundRect(M, by, W - 2 * M, bh, 5, stroke=1, fill=1)
    c.setFillColor(TEAL); c.roundRect(M, by, 7, bh, 3, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('Inter-SemiBold', 8.5)
    c.drawString(M + 15, by + 6.5, seccion.replace(' / ', '   ·   '))

def pie(c, n):
    c.setStrokeColor(TEAL); c.setLineWidth(0.8)
    c.line(M, 46, W - M, 46)
    c.setFillColor(GREY); c.setFont('Inter', 7.5)
    c.drawString(M, 34, 'TUMALAC DISTRIBUIDORA  ·  Consultar disponibilidad  ·  WhatsApp 2284 716374')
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
    pad = 9
    img_h = CARD_H * 0.60
    bx, bw = x + pad, CARD_W - 2 * pad
    by = y + CARD_H - pad - img_h
    if es_cortada(p):
        placeholder(c, bx, by, bw, img_h)
    else:
      iw, ih = p['img_ancho'], p['img_alto']
      esc = min(bw / iw, img_h / ih)
      dw, dh = iw * esc, ih * esc
      c.drawImage(str(ROOT / p['imagen_limpia']), bx + (bw - dw) / 2, by + (img_h - dh) / 2, dw, dh)
    # separador fino
    c.setStrokeColor(HexColor('#D9DCDD')); c.setLineWidth(0.5)
    c.line(x + pad, by - 5, x + CARD_W - pad, by - 5)
    # nombre
    c.setFillColor(CARBON); size = 7.6; lead = 9.2
    lineas = texto_envuelto(c, p['nombre'], 'Inter-SemiBold', size, CARD_W - 2 * pad, 3)
    ty = by - 5 - 12
    c.setFont('Inter-SemiBold', size)
    for i, l in enumerate(lineas):
        c.drawCentredString(x + CARD_W / 2, ty - i * lead, l)
    # código (pastilla con borde verde azulado)
    cod = p['codigo']
    txt = cod if cod.upper().startswith('NUEVO') else f'Cód. {cod}'
    c.setFont('Inter-Medium', 7)
    tw = pdfmetrics.stringWidth(txt, 'Inter-Medium', 7) + 14
    px = x + (CARD_W - tw) / 2; py = y + 8
    c.setStrokeColor(TEAL); c.setFillColor(white); c.setLineWidth(0.9)
    c.roundRect(px, py, tw, 14, 7, stroke=1, fill=1)
    c.setFillColor(TEAL_DARK)
    c.drawCentredString(x + CARD_W / 2, py + 4.4, txt)

def main():
    OUT.parent.mkdir(exist_ok=True)
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle('Catálogo comercial TUMALAC'); c.setAuthor('TUMALAC Distribuidora')
    c.setSubject('Catálogo de productos sin precios · Noviembre 2026')
    portada(c)
    for pno, items in paginas:
        marco(c)
        cabecera(c, items[0]['seccion_pagina'])
        for i, p in enumerate(items):
            r, col = divmod(i, COLS)
            tarjeta(c, M + col * (CARD_W + GAP), TOP - (r + 1) * CARD_H - r * GAP, p)
        pie(c, pno)
        c.showPage()
    c.save()
    print('OK', OUT, len(paginas) + 1, 'páginas')

if __name__ == '__main__':
    main()
