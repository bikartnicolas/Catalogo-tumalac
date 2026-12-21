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
RETRY_WAITS = (130, 200, 300)  # espera (s) ante 429/5xx/corte de red si Chess no indica Retry-After
CALL_GAP = 130                # a 100 s Chess rechazaba ~1 de cada 3 consultas: se hace una cada 130 s
PAGE_GAP = CALL_GAP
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

    def article(self, code, retry=False):
        """Ficha de un solo artículo (para códigos nuevos que todavía no están en la caché)."""
        result = self.request('articulos/', {'artículo': code}, retry=retry)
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
    from productos_catalogo import cargar_productos
    products = cargar_productos(ROOT)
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


def article_directory(cache):
    # En Codex la carpeta de trabajo del catálogo puede cambiar entre pedidos.
    workspace = Path('/workspace/work')
    default = workspace / 'chess-entregas/cache' if cache.resolve().is_relative_to(workspace) else cache
    directory = Path(os.environ.get('CHESS_ARTICLES_DIR') or default)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


class Articulos:
    """Fichas de AR526. Usar CHESS_ARTICLES_DIR para compartir una carpeta privada
    persistente entre ejecuciones con distintas rutas de --cache.
    """

    def __init__(self, cache):
        directory = article_directory(cache)
        self.file = directory / 'articulos.json'
        self.partial_file = directory / 'articulos_parcial.json'
        self.data = {}
        for path in dict.fromkeys([ARTICLES_SEED, cache / 'articulos.json', self.file]):
            saved = read_json(path)
            if saved and saved.get('articulos'):
                self.data.update(saved['articulos'])
        self.partial = read_json(self.partial_file) or read_json(cache / 'articulos_parcial.json')
        if self.data:
            if self.partial:
                self.data = {**self.partial['articulos'], **self.data}
            if (read_json(self.file) or {}).get('articulos') != self.data:
                self.save()
            self.partial = None
            self.partial_file.unlink(missing_ok=True)
        self.unknown = {}

    def save(self):
        write_json(self.file, {'fecha': time.time(), 'articulos': self.data})

    def missing(self, rows):
        _, codes = catalog_codes()
        priced = {str(r['id_articulo']) for r in rows
                  if r['id_lista_precios'] == 1 and not flag(r['Anulado'])
                  and Decimal(r['Precio_Final']) > 0 and r['Unidades_Bulto'] > 0}
        known = self.data or (self.partial or {}).get('articulos', {})
        now = time.monotonic()
        return sorted(c for c in (codes & priced) - set(known) if self.unknown.get(c, 0) <= now)

    def finish_initial(self):
        self.data = self.partial['articulos']
        self.save()
        self.partial_file.unlink(missing_ok=True)
        self.partial = None

    def work(self, chess, rows, retry=False):
        """Una consulta por paso. Solo la primera carga necesita paginación."""
        pending = self.missing(rows)
        if not pending:
            if self.partial and not self.data:
                self.finish_initial()
            return
        if self.data:
            code = pending[0]
            found = chess.article(code, retry=retry)
            if code not in found:
                self.unknown[code] = time.monotonic() + 86400
                logging.warning('Chess no devolvió la ficha %s. Se posterga su consulta.', code)
                return
            self.data[code] = found[code]
            self.save()
            logging.info('Ficha nueva guardada: %s', code)
            return

        if self.partial is None:
            self.partial = {'siguiente': 1, 'articulos': {}}
        page = self.partial['siguiente']
        batch, count = chess.article_page(page, retry=retry)
        if not batch and page == 1:
            raise ChessNoDisponible('Primer lote de artículos vacío')
        if batch and set(batch) <= self.partial['articulos'].keys():
            raise ChessNoDisponible(f'Lote repetido: {page}. Se conserva el avance.')
        self.partial['articulos'].update(batch)
        self.partial['siguiente'] = page + 1
        logging.info('Lote inicial %s: %s fichas', page, count)
        if count < 100 or not self.missing(rows):
            self.finish_initial()
        else:
            write_json(self.partial_file, self.partial)

    def complete(self, chess, rows):
        while self.missing(rows):
            time.sleep(PAGE_GAP)
            self.work(chess, rows, retry=True)
        if self.partial and not self.data:
            self.finish_initial()


def run(chess, cache, download, once=False):
    """Reservar la caché antes de leerla. El SO libera el bloqueo al terminar."""
    lock = article_directory(cache) / 'sincronizador.lock'
    with lock.open('a+b') as handle:
        try:
            if os.name == 'nt':
                import msvcrt
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except (BlockingIOError, PermissionError) as error:
            raise ChessNoDisponible('Caché ocupada o sin permiso de bloqueo. Se omite esta ejecución.') from error
        return _run(chess, cache, download, once)


def _run(chess, cache, download, once=False):
    cache.mkdir(parents=True, exist_ok=True)
    last_pdf = cache / PDF
    fingerprint = cache / 'precios.sha256'
    prev = fingerprint.read_text().strip() if fingerprint.exists() and last_pdf.exists() else None
    last_copy = 0
    articles = Articulos(cache)
    rows = None
    articles_turn = False
    while True:
        try:
            if articles_turn and rows is not None and articles.missing(rows):
                articles.work(chess, rows)
                articles_turn = False
            else:
                rows = chess.prices(retry=once)
                articles_turn = True
            if once:
                articles.complete(chess, rows)
            elif not articles.data:
                if articles.partial and not articles.missing(rows):
                    articles.finish_initial()
                elif articles.missing(rows):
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
