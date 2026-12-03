#!/usr/bin/env python3
"""Genera el catálogo TUMALAC (v2) a partir de data/productos.json.

Diseño: fondo blanco · tarjetas con borde negro · marco de página con los
colores del logo (verde azulado #52BAAF + carbón #313133) · tipografía Inter.
Uso: python3 src/build_catalogo.py  ->  output/Catalogo_TUMALAC_DD-MM-AA.pdf  (fecha de generación)
"""
import json, sys
from itertools import groupby
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import descripcion
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, black
from reportlab import rl_config
rl_config.useA85 = 0      # imágenes en binario (sin ASCII85): el PDF pesa ~25 % menos

ROOT = Path(__file__).resolve().parent.parent
import os
from datetime import datetime
from zoneinfo import ZoneInfo
FECHA = datetime.now(ZoneInfo('America/Argentina/Buenos_Aires')).strftime('%d-%m-%y')
CON_PRECIOS = '--con-precios' in sys.argv     # versión con precios (data/precios.csv); sin el flag sale el catálogo sin precios
_pref = 'Catalogo_TUMALAC_CON_PRECIOS' if CON_PRECIOS else 'Catalogo_TUMALAC'
OUT = ROOT / os.environ.get('CATALOGO_OUT', f'output/{_pref}_{FECHA}.pdf')
# se borran versiones anteriores del mismo tipo para que quede un solo PDF de cada uno en output/
for _v in OUT.parent.glob(f'{_pref}_[0-9]*.pdf'):
    if 'CATALOGO_OUT' not in os.environ and _v != OUT: _v.unlink()
DISENO_V2 = os.environ.get('DISENO_V2', '1') == '1'   # tipografía y líneas afinadas (propuesta a validar con Nico)

# ── Marca ───────────────────────────────────────────────────────────────
TEAL = HexColor('#52BAAF')
TEAL_DARK = HexColor('#2E8F85')      # solo para texto pequeño (más contraste)
CARBON = HexColor('#313133')
GREY = HexColor('#6B6F72')
for n, f in [('Inter', 'Regular'), ('Inter-Medium', 'Medium'),
             ('Inter-SemiBold', 'SemiBold'), ('Inter-Bold', 'Bold')]:
    pdfmetrics.registerFont(TTFont(n, str(ROOT / f'assets/fonts/Inter-{f}.ttf')))

W, H = A4
LOGO_VEC = json.loads((ROOT / 'assets/logo/logo_vector.json').read_text())

def dibujar_logo(c, x, y, w, h, alpha=1.0):
    """Logo vectorizado (nítido a cualquier tamaño). (x, y) = esquina inferior izquierda."""
    sx, sy = w / LOGO_VEC['w'], h / LOGO_VEC['h']
    P = lambda px, py: (x + px * sx, y + h - py * sy)
    for nom, col in (('carbon', CARBON), ('teal', TEAL)):
        path = c.beginPath()
        for ct in LOGO_VEC['capas'][nom]:
            path.moveTo(*P(*ct['start']))
            for sg in ct['segs']:
                if sg[0] == 'L': path.lineTo(*P(sg[1], sg[2])); path.lineTo(*P(sg[3], sg[4]))
                else: path.curveTo(*P(sg[1], sg[2]), *P(sg[3], sg[4]), *P(sg[5], sg[6]))
            path.close()
        c.saveState(); c.setFillAlpha(alpha)
        c.setFillColor(col); c.drawPath(path, stroke=0, fill=1, fillMode=0); c.restoreState()
LW, LH = Image.open(ROOT / 'assets/logo/logo_tumalac.png').size

datos = json.loads((ROOT / 'data/productos.json').read_text(encoding='utf-8'))
# Productos quitados del catálogo a pedido (data/productos_excluidos.json: lista de códigos)
_px = ROOT / 'data/productos_excluidos.json'
if _px.exists():
    _exc = {str(c).strip() for c in json.loads(_px.read_text(encoding='utf-8'))}
    datos = [p for p in datos if p['codigo'].strip() not in _exc]
# El catálogo automático recibe sus precios y ajustes como una sola instantánea.
_sync = os.environ.get('CATALOGO_CHESS_JSON') if CON_PRECIOS else None
CHESS = json.loads(Path(_sync).read_text(encoding='utf-8')) if _sync else None
if CHESS:
    actualizados = []
    for p in datos:
        cambio = CHESS['ajustes'].get(str(p['orden']))
        if cambio is None:
            actualizados.append(p)
            continue
        for variante in cambio:
            actualizados.append({**p, **variante, '_producto_original': p})
    datos = actualizados
descripcion.MARCAS = {(p.get('marca') or '').strip().upper() for p in datos if p.get('marca')}
# Marcas unificadas en una misma hoja (data/marcas_unificadas.json: marca -> nombre de la hoja)
_mu = ROOT / 'data/marcas_unificadas.json'
if _mu.exists():
    _map = {k.upper(): v for k, v in json.loads(_mu.read_text(encoding='utf-8')).items()}
    for p in datos:
        m_ = (p.get('marca') or '').strip().upper()
        p['_marca_orig'] = m_
        if m_ in _map: p['marca'] = _map[m_]

