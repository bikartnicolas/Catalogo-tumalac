import hashlib, json, logging, os, sys, tempfile
from pathlib import Path
from catalogo import boxes, expected_boxes, check, extract, read, render, codes, money
from chess import export

FOLDER = "1owy2kXiaGUpZb9uiR30mIPZ4l1HICyiS"
INITIAL = {
    "id": "1mhc3ZR0MlVz5e-OnXyI1oqvcikSkM_md",
    "name": "Catalogo_TUMALAC_2026-12-16_1150.pdf",
    "md5Checksum": "3186d144ad28a533245856b123af4118",
    "size": "19691281",
}
FIELDS = "id,name,parents,mimeType,size,md5Checksum,trashed"


def save(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf8")
    tmp.replace(path)


def drive(root, setup):
    import win32crypt
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build

    token = root / "google.dpapi"
    scopes = ["https://www.googleapis.com/auth/drive"]
    if setup:
        from tkinter.filedialog import askopenfilename

        filename = askopenfilename(
            title="Elegí el JSON OAuth de Google para aplicación de escritorio",
            filetypes=[("Cliente OAuth", "*.json")],
        )
        check(filename, "Falta el cliente OAuth")
        flow = InstalledAppFlow.from_client_secrets_file(filename, scopes)
        cred = flow.run_local_server(
            port=0,
            host="127.0.0.1",
            prompt="consent",
            authorization_prompt_message="Autorizá Google en el navegador.",
            timeout_seconds=300,
        )
    else:
        cred = Credentials.from_authorized_user_info(
            json.loads(
                win32crypt.CryptUnprotectData(token.read_bytes(), None, None, None, 0)[
                    1
                ]
            ),
            scopes,
        )
        if not cred.valid:
            cred.refresh(Request())
    check(cred.refresh_token, "Google no entregó permiso renovable")
    token.write_bytes(
        win32crypt.CryptProtectData(
            cred.to_json().encode(), "Tumalac", None, None, None, 0
        )
    )
    return build("drive", "v3", credentials=cred, cache_discovery=False).files()


def verify(f, expected):
    m = f.get(fileId=expected["id"], fields=FIELDS).execute()
    check(
        m["parents"] == [FOLDER]
        and not m["trashed"]
        and m["mimeType"] == "application/pdf"
        and all(m[k] == expected[k] for k in INITIAL),
        "Drive no coincide con la entrega registrada",
    )
    return m


def publish(f, root, old, pdf):
    from googleapiclient.http import MediaFileUpload

    pending = root / "pendiente.json"
    target = dict(
        name=pdf.name,
        size=str(pdf.stat().st_size),
        md5Checksum=hashlib.md5(pdf.read_bytes()).hexdigest(),
    )
    target["id"] = f.generateIds(count=1, space="drive").execute()["ids"][0]
    save(pending, dict(old=old["id"], target=target))
    q = f"'{FOLDER}' in parents and trashed=false and name='{target['name']}'"
    found = f.list(q=q, fields="nextPageToken,files(" + FIELDS + ")").execute()
    check(
        not found.get("nextPageToken") and len(found["files"]) <= 1,
        "Duplicados en Drive",
    )
    if found["files"]:
        check(found["files"][0]["id"] == target["id"], "Otro PDF tiene ese nombre")
    else:
        check(
            target["name"] == pdf.name
            and target["md5Checksum"] == hashlib.md5(pdf.read_bytes()).hexdigest(),
            "Revisar pendiente antes de repetir carga",
        )
        f.create(
            body=dict(id=target["id"], name=pdf.name, parents=[FOLDER]),
            media_body=MediaFileUpload(str(pdf), mimetype="application/pdf"),
            fields="id",
        ).execute(num_retries=0)
    finish(f, root, old, target)


def finish(f, root, old, target):
    pending = root / "pendiente.json"
    check(target["id"] != old["id"], "ID repetido")
    verify(f, target)
    verify(f, old)
    save(root / "ultimo.json", target)
    pending.unlink()
    logging.info("Verificado https://drive.google.com/file/d/%s/view", target["id"])
    try:
        result = f.update(
            fileId=old["id"], body={"trashed": True}, fields="trashed"
        ).execute()
        check(result["trashed"], "Papelera pendiente")
    except Exception:
        logging.warning("Quedó el anterior en Drive %s", old["id"])


def run(root, setup):
    f = drive(root, setup)
    state = root / "ultimo.json"
    old = json.loads(state.read_text()) if state.exists() else INITIAL
    verify(f, old)
    pending = root / "pendiente.json"
    if pending.exists():
        job = json.loads(pending.read_text())
        target = job["target"]
        if target == old:
            pending.unlink()
        else:
            check(job["old"] == old["id"], "Revisar carga anterior")
            q = f"'{FOLDER}' in parents and trashed=false and name='{target['name']}'"
            result = f.list(q=q, fields="nextPageToken,files(" + FIELDS + ")").execute()
            check(
                not result.get("nextPageToken") and len(result["files"]) <= 1,
                "Carga ambigua",
            )
            if result["files"]:
                check(result["files"][0]["id"] == target["id"], "Conflicto de nombre")
                finish(f, root, old, target)
                old = target
            else:
                from googleapiclient.errors import HttpError

                try:
                    verify(f, target)
                except HttpError as exc:
                    if exc.resp.status != 404:
                        raise
                    pending.unlink()
                else:
                    raise ValueError("Revisar índice de Drive")
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        folder = Path(tmp)
        previous = folder / "anterior.pdf"
        previous.write_bytes(f.get_media(fileId=old["id"]).execute())
        check(
            hashlib.md5(previous.read_bytes()).hexdigest() == old["md5Checksum"],
            "Descarga alterada",
        )
        before = extract(previous)
        path, stamp = export(folder, root / "Chess", setup)
        x = read(path)
        after = {k: money(x[k][8]) for k in codes}
        changes = sum(before[k] != after[k] for k in codes & before.keys())
        logging.info(
            "Exportación %s. Precios modificados %d. Altas %s. Bajas %s.",
            stamp,
            changes,
            sorted(codes - before.keys()),
            sorted(before.keys() - codes),
        )
        index = root / "articulos.json"
        if index.exists():
            new = sorted(x.keys() - set(json.loads(index.read_text())) - codes)
            if new:
                logging.info("Para alta manual %s", new)
        if before != after or boxes(previous) != expected_boxes(x):
            pdf = folder / stamp.strftime("Catalogo_TUMALAC_%Y-%m-%d_%H%M.pdf")
            render(x, pdf)
            publish(f, root, old, pdf)
        else:
            logging.info("Sin cambios. Se conserva %s", old["name"])
        save(index, sorted(x))


if __name__ == "__main__":
    import msvcrt

    root = Path(os.environ["LOCALAPPDATA"]) / "TumalacLista1"
    root.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(message)s",
        handlers=[logging.FileHandler(root / "registro.log", encoding="utf8")]
        + ([logging.StreamHandler()] if sys.stderr else []),
    )
    for name in ["googleapiclient", "google_auth_oauthlib", "google", "urllib3"]:
        logging.getLogger(name).setLevel(logging.ERROR)
    with (root / "sincronizador.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            sys.exit("Ya hay una ejecución activa")
        try:
            run(root, "--instalar" in sys.argv)
        except Exception as exc:
            logging.error(
                "Proceso detenido. %s",
                str(exc) if type(exc) == ValueError else type(exc).__name__,
            )
            sys.exit(1)
