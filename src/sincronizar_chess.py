"""Actualiza el PDF con la Lista Genérica y lo copia cada hora a Windows."""
import argparse
import hashlib
import json
import logging
import os
import shutil
import subprocess
import sys
import tempfile
import time
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parent.parent
API = 'https://magio.chesserp.com/AR526/web/api/chess/v1'
PDF = 'Catalogo_TUMALAC_CON_PRECIOS.pdf'
REPLACEMENTS = {
    48: (424840,), 391: (), 582: (428401, 428755), 601: (430100,),
    602: (430102,), 603: (), 106: (430266,), 107: (430264,),
    108: (430265,), 109: (430270,), 110: (430267,), 111: (430268,),
    112: (430269,), 369: (430088,), 370: (430089,),
}
BOXES = {'380', '541', '427441', '427442', '427443', '427444', '430143', '430144'}
PACKS = {'129', '186'}
TEREPIN = {'430097': 'RELLENAS DE FRUTOS DEL BOSQUE', '430110': 'PEPAS DE BATATA'}
PRODUCT_TITLES = {'428401': 'JUGO DE BANANA, ANANÁ Y FRUTILLA 1 L', '428755': 'JUGO DE NARANJA 1 L'}


class SinRedirecciones(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Chess:
    def __init__(self, user, password):
        self.credentials = {'usuario': user, 'password': password}
        self.opener = build_opener(SinRedirecciones())
        self.cookie = None

    def request(self, endpoint, parameters=None, login=False):
        url = f'{API}/{endpoint}'
        if parameters:
            url += '?' + urlencode(parameters)
        if login:
            req = Request(url, json.dumps(self.credentials).encode(), {'Content-Type': 'application/json'})
        else:
            req = Request(url, headers={'Cookie': self.cookie})
        with self.opener.open(req, timeout=30) as response:
            result = json.load(response, parse_float=Decimal)
        if result.get('error'):
            raise ValueError(f'Chess devolvió un error en {endpoint}')
        return result

    def login(self):
        self.cookie = self.request('auth/login', login=True)['sessionId']

    def prices(self):
        from urllib.error import HTTPError
        if not self.cookie:
            self.login()
        try:
            result = self.request('listaPrecios/', {'Lista': 1})
        except HTTPError as error:
            if error.code != 401:
                raise
            self.login()
            result = self.request('listaPrecios/', {'Lista': 1})
        return result['dsListaPreciosApi']['eListaPrecios']

    def articles(self):
        articles = {}
        for page in range(1, 101):
            result = self.request('articulos/', {'nroLote': page, 'anulado': 'false'})
            rows = (result.get('Articulos') or {}).get('eArticulos') or []
            if any(str(row['idArticulo']) in articles for row in rows):
                raise ValueError('Chess devolvió un lote de artículos repetido')
            articles.update({str(row['idArticulo']): row for row in rows})
            if len(rows) < 100:
                return articles
        raise ValueError('La paginación de artículos no terminó')


def cents(value):
    return str(value.quantize(Decimal('.01'), rounding=ROUND_HALF_UP))


def snapshot(rows, articles):
    source = {}
    products = json.loads((ROOT / 'data/productos.json').read_text(encoding='utf-8'))
    codes = {p['codigo'].strip() for p in products}
    codes.update(str(c) for values in REPLACEMENTS.values() for c in values)
    for row in rows:
        code = str(row['id_articulo'])
        if code not in codes or row['id_lista_precios'] != 1 or row['Anulado']:
            continue
        value, quantity = Decimal(row['Precio_Final']), row['Unidades_Bulto']
        if not value.is_finite() or value <= 0 or quantity <= 0:
            continue
        if code in source:
            raise ValueError(f'Más de un precio activo para {code}')
        source[code] = row
    if not source:
        raise ValueError('Chess no devolvió precios aplicables al catálogo')

    prices = {}
    for code, row in source.items():
        ficha = articles.get(code)
        if not ficha or ficha['anulado']:
            continue
        quantity = row['Unidades_Bulto']
        total = Decimal(row['Precio_Final'])
        measure = 'kg' if ficha['pesable'] else 'caja' if code in BOXES else 'pack' if code in PACKS else 'unidad'
        prices[code] = {
            'importe': cents(total / quantity),
            'etiqueta': 'presentación a confirmar' if code == '429904' else f'x {measure}',
        }
        if code in TEREPIN:
            prices[code].update(bulto=cents(total), cantidad=quantity)

    changes = {}
    for order, replacements in REPLACEMENTS.items():
        variants = []
        for code in map(str, replacements):
            if code not in prices:
                raise ValueError(f'Falta el precio vigente del código de reemplazo {code}')
            title = source[code]['des_articulo'].strip()
            variants.append({
                'codigo': code, 'nombre': title, 'desc_excel': title,
                '_titulo_chess': PRODUCT_TITLES.get(code),
                '_sin_foto_chess': order not in range(106, 113),
            })
        changes[str(order)] = variants
    for p in products:
        if p['codigo'] in TEREPIN:
            changes[str(p['orden'])] = [{
                '_titulo_chess': TEREPIN[p['codigo']], '_sin_foto_chess': True,
            }]
    return {'precios': prices, 'ajustes': changes}


def copy_atomic(source, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as file:
        staging = Path(file.name)
    try:
        shutil.copyfile(source, staging)
        os.replace(staging, destination)
    finally:
        staging.unlink(missing_ok=True)


def render(data, destination):
    from pypdf import PdfReader
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        path = Path(temp)
        feed = path / 'precios.json'
        pdf = path / PDF
        feed.write_bytes(data)
        env = dict(os.environ, PYTHONIOENCODING='utf-8', CATALOGO_CHESS_JSON=str(feed), CATALOGO_OUT=str(pdf))
        resultado = subprocess.run(
            [sys.executable, str(ROOT / 'src/build_catalogo.py'), '--con-precios'],
            env=env, capture_output=True, encoding='utf-8', errors='replace', timeout=480,
        )
        if resultado.returncode:
            detalle = resultado.stderr.strip().splitlines()
            raise ValueError(detalle[-1] if detalle else 'Falló el generador de PDF')
        reader = PdfReader(pdf)
        if not reader.pages or not any('$' in page.extract_text() for page in reader.pages):
            raise ValueError('El PDF generado no contiene precios')
        copy_atomic(pdf, destination)


def run(chess, cache, download, once=False):
    cache.mkdir(parents=True, exist_ok=True)
    last_pdf = cache / PDF
    fingerprint = cache / 'precios.sha256'
    prev = fingerprint.read_text().strip() if fingerprint.exists() and last_pdf.exists() else None
    last_copy = 0
    articles = None
    checked_articles = 0
    while True:
        try:
            rows = chess.prices()
            if articles is None or time.monotonic() - checked_articles >= 3600:
                articles = chess.articles()
                checked_articles = time.monotonic()
            data = json.dumps(snapshot(rows, articles), sort_keys=True, ensure_ascii=False).encode()
            digest = hashlib.sha256(data)
            for path in sorted((ROOT / 'data').glob('*.json')):
                digest.update(path.read_bytes())
            for name in ('build_catalogo.py', 'descripcion.py'):
                digest.update((ROOT / 'src' / name).read_bytes())
            digest = digest.hexdigest()
            if digest != prev:
                render(data, last_pdf)
                fingerprint.write_text(digest)
                prev = digest
                logging.info('Catálogo actualizado desde Chess')
        except Exception as error:
            if once:
                raise
            detalle = str(error) if isinstance(error, ValueError) else type(error).__name__
            logging.error('Sincronización pendiente (%s). Se conserva el último PDF.', detalle)
        if last_pdf.exists() and (once or last_copy == 0 or time.monotonic() - last_copy >= 3600):
            try:
                copy_atomic(last_pdf, download)
                last_copy = time.monotonic()
                logging.info('Guardado en %s', download)
            except OSError:
                if once:
                    raise
                logging.warning('No se pudo reemplazar el PDF de Descargas. Se reintentará.')
        if once:
            return
        time.sleep(60)


def main():
    from dotenv import dotenv_values

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--env', type=Path, required=True)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--destino', type=Path, required=True)
    parser.add_argument('--una-vez', action='store_true')
    args = parser.parse_args()
    config = dotenv_values(args.env, encoding='utf-8-sig', interpolate=False)
    user = config.get('CHESS_USER')
    password = config.get('CHESS_PASS')
    if not user or not password:
        parser.error('El archivo .env debe definir CHESS_USER y CHESS_PASS')
    args.cache.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(filename=args.cache / 'sincronizacion.log', encoding='utf-8',
                        level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
    run(Chess(user, password), args.cache, args.destino, args.una_vez)


if __name__ == '__main__':
    main()