# Fotos cortadas de origen: se reemplazan por un placeholder hasta tener foto completa.
# Grupo A = cortadas a los costados (certeza alta). Grupo B = borde inferior/superior.
# Regla de oro (Nico): ninguna imagen cortada. Por defecto A y B; con --solo-a se vuelve a mostrar B.
INCLUIR_B = '--solo-a' not in sys.argv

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
    ins, k, d = 22, 20, 7.5      # 22 pt = 7,8 mm de margen de seguridad (impresión)
    c.setFillColor(white); c.rect(0, 0, W, H, stroke=0, fill=1)
    _marco_bicolor(c, ins, ins, W - ins, H - ins, k, TEAL, CARBON, 4)
    if not DISENO_V2: _marco_bicolor(c, ins + d, ins + d, W - ins - d, H - ins - d, k - d * (2 - 2 ** 0.5), CARBON, TEAL, 1)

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
    dibujar_logo(c, (W - lw) / 2, ly, lw, lh)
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
    franja_contacto(c)
    c.setStrokeColor(HexColor('#D9DCDD')); c.setLineWidth(0.5); c.line(48, 70, W - 48, 70)
    c.setFillColor(TEAL_DARK); c.setFont('Inter-Bold', 8.5)
    c.drawCentredString(W / 2, 54, 'HORARIO DE ATENCIÓN')
    c.setFillColor(CARBON); c.setFont('Inter-SemiBold', 10.5)
    c.drawCentredString(W / 2, 39, 'Lunes a viernes de 7 a 19 hs  ·  Sábados de 7 a 12.30 hs')
    c.showPage()

def franja_contacto(c):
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

CONTRAPORTADA = False      # hoja final de contacto (quitada a pedido de Nico)

def contraportada(c):
    marco(c)
    lw = 330; lh = lw * LH / LW
    ly = H - 250 - lh
    dibujar_logo(c, (W - lw) / 2, ly, lw, lh)
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 24)
    c.drawCentredString(W / 2, ly - 50, 'GRACIAS POR ELEGIRNOS')
    c.setFillColor(TEAL_DARK); c.setFont('Inter-SemiBold', 13)
    c.drawCentredString(W / 2, ly - 75, 'Consultá por disponibilidad y condiciones de compra')
    c.setStrokeColor(TEAL); c.setLineWidth(2.4)
    c.line(W / 2 - 60, ly - 92, W / 2 + 60, ly - 92)
    franja_contacto(c)
    c.showPage()

# ── Página de productos ─────────────────────────────────────────────────
M = 42                       # margen de contenido (dentro del marco)
GAP = 8
COLS, ROWS = 3, 4
CARD_W = (W - 2 * M - GAP * (COLS - 1)) / COLS
BOT = 84
BAND_H, TOP_PAG = 24, H - 84
BOT_ALTO = TOP_PAG - BOT
CARD_H = (BOT_ALTO - BAND_H - GAP * (ROWS - 1)) / ROWS      # 4 filas + encabezado de marca por hoja          # banda por marca y tope del área de contenido
SIN_MARCA = 'OTROS PRODUCTOS'

def _agrupar():
    grupos, vistos = {}, set()
    excl = {m.upper() for m in json.loads((ROOT / 'data/marcas_excluidas.json').read_text(encoding='utf-8'))}
    for p in datos:
        if (p.get('marca') or '').strip().upper() in excl: continue   # marca discontinuada
        k = (p['codigo'], p['nombre'])
        if not p['codigo'].upper().startswith('NUEVO'):
            if k in vistos: continue          # repetido en el catálogo original
            vistos.add(k)
        grupos.setdefault((p.get('marca') or '').strip() or SIN_MARCA, []).append(p)
    _om = ROOT / 'data/orden_despues_de.json'          # {"código": "código ancla"}: ubica un producto justo después de otro
    despues = json.loads(_om.read_text(encoding='utf-8')) if _om.exists() else {}
    def clave(p):
        c = p['codigo'].strip()
        if c in despues and despues[c].isdigit(): return (0, int(despues[c]), '~')
        return (0, int(c), '') if c.isdigit() else (1, 0, c)   # menor a mayor; 'NUEVO INGRESO' al final
    _po = ROOT / 'data/hojas_orden_por_marca.json'      # hojas unificadas ordenadas por marca (y luego por código)
    por_marca = {h.upper() for h in json.loads(_po.read_text(encoding='utf-8'))} if _po.exists() else set()
    _dv = ROOT / 'data/hojas_con_divisoria.json'      # {"hoja": [marcas en orden]}: la hoja lleva una divisoria entre marcas
    global DIVISORIA
    _dj = json.loads(_dv.read_text(encoding='utf-8')) if _dv.exists() else {}
    DIVISORIA = {h.upper(): [x.upper() for x in v['orden']] for h, v in _dj.items()}
    ESC_MARCA.update({h.upper(): {k.upper(): e for k, e in v.get('escala', {}).items()} for h, v in _dj.items()})
    for m in grupos:
        if m.upper() in DIVISORIA:
            orden_m = DIVISORIA[m.upper()]
            grupos[m].sort(key=lambda p: (orden_m.index(p.get('_marca_orig', '').upper()) if p.get('_marca_orig', '').upper() in orden_m else 99,) + clave(p))
        elif m.upper() in por_marca: grupos[m].sort(key=lambda p: (p.get('_marca_orig', ''),) + clave(p))
        else: grupos[m].sort(key=clave)
    nombres = sorted((m for m in grupos if m != SIN_MARCA), key=lambda m: m.upper())
    _hd = ROOT / 'data/hojas_despues_de.json'          # {"hoja": "hoja ancla"}: ubica una hoja justo después de otra
    if _hd.exists():
        for h, anc in json.loads(_hd.read_text(encoding='utf-8')).items():
            if h in nombres and anc in nombres:
                nombres.remove(h); nombres.insert(nombres.index(anc) + 1, h)
    global CATEGORIAS
    _cf = ROOT / 'data/categorias.json'                # {"CATEGORÍA": [hojas]}: agrupa las hojas por categoría (en ese orden)
    CATEGORIAS = json.loads(_cf.read_text(encoding='utf-8')) if _cf.exists() else {}
    if CATEGORIAS:
        ordenadas = []
        for cat, hojas in CATEGORIAS.items():
            ordenadas += [h for h in hojas if h in nombres]
        sueltas = [h for h in nombres if h not in ordenadas]
        if sueltas: print('AVISO: hojas sin categoría:', sueltas)
        nombres = ordenadas + sueltas
    if SIN_MARCA in grupos: nombres.append(SIN_MARCA)
    return grupos, nombres

