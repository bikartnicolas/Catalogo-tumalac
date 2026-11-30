"""Crea data/precios.csv con todos los códigos del catálogo (precio vacío) para completar.
Si ya existe, conserva los precios cargados y agrega los códigos nuevos."""
import json, csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
excl = set(json.loads((ROOT/'data/productos_excluidos.json').read_text(encoding='utf-8')))
prods = json.loads((ROOT/'data/productos.json').read_text(encoding='utf-8'))
f = ROOT/'data/precios.csv'
previos = {}
if f.exists():
    for ln in f.read_text(encoding='utf-8-sig').splitlines()[1:]:
        c, _, rest = ln.partition(';'); previos[c.strip()] = rest.split(';')[0]
filas, vistos = [], set()
for p in prods:
    cod = p['codigo'].strip()
    if cod in excl or cod in vistos or cod.upper().startswith('NUEVO'): continue
    vistos.add(cod)
    filas.append((cod, previos.get(cod, ''), p['nombre']))
with open(f, 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh, delimiter=';'); w.writerow(['codigo', 'precio_unitario', 'descripcion'])
    w.writerows(filas)
print(len(filas), 'códigos en', f)
