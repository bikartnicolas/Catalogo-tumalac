"""Navegación visible de Chess ERP. Solo se procesa una descarga por ejecución."""

import re, time, json
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
from playwright.sync_api import sync_playwright
from catalogo import check

BASE = "https://magio.chesserp.com/AR526/"
TZ = ZoneInfo("America/Argentina/Buenos_Aires")


def export(folder, profile, visible):
    cooldown = profile.parent / "espera.json"
    if cooldown.exists():
        item = json.loads(cooldown.read_text())
        check(time.time() >= item["until"], item["error"])
    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(
            str(profile),
            headless=not visible,
            accept_downloads=True,
            locale="es-AR",
            timezone_id=TZ.key,
            viewport={"width": 1440, "height": 900},
        )
        page = ctx.pages[0]
        errors = []

        def response(r):
            if r.status != 429 or not r.url.startswith(BASE) or errors:
                return
            from email.utils import parsedate_to_datetime

            wait = r.headers.get("retry-after", "ausente")
            until = time.time() + 3600
            try:
                until = (
                    time.time() + int(wait)
                    if wait.isdigit()
                    else parsedate_to_datetime(wait).timestamp()
                )
            except (TypeError, ValueError, OverflowError):
                pass
            msg = (
                "HTTP 429 " + r.url.split("?")[0].split("#")[0] + " Retry-After " + wait
            )
            errors.append(msg)
            cooldown.write_text(json.dumps(dict(until=until, error=msg)))

        ctx.on("response", response)

        def guard():
            if errors:
                raise ValueError(errors[0])
            check(page.url.startswith(BASE), "Chess redirigió fuera de AR526")

        def find(label, *locators, seconds=15):
            end = time.monotonic() + seconds
            while time.monotonic() < end:
                guard()
                for loc in locators:
                    loc = loc.filter(visible=True)
                    if loc.count() == 1:
                        return loc
                page.wait_for_timeout(250)
            raise ValueError("No se encontró una opción única para " + label)

        css = page.locator

        def txt(regex):
            return page.get_by_text(re.compile(regex, re.I))

        def hit(label, *locators):
            target = find(label, *locators)
            guard()
            target.click(timeout=5000)

        try:
            page.goto(BASE, wait_until="domcontentloaded", timeout=60000)
            end = time.monotonic() + (300 if visible else 45)
            while time.monotonic() < end:
                guard()
                if (
                    txt("^Actualizar$").is_visible()
                    and txt("Nueva versión de ChessERP").count()
                ):
                    txt("^Actualizar$").click()
                    page.wait_for_timeout(1500)
                body = css("body").inner_text()
                if "MAGIO OLAVARRIA" in body.upper() and "mmaradeo" in body.lower():
                    break
                if not visible and "INICIAR SESIÓN" in body.upper():
                    raise ValueError("Sesión vencida. Ejecutá Instalar.cmd de nuevo.")
                page.wait_for_timeout(500)
            else:
                raise ValueError(
                    "No se confirmó empresa y usuario. Revisá el inicio de sesión."
                )
            hit(
                "menú",
                css('[aria-label*="menú" i], [title="Menu" i], [title="Menú" i]'),
                css(".fa-bars, .k-i-menu, .fa-navicon"),
                txt("^menu$"),
            )
            if not txt("^Precios de venta$").first.is_visible():
                hit("Favoritos", txt("^Favoritos$"), css('[title="Favoritos" i]'))
            hit("Precios de venta", txt("^Precios de venta$"))
            page.wait_for_timeout(900)
            if len(ctx.pages) > 1:
                page = ctx.pages[-1]
                page.wait_for_load_state("domcontentloaded")
                css = page.locator
            find("Listado", txt("LISTADO DE PRECIOS DE VENTA"))
            hit(
                "Exportar lista de precios",
                css(
                    '[title*="exportar lista" i],[aria-label*="exportar lista" i],[mattooltip*="exportar lista" i],[ng-reflect-message*="exportar lista" i]'
                ),
                txt("^Exportar lista de precios$"),
            )

            def choose(label, pattern, field):
                rx = re.compile(pattern, re.I)
                for sel in css("select:visible").all():
                    if sel.locator("option").filter(has_text=rx).count() == 1:
                        guard()
                        sel.select_option(
                            label=sel.locator("option").filter(has_text=rx).inner_text()
                        )
                        return
                if not txt(pattern).first.is_visible():
                    hit(
                        label,
                        page.get_by_role("combobox", name=re.compile(field, re.I)),
                        css("label")
                        .filter(has_text=re.compile(field, re.I))
                        .locator("..")
                        .locator("[role=combobox],kendo-dropdownlist,mat-select"),
                    )
                hit(label, page.get_by_role("option", name=rx), txt(pattern))

            choose("Por columnas", r"^Por columnas$", "opci.n|formato|tipo")
            choose("Lista 1", r"^(?:0*1\s*[-:|–]?\s*)?LISTA GEN[EÉ]RICA$", "lista")
            find(
                "Por código",
                txt("^Por c[oó]digo$"),
                css("select:visible option:checked")
                .filter(has_text=re.compile("por c[oó]digo", re.I))
                .locator(".."),
            )
            btn = find(
                "Exportar",
                page.get_by_role("button", name=re.compile("^Exportar$", re.I)),
                txt("^Exportar$"),
            )
            guard()
            start = time.time()
            with page.expect_download(timeout=120000) as dl:
                btn.click(timeout=5000)
            guard()
            d = dl.value
            match = re.fullmatch(
                r"(\d{14})plantillaPreciosColumna\.xlsx", d.suggested_filename, re.I
            )
            check(match, "Nombre inesperado de la exportación")
            stamp = datetime.strptime(match[1], "%Y%m%d%H%M%S").replace(tzinfo=TZ)
            check(
                start - 300 <= stamp.timestamp() <= time.time() + 300,
                "Exportación fuera de hora",
            )
            path = folder / d.suggested_filename
            d.save_as(str(path))
            guard()
            return path, stamp
        finally:
            ctx.close()
            if errors:
                raise ValueError(errors[0])