ESC_FILA = {}       # {id(fila): factor de reducción} en hojas con divisorias que no entran a tamaño completo
ESC_MARCA = {}      # {hoja: {marca original: factor}} para destacar una marca dentro de una hoja compartida
DIVISORIA = {}
CATEGORIAS = {}
SEPARADORES = False      # hoja separadora por categoría (quitada a pedido de Nico; el orden por categoría se mantiene)

_h2 = ROOT / 'data/hojas_2_columnas.json'            # hojas con productos más grandes, 2 por fila (marcas principales)
HOJAS_2COL = set(json.loads(_h2.read_text(encoding='utf-8'))) if _h2.exists() else set()
K2 = min(((W - 2 * M - GAP) / 2) / CARD_W, (BOT_ALTO - BAND_H - 2 * GAP) / 3 / CARD_H)   # agrandado de las tarjetas de 2 columnas: entran 3 filas (6 productos) por hoja

def armar_paginas():
    """UNA MARCA POR HOJA (para poder quitar una marca borrando sus hojas).
    Marcas alfabéticas ('Otros productos' al final). Cada hoja: banda + hasta 4 filas de 3.
    Si una marca no entra en una hoja, sigue en la siguiente con '· continuación'.
    Devuelve páginas = lista de (marca, filas); fila = [(marca, etiqueta, productos)]."""
    grupos, nombres = _agrupar()
    por_hoja = ROWS
    global CUENTA
    CUENTA = {m: len(v) for m, v in grupos.items()}
    pags = []
    cat_de = {h: cat for cat, hojas in CATEGORIAS.items() for h in hojas}
    cat_actual = None
    for m in nombres:
        if SEPARADORES and CATEGORIAS and cat_de.get(m) != cat_actual and m in cat_de:
            cat_actual = cat_de[m]
            pags.append(('__CAT__', (cat_actual, [h for h in CATEGORIAS[cat_actual] if h in grupos])))
        prods = grupos[m]
        cols_m, por_hoja_m = (2, max(1, int((BOT_ALTO - BAND_H + GAP) / (CARD_H * K2 + GAP)))) if m in HOJAS_2COL else (COLS, por_hoja)
        filas = [prods[i:i + cols_m] for i in range(0, len(prods), cols_m)]
        sub_de_fila = {}
        if m.upper() in DIVISORIA:      # filas por marca original; la primera fila de cada marca (salvo la primera) lleva divisoria
            filas, sub_de_fila, prev = [], {}, None
            for mo, grp in groupby(prods, key=lambda p: p.get('_marca_orig', '')):
                grp = list(grp)
                for i in range(0, len(grp), cols_m):
                    if i == 0 and prev is not None: sub_de_fila[len(filas)] = mo
                    filas.append(grp[i:i + cols_m])
                prev = mo
        if m.upper() in DIVISORIA:      # paginado por altura: las divisorias ocupan lugar
            def _esc(fila):
                em = ESC_MARCA.get(m.upper(), {}).get(fila[0].get('_marca_orig', '').upper())
                return em or (K2 if m in HOJAS_2COL else (1.4 if CUENTA.get(m, 99) <= 2 else 1.0))
            lim = BOT_ALTO - BAND_H + GAP
            def _ajuste(idxs):      # factor de reducción (<=1) para que las filas + divisorias entren en la hoja
                hs = sum(CARD_H * _esc(filas[i]) for i in idxs)
                fijo = len(idxs) * GAP + sum(BAND_H + GAP for i in idxs if i in sub_de_fila)
                return min(1.0, (lim - fijo) / hs)
            bloques, act = [], []
            for i in range(len(filas)):
                if act and _ajuste(act + [i]) < 0.88: bloques.append(act); act = []
                act.append(i)
            if act: bloques.append(act)
            for n, idxs in enumerate(bloques):
                fs = []
                for j, i in enumerate(idxs):
                    if j == 0: lab = m if n == 0 else m + '  ·  continuación'; lab = lab + ('\x00SUB:' + filas[i][0].get('_marca_orig', '') if (n > 0 and filas[i][0].get('_marca_orig', '') != filas[0][0].get('_marca_orig', '')) else '')
                    else: lab = ('\x00SUB:' + sub_de_fila[i]) if i in sub_de_fila else None
                    ESC_FILA[id(filas[i])] = _ajuste(idxs); fs.append([(m, lab, filas[i])])
                pags.append((m, fs))
            continue
        for k in range(0, len(filas), por_hoja_m):
            bloque = filas[k:k + por_hoja_m]
            etiqueta = m if k == 0 else m + '  ·  continuación'
            pags.append((m, [[(m, etiqueta if i == 0 else ('\x00SUB:' + sub_de_fila[k + i] if (k + i) in sub_de_fila else None), ch)] for i, ch in enumerate(bloque)]))
    return pags

CUENTA = {}
PAGINAS = armar_paginas()
TOTAL = len(PAGINAS) + 1   # incluye portada


def cabecera(c, seccion):
    lh = 36; lw = lh * LW / LH
    dibujar_logo(c, M - 4, H - 44 - lh, lw, lh)
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 13)
    c.drawRightString(W - M, H - 58, 'CATÁLOGO COMERCIAL')

