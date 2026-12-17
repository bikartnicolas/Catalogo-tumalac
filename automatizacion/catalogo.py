from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import sys, json, re, fitz, openpyxl

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
import sincronizar_chess as s

units = json.loads((HERE / "unidades.json").read_text(encoding="utf8"))
codes = set(units)


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def money(n):
    return str(Decimal(str(n)).quantize(Decimal(".01"), rounding=ROUND_HALF_UP))


def extract(path):
    with fitz.open(path) as pdf:
        t = "\n".join(p.get_text() for p in pdf)
    pairs = re.findall(r"^(\d+) *\nCÓD\. *\n(?:[^\n]+\n)?\$ *([\d.,]+)", t, re.M)
    check(
        len(pairs) == len(dict(pairs)) == len(re.findall(r"^(\d+) *\nCÓD\.", t, re.M))
        and pairs,
        "PDF incompleto o duplicado",
    )
    return {k: money(v.replace(".", "").replace(",", ".")) for k, v in pairs}


def read(file):
    book = openpyxl.load_workbook(file, read_only=True, data_only=True)
    try:
        rows = iter(book["Lista Columnas"].values)
        h = next(rows)
        idx = [0, 1, 2, 4, 6, 8]
        check(
            [h[i] for i in idx]
            == [
                "Artículo",
                "Descripción",
                "Unidades",
                "Lista",
                "P. Final",
                "P.Final Unitario",
            ],
            "Formato incorrecto",
        )
        x = {}
        for r in rows:
            if r[4] == 0 or not any(r):
                continue
            if not r[0] and r[4] is None and not r[8]:
                continue
            check(r[4] == 1, "Lista incorrecta")
            k = str(r[0])
            check(k.isdigit() and k not in x, "Código inválido o duplicado " + k)
            x[k] = r
        check(
            len(codes) == 1013 and "430319" in codes and "424952" not in codes,
            "Padrón incorrecto",
        )
        check(codes <= x.keys(), "Faltan códigos " + str(sorted(codes - x.keys())))
        for k in codes:
            r = x[k]
            check(
                str(r[1] or "").strip()
                and all(isinstance(r[i], (float, int)) and r[i] > 0 for i in [2, 6, 8])
                and Decimal(money(r[8])) > 0,
                "Revisar código " + k,
            )
        check(
            x["430319"][2] == 8
            and "CHUPETON" in x["430319"][1].upper().replace("Ó", "O"),
            "Revisar 430319",
        )
        return x
    finally:
        book.close()


def render(x, dest):
    (s.ROOT / "docs").mkdir(exist_ok=True)
    prices = {}
    for k in codes:
        unit = units.get(k, "unidad")
        prices[k] = dict(
            importe=money(x[k][8]),
            etiqueta="x " + unit if unit != "presentación a confirmar" else unit,
        )
        if k in s.TEREPIN:
            prices[k].update(bulto=money(x[k][6]), cantidad=x[k][2])
    changes = {
        str(order): [
            {
                "codigo": str(c),
                "nombre": x[str(c)][1],
                "desc_excel": x[str(c)][1],
                "_titulo_chess": s.PRODUCT_TITLES.get(str(c)),
                "_sin_foto_chess": order not in range(106, 113)
                and (order, str(c)) not in {(369, "430088"), (601, "430100")},
            }
            for c in codeset
        ]
        for order, codeset in s.REPLACEMENTS.items()
    }
    for p in json.loads((s.ROOT / "data/productos.json").read_text()):
        if p["codigo"] in s.TEREPIN:
            changes[str(p["orden"])] = [{"_titulo_chess": s.TEREPIN[p["codigo"]]}]
    changes["1205"] = [
        dict(
            codigo="430319",
            nombre="CHUPETÓN-CITO 8 × 35 g",
            desc_excel="CHUPETÓN-CITO 8 × 35 g",
        )
    ]
    dest = Path(dest)
    s.render(json.dumps(dict(precios=prices, ajustes=changes)).encode(), dest)
    check(extract(dest) == {k: money(x[k][8]) for k in codes}, "Diferencias en PDF")

    check(boxes(dest) == expected_boxes(x), "Bultos incorrectos")


def boxes(path):
    with fitz.open(path) as pdf:
        text = "\n".join(p.get_text() for p in pdf)
    return {
        k: (int(q), money(v.replace(".", "").replace(",", ".")))
        for k, q, v in re.findall(
            r"^(\d+) *\nCÓD\. *\nBulto (\d+) u · \$ *([\d.,]+)", text, re.M
        )
        if k in s.TEREPIN
    }


def expected_boxes(x):
    return {k: (x[k][2], money(x[k][6])) for k in s.TEREPIN}
