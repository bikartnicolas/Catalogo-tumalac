"""Descripción de cada producto en el catálogo: la que trae el sistema (Excel de Chess), tal cual,
sin la marca (la marca ya figura en el encabezado de la hoja).
Si el producto no está en el Excel se usa la del catálogo viejo.
partes(p) -> (descripción, ''). La presentación ya no se separa."""
import re

MARCAS = set()   # todas las marcas conocidas (las carga build_catalogo.py)

def _quitar_marca(txt, marca):
    """Quita la marca del final de la descripción: primero la propia del producto, luego cualquier
    otra marca conocida (el Excel a veces trae una marca distinta al final)."""
    cands = ([marca] if marca else []) + sorted((m for m in MARCAS if len(m) >= 3), key=len, reverse=True)
    for mc in cands:
        mw = mc.upper().split()
        for n in range(len(mw), 0, -1):
            suf = ' '.join(mw[-n:])
            if (n == len(mw) or len(suf) >= 4) and txt.upper().endswith(suf) and len(txt) > len(suf) \
               and txt[-len(suf) - 1] in ' )':
                return txt[:len(txt) - len(suf)].rstrip()
    return txt

import json as _json
from pathlib import Path as _Path
_NC = _Path(__file__).resolve().parent.parent / 'data/nombres_comerciales.json'
NOMBRES_COMERCIALES = _json.loads(_NC.read_text(encoding='utf-8')) if _NC.exists() else {}   # {código: [nombre, presentación]}

def partes(p):
    if p['codigo'].strip() in NOMBRES_COMERCIALES:
        nm, pr = NOMBRES_COMERCIALES[p['codigo'].strip()]
        return nm, pr
    txt = ' '.join(((p.get('desc_excel') or '').strip() or p['nombre']).split())
    txt = re.sub(r'\)(?=[A-Za-zÁÉÍÓÚÑ])', ') ', txt)           # "(12U X 370GR)ENTRENUTS" -> "... ENTRENUTS"
    txt = _quitar_marca(txt, (p.get('marca') or '').strip())
    return txt, ''