def banda_sub(c, y_top, nombre, hoja=''):
    """Divisoria de marca dentro de una hoja compartida: nombre de la marca con acento y línea fina."""
    x0, x1 = M, W - M
    by = y_top - BAND_H
    c.setFillColor(TEAL); c.roundRect(x0, by + 5, 3.5, BAND_H - 10, 1.5, stroke=0, fill=1)
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 12)
    c.drawString(x0 + 10, by + 7, nombre.upper())
    if hoja.upper() in SUBTITULO:
        c.setFillColor(TEAL_DARK); c.setFont('Inter-SemiBold', 8)
        c.drawString(x0 + 10 + pdfmetrics.stringWidth(nombre.upper(), 'Inter-Bold', 12) + 8, by + 7.5, SUBTITULO[hoja.upper()])
    c.setStrokeColor(HexColor('#B9BEC1')); c.setLineWidth(0.6); c.line(x0, by, x1, by)

_hs = ROOT / 'data/hojas_subtitulo.json'          # {"hoja": "texto"}: rótulo chico junto al título de la hoja (y de sus divisorias)
SUBTITULO = {h.upper(): t for h, t in json.loads(_hs.read_text(encoding='utf-8')).items()} if _hs.exists() else {}

_ht = ROOT / 'data/hojas_titulo.json'          # {"hoja": "título"}: título mostrado (las demás marcas van en las divisorias)
TITULO = {h.upper(): t for h, t in json.loads(_ht.read_text(encoding='utf-8')).items()} if _ht.exists() else {}

MOSTRAR_CONTINUACION = False   # rótulo 'CONTINUACIÓN' en hojas siguientes (quitado a pedido de Nico)

def banda(c, y_top, marca, cont=False):
    """Encabezado de marca: acento vertical verde azulado, nombre grande en carbón,
    cantidad de productos a la derecha y línea fina inferior."""
    x0, x1 = M, W - M
    by = y_top - BAND_H
    c.setFillColor(TEAL); c.roundRect(x0, by + 5, 4.5, BAND_H - 8, 2, stroke=0, fill=1)
    tam = 16
    nombre = TITULO.get(marca.upper(), marca).upper()
    while pdfmetrics.stringWidth(nombre, 'Inter-Bold', tam) > (x1 - x0) * 0.62 and tam > 9: tam -= 0.5
    c.setFillColor(CARBON); c.setFont('Inter-Bold', tam)
    c.drawString(x0 + 12, by + 7, nombre)
    xw = x0 + 12 + pdfmetrics.stringWidth(nombre, 'Inter-Bold', tam)
    if marca.upper() in SUBTITULO:
        c.setFillColor(TEAL_DARK); c.setFont('Inter-SemiBold', 8)
        c.drawString(xw + 8, by + 7.5, SUBTITULO[marca.upper()])
    if cont and MOSTRAR_CONTINUACION:
        c.setFillColor(TEAL_DARK); c.setFont('Inter-SemiBold', 8)
        c.drawString(xw + 8, by + 7.5, 'CONTINUACIÓN')
    n = CUENTA.get(marca, 0)
    if n and marca != SIN_MARCA:
        c.setFillColor(HexColor('#4A4E51') if DISENO_V2 else GREY); c.setFont('Inter-Medium', 9 if DISENO_V2 else 8)
        c.drawRightString(x1, by + 7.5, f'{n} producto' + ('' if n == 1 else 's'))
    c.setStrokeColor(HexColor('#8A8F92') if DISENO_V2 else CARBON); c.setLineWidth(0.8 if DISENO_V2 else 1.1); c.line(x0, by, x1, by)

PESTANIAS = False       # pestaña con la letra en el borde (quitada a pedido de Nico)

