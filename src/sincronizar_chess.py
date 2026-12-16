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
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parent.parent
API = 'https://magio.chesserp.com/AR526/web/api/chess/v1'
PDF = 'Catalogo_TUMALAC_CON_PRECIOS.pdf'
RETRY_WAITS = (30, 60, 120)   # espera (s) ante 429/5xx/corte de red si Chess no indica Retry-After
CALL_GAP = 100                # Chess admite ~1 consulta cada 90 s: se hace una cada 100 s
PAGE_GAP = CALL_GAP
ARTICLES_MAX_AGE = 24 * 3600  # los datos de artículo (pesable/anulado) se refrescan una vez por día
ARTICLES_SEED = ROOT / 'data/chess/articulos.json'  # copia inicial versionada, por si la caché está vacía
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

    def _open(self, endpoint, parameters=None, login=False):
        url = f'{API}/{endpoint}'
        if parameters:
            url += '?' + urlencode(parameters)
        if login:
            req = Request(url, json.dumps(self.credentials).encode(), {'Content-Type': 'application/json'})
        else:
            req = Request(url, headers={'Cookie': self.cookie})
        with self.opener.open(req, timeout=60) as response:
            result = json.load(response, parse_float=Decimal)
        if result.get('error'):
            raise ValueError(f'Chess devolvió un error en {endpoint}')
        return result

    def request(self, endpoint, parameters=None, login=False, retry=True):
        """Consulta Chess reintentando ante límite de consultas (429), errores 5xx y cortes de red."""
        relogged = False
        for attempt in range(len(RETRY_WAITS) + 1):
            try:
                if not login and not self.cookie:
                    self.login()
                return self._open(endpoint, parameters, login)
            except HTTPError as error:
                if error.code == 401 and not login and not relogged:
                    relogged = True
                    self.cookie = None
                    continue
                if error.code != 429 and error.code < 500:
                    raise
                wait = retry_after(error.headers.get('Retry-After'))
                reason = f'HTTP {error.code}'
            except (URLError, TimeoutError, ConnectionError) as error:
                wait, reason = None, type(error).__name__
            if attempt == len(RETRY_WAITS) or not retry:
                raise ChessNoDisponible(f'{endpoint}: {reason} tras {attempt + 1} intentos')
            wait = wait if wait is not None else RETRY_WAITS[attempt]
            logging.warning('Chess respondió %s en %s. Reintento en %s s.', reason, endpoint, wait)
            time.sleep(wait)

    def login(self):
        self.cookie = self.request('auth/login', login=True)['sessionId']

    def prices(self, retry=True):
        return self.request('listaPrecios/', {'Lista': 1}, retry=retry)['dsListaPreciosApi']['eListaPrecios']

    def article(self, code):
        """Ficha de un solo artículo (para códigos nuevos que todavía no están en la caché)."""
        result = self.request('articulos/', {'artículo': code}, retry=False)
        rows = (result.get('Articulos') or {}).get('eArticulos') or []
        return {
            str(row['idArticulo']): {'anulado': flag(row['anulado']), 'pesable': flag(row['pesable'])}
            for row in rows if str(row['idArticulo']) == str(code)
        }

    def article_page(self, page, retry=True):
        """Un lote de 100 artículos, solo con los campos que usa el catálogo."""
        result = self.request('articulos/', {'nroLote': page, 'anulado': 'false'}, retry=retry)
        rows = (result.get('Articulos') or {}).get('eArticulos') or []
        return {
            str(row['idArticulo']): {'anulado': flag(row['anulado']), 'pesable': flag(row['pesable'])}
            for row in rows
        }, len(rows)


class ChessNoDisponible(ValueError):
    pass


def flag(value):
    """Chess documenta estos campos como SI/NO; según la versión llegan como booleano o como texto."""
    if isinstance(value, str):
        return value.strip().upper() in ('SI', 'SÍ', 'S', 'TRUE', '1')
    return bool(value)


def retry_after(value):
    try:
        return min(max(int(value), 1), 600)
    except (TypeError, ValueError):
        return None


def cents(value):
    return str(value.quantize(Decimal('.01'), rounding=ROUND_HALF_UP))


def catalog_codes():
    products = json.loads((ROOT / 'data/productos.json').read_text(encoding='utf-8'))
    codes = {p['codigo'].strip() for p in products}
    codes.update(str(c) for values in REPLACEMENTS.values() for c in values)
    return products, codes


def snapshot(rows, articles):
    source = {}
    products, codes = catalog_codes()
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


def describe(error):
    if isinstance(error, HTTPError):
        return f'HTTP {error.code}'
    return str(error) if isinstance(error, ValueError) else type(error).__name__


