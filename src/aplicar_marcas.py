"""Cruza data/productos.json con data/fuentes/plantillaPreciosCompleta.xlsx (por código) y agrega 'marca'."""
import json, openpyxl, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
ws = openpyxl.load_workbook(R / 'data/fuentes/plantillaPreciosCompleta.xlsx', read_only=True).active
filas = [r for r in list(ws.iter_rows(values_only=True))[2:] if r[0] is not None]
m = {str(r[0]).strip(): (r[2] or '').replace('(MARCA)', '').strip() for r in filas}
desc = {str(r[0]).strip(): ' '.join(str(r[1] or '').split()) for r in filas}
d = json.load(open(R / 'data/productos.json'))
n = 0
for p in d:
    p['marca'] = m.get(p['codigo'], '')
    p['desc_excel'] = desc.get(p['codigo'], '')
    n += bool(p['marca'])
json.dump(d, open(R / 'data/productos.json', 'w'), ensure_ascii=False, indent=1)
print('con marca:', n, 'de', len(d))