def pestania(c, marca):
    """Pestaña con la inicial de la marca sobre el borde derecho; su altura varía con la letra,
    así las pestañas quedan escalonadas al hojear."""
    ini = (marca.strip()[:1].upper() if marca != SIN_MARCA else '#')
    letras = sorted({(m.strip()[:1].upper() if m != SIN_MARCA else '#') for m, _ in PAGINAS}, key=lambda z: (z == '#', z))
    n = len(letras); i = letras.index(ini)
    th, y_ini, y_fin = 26, H - 120, 120
    paso = min(34, (y_ini - y_fin) / max(n - 1, 1))
    ty_ = y_ini - i * paso
    tw_ = 34
    c.setFillColor(TEAL); c.roundRect(W - tw_, ty_ - th, tw_ + 8, th, 6, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('Inter-Bold', 13)
    c.drawCentredString(W - 17, ty_ - th / 2 - 4.6, ini)

def pie(c, n):
    """Pie con contacto: WhatsApp de administración, mail e Instagram a la izquierda; dirección a la derecha."""
    c.setStrokeColor(HexColor('#8A8F92') if DISENO_V2 else TEAL); c.setLineWidth(0.8)
    c.line(M, 64, W - M, 64)
    base, r = 45.5, 5.6
    x = M
    c.setFont('Inter-Medium', 8)
    for ico, txt in ((icono_whatsapp, '2284 716374'), (icono_mail, 'admtumalac@gmail.com'), (icono_instagram, '@tumalacdistribuidora')):
        ico(c, x + r, base + 2.9, r)
        c.setFillColor(CARBON); c.drawString(x + 2 * r + 4, base, txt)
        x += 2 * r + 4 + pdfmetrics.stringWidth(txt, 'Inter-Medium', 8) + 15
    txt = 'Av. Pellegrini 4900 · Olavarría'
    tw = pdfmetrics.stringWidth(txt, 'Inter-Medium', 8)
    icono_pin(c, W - M - tw - 4 - r, base + 2.9, r)
    c.setFillColor(CARBON); c.drawRightString(W - M, base, txt)

RECUADRO = False        # True = tarjeta con borde negro (versión anterior)
PANEL = white
LINEA = HexColor('#E2E5E5')

def placeholder(c, x, y, w, h, marca='', k=1.0):
    """Sin foto: monograma de la marca (inicial en círculo verde azulado suave) + nombre de la marca
    y logo Tumalac tenue abajo."""
    cx, cy = x + w / 2, y + h / 2 + 8 * k
    r = min(w, h) * 0.22
    inicial = (marca.strip()[:1] or 'T').upper()
    c.setFillColor(HexColor('#E6F4F2')); c.circle(cx, cy, r, stroke=0, fill=1)
    c.setStrokeColor(TEAL); c.setLineWidth(1.2); c.circle(cx, cy, r, stroke=1, fill=0)
    c.setFillColor(TEAL_DARK); c.setFont('Inter-Bold', r * 1.15)
    c.drawCentredString(cx, cy - r * 0.40, inicial)
    if marca and marca != SIN_MARCA:
        nm = marca.upper(); tam = 7.4 * k
        while pdfmetrics.stringWidth(nm, 'Inter-SemiBold', tam) > w - 16 and tam > 5: tam -= 0.3
        c.setFillColor(GREY); c.setFont('Inter-SemiBold', tam)
        c.drawCentredString(cx, cy - r - 11 * k, nm)
    lw_ = 46 * k; lh_ = lw_ * LH / LW
    dibujar_logo(c, cx - lw_ / 2, y + 6 * k, lw_, lh_, alpha=0.3)

PRINT_DIR = ROOT / 'assets/products_print'
PPI_META = {}          # código -> (ppi nativo en la hoja, marca) para el informe de calidad

FOTOS_DIR = ROOT / 'assets/fotos_nuevas'      # fotos completas: CODIGO.jpg / .jpeg / .png
_sf = ROOT / 'data/sin_foto.json'
SIN_FOTO = set(json.loads(_sf.read_text(encoding='utf-8'))) if _sf.exists() else set()   # códigos que deben mostrarse sin foto (aunque exista la del catálogo original)
FOTOS_ORIGINALES = True                       # True: se usan las fotos del catálogo original que no estén cortadas, mientras no haya foto nueva
_cache_fotos = {}

def imagen_impresion(p, dw, dh):
    """Foto original remuestreada a 300 ppp (LANCZOS + enfoque suave) para el tamaño en que se imprime.
    No agrega detalle: solo evita el pixelado. El ppi nativo real se informa en docs/CALIDAD_FOTOS.md."""
    PRINT_DIR.mkdir(exist_ok=True)
    out = PRINT_DIR / (Path(p['imagen_limpia']).stem + '.jpg')
    nat = Image.open(ROOT / p['imagen']).size[0]
    PPI_META[p['codigo']] = (nat / (dw / 72), (p.get('marca') or '').strip() or SIN_MARCA, p['nombre'])
    if not out.exists():
        from PIL import ImageFilter
        im = Image.open(ROOT / p['imagen_limpia']).convert('RGB')
        tw = max(int(dw / 72 * 300), im.width)
        th = int(tw * im.height / im.width)
        im = im.resize((tw, th), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
        im.save(out, quality=90)
    return str(out)

# Escala por producto (data/escala_fotos.json): achica la foto para respetar tamaños relativos (ej. 500 ml vs 1 L).
_ef = ROOT / 'data/escala_fotos.json'
ESCALA_FOTOS = {k: v for k, v in json.loads(_ef.read_text(encoding='utf-8')).items() if not k.startswith('_')} if _ef.exists() else {}

def foto_nueva(p):
    """Devuelve (ruta, ancho_px, alto_px) de la foto nueva del producto (recortada y lista), o None."""
    cod = p['codigo'].strip()
    if cod.upper().startswith('NUEVO'): cod = f"NUEVO_{p['orden']}"   # sin código: la foto se llama NUEVO_<orden>.jpg
    if cod in _cache_fotos: return _cache_fotos[cod]
    res = None
    for ext in ('jpg', 'jpeg', 'png', 'JPG', 'JPEG', 'PNG'):
        f = FOTOS_DIR / f'{cod}.{ext}'
        if f.exists():
            from PIL import ImageChops
            PRINT_DIR.mkdir(exist_ok=True)
            out = PRINT_DIR / f'nueva_{cod}.jpg'
            im = Image.open(f).convert('RGB')
            nat = im.width
            bbox = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).point(lambda v: 255 if v > 14 else 0).getbbox()
            if bbox: im = im.crop(bbox)
            # Tope de 1000 px en el lado largo: alcanza para 300 ppp en la tarjeta más grande y evita que el PDF supere los 100 MB.
            im.thumbnail((1000, 1000), Image.LANCZOS)
            im.save(out, quality=85)
            res = (str(out), im.width, im.height, nat)
            break
    _cache_fotos[cod] = res
    return res

def _cargar_precios():
    """data/precios.csv (código;precio, con coma o punto decimal) -> {código: float}"""
    f = ROOT / 'data/precios.csv'
    out = {}
    if not f.exists(): return out
    for ln in f.read_text(encoding='utf-8-sig').splitlines()[1:]:
        cod, _, pr = ln.partition(';')
        pr = pr.split(';')[0].strip().replace('$', '').replace(' ', '')
        if not pr: continue
        if ',' in pr: pr = pr.replace('.', '').replace(',', '.')
        try: out[cod.strip()] = float(pr)
        except ValueError: print('Precio inválido, se ignora:', ln)
    return out
PRECIOS = ({c: float(v['importe']) for c, v in CHESS['precios'].items()}
           if CHESS else _cargar_precios() if CON_PRECIOS else {})

def _fmt_precio(v):
    return '$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

def tarjeta(c, x, y, p, CARD_W=CARD_W, CARD_H=CARD_H):
    k = CARD_W / globals()['CARD_W']   # 1 = tarjeta estándar; >1 = tarjeta grande (marcas con 1–2 productos)
    # y = base de la tarjeta. Diseño: panel de imagen gris muy claro arriba, texto alineado a la izquierda,
    # pie con código. Borde negro fino.
    R, pad = 5, 9 * k
    c.setFillColor(white); c.setStrokeColor(black); c.setLineWidth(0.8)
    c.roundRect(x, y, CARD_W, CARD_H, R, stroke=0, fill=1)
    ph = CARD_H * ((0.81 if k == 1 else 0.80) - (0.12 if CON_PRECIOS else 0))                                  # alto del panel de imagen
    py_ = y + CARD_H - ph
    c.saveState()
    pth = c.beginPath(); pth.roundRect(x, y, CARD_W, CARD_H, R); c.clipPath(pth, stroke=0, fill=0)
    c.setFillColor(PANEL); c.rect(x, py_, CARD_W, ph, stroke=0, fill=1)
    c.restoreState()
    ip = 7
    bx, bw, by, bh = x + ip, CARD_W - 2 * ip, py_ + ip, ph - 2 * ip
    nf = None if p.get("_sin_foto_chess") else foto_nueva(p.get("_producto_original", p))
    if nf is None and (p.get("_sin_foto_chess") or not FOTOS_ORIGINALES or es_cortada(p) or p['codigo'].strip() in SIN_FOTO):
        placeholder(c, x, py_, CARD_W, ph, (p.get('marca') or '').strip(), k)
    elif nf is None:
        iw, ih = p['img_ancho'], p['img_alto']
        esc = min(bw / iw, bh / ih)
        dw, dh = iw * esc, ih * esc
        f_ = ESCALA_FOTOS.get(p['codigo'].strip(), 1.0); dw, dh = dw * f_, dh * f_
        oy = (bh - dh) / 2 if f_ == 1.0 else (bh - ih * esc) / 2   # escalada: apoyada en la misma base
        c.drawImage(imagen_impresion(p, dw, dh), bx + (bw - dw) / 2, by + oy, dw, dh)
    else:
        iw, ih = nf[1], nf[2]
        esc = min(bw / iw, bh / ih)
        dw, dh = iw * esc, ih * esc
        f_ = ESCALA_FOTOS.get(p['codigo'].strip(), 1.0); dw, dh = dw * f_, dh * f_
        oy = (bh - dh) / 2 if f_ == 1.0 else (bh - ih * esc) / 2
        PPI_META[p['codigo']] = (nf[3] / (dw / 72), (p.get('marca') or '').strip() or SIN_MARCA, p['nombre'])
        c.drawImage(nf[0], bx + (bw - dw) / 2, by + oy, dw, dh)
    c.setStrokeColor(LINEA); c.setLineWidth(0.5); c.line(x if RECUADRO else x + pad, py_, x + CARD_W - (0 if RECUADRO else pad), py_)
    # acento verde azulado sobre el panel
    if not DISENO_V2: c.setFillColor(TEAL); c.rect(x + pad, py_ - 0.2, 16, 1.6, stroke=0, fill=1)
    # descripción: la que trae el sistema (Excel de Chess), sin la marca (src/descripcion.py)
    princ, pres = descripcion.partes(p)
    if p.get('_titulo_chess'):
        princ = p['_titulo_chess']
    detalle = CHESS['precios'].get(p['codigo'].strip(), {}) if CHESS else {}
    if detalle.get('bulto'):
        pres = f"Bulto {detalle['cantidad']} u · {_fmt_precio(float(detalle['bulto']))}"
    # nombre: una línea si entra (8,2 → 7,2 pt); si no, dos líneas de 7,4 pt (texto lo más bajo posible)
    anchoN = CARD_W - 2 * pad
    size = (8.8 if DISENO_V2 else 8.2) * k
    while pdfmetrics.stringWidth(princ, 'Inter-Bold', size) > anchoN and size > (7.6 if DISENO_V2 else 7.2) * k: size -= 0.2 * k
    if pdfmetrics.stringWidth(princ, 'Inter-Bold', size) <= anchoN:
        lineas, lead = [princ], 8 * k
    else:
        size, lead = (7.6 if DISENO_V2 else 7.2) * k, (8.4 if DISENO_V2 else 8) * k
        lineas = texto_envuelto(c, princ, 'Inter-Bold', size, anchoN, 2)
    ty = py_ - 8.6 * k
    c.setFillColor(CARBON); c.setFont('Inter-Bold', size)
    for i, l in enumerate(lineas):
        c.drawString(x + pad, ty - i * lead, l)
    # línea inferior compacta: presentación (izq., gris) + código Chess (der.)
    cod = p['codigo']; base = y + 3.8 * k
    ancho_cod = 0
    if not cod.upper().startswith('NUEVO'):
        wnum = pdfmetrics.stringWidth(cod, 'Inter-Bold', 7.8 * k)
        wlab = pdfmetrics.stringWidth('CÓD. ', 'Inter-Medium', 7 * k)
        ancho_cod = wnum + wlab
        xr = x + CARD_W - pad
        c.setFillColor(CARBON); c.setFont('Inter-Bold', 7.8 * k); c.drawRightString(xr, base, cod)
        c.setFillColor(HexColor('#4A4E51') if DISENO_V2 else GREY); c.setFont('Inter-Medium', 7 * k); c.drawRightString(xr - wnum, base, 'CÓD. ')
    if pres:
        tam = 7.4 * k
        disp = CARD_W - 2 * pad - ancho_cod - 6 * k
        if pdfmetrics.stringWidth(pres, 'Inter', 7 * k) <= disp:
            while pdfmetrics.stringWidth(pres, 'Inter', tam) > disp and tam > 7 * k: tam -= 0.2
            c.setFillColor(HexColor('#55595C') if DISENO_V2 else GREY); c.setFont('Inter', tam); c.drawString(x + pad, base, pres)
        elif len(lineas) == 1:        # presentación larga: línea propia entre el nombre y el código
            pl = texto_envuelto(c, pres, 'Inter', 7 * k, CARD_W - 2 * pad, 1)[0]
            c.setFillColor(HexColor('#55595C') if DISENO_V2 else GREY); c.setFont('Inter', 7 * k); c.drawString(x + pad, ty - lead + 0.4, pl)
        else:
            pl = texto_envuelto(c, pres, 'Inter', 7 * k, disp, 1)[0]
            c.setFillColor(HexColor('#55595C') if DISENO_V2 else GREY); c.setFont('Inter', 7 * k); c.drawString(x + pad, base, pl)
    if CON_PRECIOS and p['codigo'].strip() in PRECIOS:
        # etiqueta de precio: pastilla carbón (contraste ~13:1), "$" en verde azulado, importe en blanco, "x unidad" al costado
        num = _fmt_precio(PRECIOS[p['codigo'].strip()])[2:]
        fs, fd = 10.2 * k, 7.6 * k
        wd, wn = pdfmetrics.stringWidth('$', 'Inter-Bold', fd), pdfmetrics.stringWidth(num, 'Inter-Bold', fs)
        pz, hz = 6 * k, 14 * k
        yb = base + 7.7 * k
        c.setFillColor(CARBON); c.roundRect(x + pad, yb, wd + wn + 2 * pz + 2 * k, hz, hz / 2, stroke=0, fill=1)
        c.setFillColor(TEAL); c.setFont('Inter-Bold', fd); c.drawString(x + pad + pz, yb + hz / 2 - 2.6 * k, '$')
        c.setFillColor(white); c.setFont('Inter-Bold', fs); c.drawString(x + pad + pz + wd + 2 * k, yb + hz / 2 - 3.5 * k, num)
        c.setFillColor(HexColor('#4A4E51')); c.setFont('Inter-Medium', 7.2 * k)      # el precio es siempre por unidad
        c.drawString(x + pad + wd + wn + 2 * pz + 2 * k + 5 * k, yb + hz / 2 - 2.5 * k, detalle.get('etiqueta', 'x unidad'))
    if cod.upper().startswith('NUEVO'):
        # cinta "NUEVO" (producto nuevo ingreso, sin código aún)
        tw = pdfmetrics.stringWidth('NUEVO', 'Inter-Bold', 7 * k) + 12 * k
        c.setFillColor(TEAL); c.roundRect(x + pad, py_ + ph - 6 * k - 13 * k, tw, 13 * k, 3, stroke=0, fill=1)
        c.setFillColor(white); c.setFont('Inter-Bold', 7 * k)
        c.drawString(x + pad + 6 * k, py_ + ph - 6 * k - 9.3 * k, 'NUEVO')
    # borde negro final por encima del panel
    if RECUADRO:
        c.setStrokeColor(black); c.setLineWidth(0.8)
        c.roundRect(x, y, CARD_W, CARD_H, R, stroke=1, fill=0)

def informe_faltantes():
    """Lista por marca de los productos sin foto (para pedirlas al proveedor)."""
    import collections
    falta = collections.defaultdict(list)
    for p in datos:
        m = (p.get('marca') or '').strip() or SIN_MARCA
        if m.upper() in {x.upper() for x in json.loads((ROOT / 'data/marcas_excluidas.json').read_text(encoding='utf-8'))}: continue
        if foto_nueva(p) is None: falta[m].append(p)
    total = sum(len(v) for v in falta.values())
    txt = ['# Fotos faltantes por marca', '',
           'Generado por `src/build_catalogo.py`. Guardar cada foto completa como `assets/fotos_nuevas/CÓDIGO.jpg` (ej. `10711.jpg`) y regenerar.', '',
           f'Productos sin foto: **{total}**', '', '| Marca | Productos sin foto |', '|---|---|']
    for m, v in sorted(falta.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        txt.append(f'| {m} | {len(v)} |')
    (ROOT / 'docs/FOTOS_FALTANTES.md').write_text('\n'.join(txt) + '\n', encoding='utf-8')

def informe_calidad():
    informe_faltantes()
    import collections, statistics
    v = sorted(PPI_META.values(), key=lambda t: t[0])
    if not v: return
    ppi = [t[0] for t in v]
    def n(a, b): return sum(1 for q in ppi if a <= q < b)
    por_marca = collections.defaultdict(list)
    for q, m, _ in v: por_marca[m].append(q)
    peores = sorted(por_marca.items(), key=lambda kv: statistics.median(kv[1]))[:15]
    txt = ["# Calidad de fotos para impresión", "",
           "Generado por `src/build_catalogo.py`. ppi = píxeles reales de la foto original por pulgada en el tamaño en que sale impresa (ideal para papel fotográfico: 300).", "",
           f"- Fotos con imagen en el catálogo: {len(v)}", f"- Mediana: {statistics.median(ppi):.0f} ppi",
           f"- Menos de 100 ppi: {n(0, 100)}", f"- 100–150 ppi: {n(100, 150)}", f"- 150–200 ppi: {n(150, 200)}", f"- 200 o más: {n(200, 1e9)}", "",
           "El remuestreo a 300 ppp con enfoque suave evita el pixelado pero no recupera detalle. Para nitidez real hacen falta fotos nuevas.", "",
           "## Marcas con las fotos más blandas (mediana ppi)", ""]
    txt += [f"- {m}: {statistics.median(q):.0f} ppi ({len(q)} fotos)" for m, q in peores]
    (ROOT / 'docs/CALIDAD_FOTOS.md').write_text('\n'.join(txt) + '\n', encoding='utf-8')

def portada_categoria(c, titulo, hojas):
    """Hoja separadora de categoría: título grande y lista de marcas que incluye."""
    lh = 36; lw = lh * LW / LH
    dibujar_logo(c, M - 4, H - 44 - lh, lw, lh)
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 13)
    c.drawRightString(W - M, H - 58, 'CATÁLOGO COMERCIAL')
    y = H / 2 + 70
    c.setFillColor(CARBON); c.setFont('Inter-Bold', 30)
    ancho = W - 2 * M - 20
    palabras, lineas, cur = titulo.split(' '), [], ''
    for w_ in palabras:
        t = (cur + ' ' + w_).strip()
        if pdfmetrics.stringWidth(t, 'Inter-Bold', 30) > ancho and cur: lineas.append(cur); cur = w_
        else: cur = t
    lineas.append(cur)
    for ln in lineas:
        c.drawCentredString(W / 2, y, ln); y -= 38
    c.setStrokeColor(TEAL); c.setLineWidth(2.4)
    c.line(W / 2 - 60, y + 6, W / 2 + 60, y + 6)
    y -= 26
    c.setFillColor(GREY); c.setFont('Inter-Medium', 10.5)
    txt = ' · '.join(hojas)
    palabras, cur = txt.split(' '), ''
    for w_ in palabras:
        t = (cur + ' ' + w_).strip()
        if pdfmetrics.stringWidth(t, 'Inter-Medium', 10.5) > ancho and cur:
            c.drawCentredString(W / 2, y, cur); y -= 15; cur = w_
        else: cur = t
    c.drawCentredString(W / 2, y, cur)
    pie(c, '')

def main():
    if CHESS:
        faltantes = sorted({p['codigo'].strip() for grupo, filas in PAGINAS if grupo != '__CAT__'
                            for fila in filas for _, _, productos in fila for p in productos
                            if p['codigo'].strip() not in PRECIOS})
        if faltantes:
            raise ValueError('Artículos sin precio vigente: ' + ', '.join(faltantes))
    OUT.parent.mkdir(exist_ok=True)
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle('Catálogo comercial TUMALAC'); c.setAuthor('TUMALAC Distribuidora')
    if CHESS: c.setSubject('Catálogo de productos con precios de Chess ERP')
    else: c.setSubject('Catálogo de productos con precios · Noviembre 2026' if CON_PRECIOS else 'Catálogo de productos sin precios · Noviembre 2026')
    portada(c)
    for marca_pag, filas in PAGINAS:
        marco(c)
        if marca_pag == '__CAT__':
            portada_categoria(c, *filas); c.showPage(); continue
        cabecera(c, '')
        y = TOP_PAG
        for fila in filas:
            if any(e for _, e, _ in fila):
                for m_, e, ch in fila:
                    if e and '\x00SUB:' in e and not e.startswith('\x00SUB:'):
                        banda(c, y, m_, True); y -= BAND_H + GAP; banda_sub(c, y, e.split('\x00SUB:')[1], m_)
                    elif e and e.startswith('\x00SUB:'): banda_sub(c, y, e[5:], m_)
                    elif e: banda(c, y, m_, 'continuación' in e)
                y -= BAND_H + GAP
            m_ = fila[0][0]
            esc_m = ESC_MARCA.get(m_.upper(), {}).get(fila[0][2][0].get('_marca_orig', '').upper()) if fila[0][2] else None
            esc = esc_m or (K2 if m_ in HOJAS_2COL else (1.4 if CUENTA.get(m_, 99) <= 2 else 1.0))           # marcas con 1–2 productos: tarjetas grandes
            fm = ESC_FILA.get(id(fila[0][2]), 1.0)
            if fm < 1: esc *= fm
            cw, chh = CARD_W * esc, CARD_H * esc
            for _, _, ch in fila:
                x0 = (W - (len(ch) * cw + (len(ch) - 1) * GAP)) / 2 if (m_ in HOJAS_2COL or esc_m or fm < 1) else ((W - (len(ch) * cw + (len(ch) - 1) * GAP)) / 2 if esc > 1 and CUENTA.get(m_, 99) > 1 else M)   # 1 producto: a la izquierda, deja lugar para sumar
                for col, p in enumerate(ch):
                    tarjeta(c, x0 + col * (cw + GAP), y - chh, p, cw, chh)
            y -= chh - CARD_H
            y -= CARD_H + GAP
        pie(c, marca_pag)
        if PESTANIAS: pestania(c, marca_pag)
        c.showPage()
    if CONTRAPORTADA: contraportada(c)
    c.save()
    informe_calidad()
    if CON_PRECIOS:
        sp = [p['codigo'] for _, fs in PAGINAS if _ != '__CAT__' for f in fs for _, _, ch in f for p in ch if p['codigo'].strip() not in PRECIOS]
        print(f'Precios: {len(PRECIOS)} cargados, {len(sp)} productos sin precio')
    print('OK', OUT, TOTAL, 'páginas')

if __name__ == '__main__':
    main()