def read_json(path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def write_json(path, value):
    staging = path.with_suffix('.tmp')
    staging.write_text(json.dumps(value, sort_keys=True), encoding='utf-8')
    os.replace(staging, path)


class Articulos:
    """Mantiene pesable/anulado de los artículos sin frenar la actualización de precios.

    Chess limita /articulos/ a ~1 consulta cada 90 s, y la lista completa son decenas de lotes.
    Se baja de a un lote por vuelta, guardando el avance en disco: si el proceso se corta o
    Chess responde 429, se retoma desde el último lote guardado. Mientras tanto se usa la última
    lista completa (o la copia inicial del repositorio).
    """

    def __init__(self, cache):
        self.file = cache / 'articulos.json'
        self.partial_file = cache / 'articulos_parcial.json'
        saved = read_json(self.file) or read_json(ARTICLES_SEED) or {}
        self.data = saved.get('articulos')
        self.fetched_at = float(saved.get('fecha', 0))
        self.partial = read_json(self.partial_file) or None
        self.last_call = 0
        self.unknown = set()  # códigos que Chess no devolvió al consultarlos de a uno

    def missing(self, rows):
        """Códigos del catálogo con precio en Chess pero sin ficha en la caché (artículos nuevos)."""
        _, codes = catalog_codes()
        priced = {str(r['id_articulo']) for r in rows if not r['Anulado']}
        return sorted((codes & priced) - set(self.data or {}) - self.unknown)

    def work(self, chess, rows):
        """Una sola consulta a Chess: primero fichas de artículos nuevos, si no, un lote de la descarga diaria."""
        pending = self.missing(rows) if self.data is not None else []
        if not pending:
            return self.step(chess)
        code = pending[0]
        self.last_call = time.monotonic()
        try:
            found = chess.article(code)
        except ChessNoDisponible as error:
            logging.info('Ficha del artículo %s pendiente (%s).', code, error)
            return False
        if not found:
            self.unknown.add(code)
            logging.warning('Chess no devolvió la ficha del artículo %s.', code)
            return False
        self.data.update(found)
        write_json(self.file, {'fecha': self.fetched_at, 'articulos': self.data})
        logging.info('Ficha del artículo nuevo %s agregada.', code)
        return True

    def pending_work(self, rows):
        return self.due() or bool(self.data is not None and self.missing(rows))

    def due(self):
        return self.partial is not None or time.time() - self.fetched_at >= ARTICLES_MAX_AGE

    def step(self, chess):
        """Pide como mucho un lote. Devuelve True cuando completó una lista nueva."""
        if not self.due() or time.monotonic() - self.last_call < PAGE_GAP and self.last_call:
            return False
        if self.partial is None:
            self.partial = {'siguiente': 1, 'articulos': {}}
        page = self.partial['siguiente']
        self.last_call = time.monotonic()
        try:
            rows, count = chess.article_page(page, retry=False)
        except ChessNoDisponible as error:
            logging.info('Lote %s de artículos pendiente (%s). Se reintenta en %s s.', page, error, PAGE_GAP)
            return False
        if rows and set(rows) <= set(self.partial['articulos']):
            logging.warning('Chess repitió el lote %s de artículos. Se reinicia la descarga.', page)
            self.partial = None
            self.partial_file.unlink(missing_ok=True)
            return False
        self.partial['articulos'].update(rows)
        logging.info('Lote %s de artículos: %s', page, count)
        if count < 100 or page >= 500:
            # Los lotes traen solo artículos vigentes. Los anulados que se consultaron de a uno se
            # conservan para no volver a pedirlos cada día; el resto se reemplaza por la lista nueva.
            fresh = self.partial['articulos']
            kept = {c: v for c, v in (self.data or {}).items() if v['anulado'] and c not in fresh}
            self.data = {**kept, **fresh}
            self.fetched_at = time.time()
            write_json(self.file, {'fecha': self.fetched_at, 'articulos': self.data})
            self.partial = None
            self.partial_file.unlink(missing_ok=True)
            logging.info('Artículos actualizados desde Chess (%s)', len(self.data))
            return True
        self.partial['siguiente'] = page + 1
        write_json(self.partial_file, self.partial)
        return False

    def complete(self, chess):
        """Para --una-vez sin ninguna copia: baja la lista entera respetando el límite."""
        self.last_call = self.last_call or time.monotonic()  # recién se consultaron los precios
        while self.data is None:
            self.step(chess)
            if self.data is None:
                time.sleep(5)


def run(chess, cache, download, once=False):
    cache.mkdir(parents=True, exist_ok=True)
    last_pdf = cache / PDF
    fingerprint = cache / 'precios.sha256'
    prev = fingerprint.read_text().strip() if fingerprint.exists() and last_pdf.exists() else None
    last_copy = 0
    articles = Articulos(cache)
    rows = None
    articles_turn = False
    waiting_articles = False
    while True:
        try:
            # Una sola consulta por vuelta: Chess corta con 429 si se le pide más de ~1 por minuto y medio.
            # Se alterna precios y artículos solo mientras haya artículos por bajar; si no, siempre precios.
            if not once and rows is not None and articles_turn and articles.pending_work(rows):
                articles.work(chess, rows)
            else:
                rows = chess.prices(retry=once)
            articles_turn = not articles_turn
            if once:
                articles.complete(chess)
            if articles.data is None:
                if not waiting_articles:
                    logging.info('Todavía no hay datos de artículos: se descargan de a un lote. '
                                 'El primer PDF sale cuando termine.')
                    waiting_articles = True
                time.sleep(CALL_GAP)
                continue
            data = json.dumps(snapshot(rows, articles.data), sort_keys=True, ensure_ascii=False).encode()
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
            detalle = describe(error)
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
        time.sleep(CALL_GAP)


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
