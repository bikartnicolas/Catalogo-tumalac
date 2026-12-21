import json


def cargar_productos(root):
    data = root / 'data'
    productos = json.loads((data / 'productos.json').read_text(encoding='utf-8'))
    altas = json.loads((data / 'altas_20261221.json').read_text(encoding='utf-8'))
    codigos = {producto['codigo'] for producto in altas}
    return [producto for producto in productos if producto['codigo'] not in codigos] + altas
