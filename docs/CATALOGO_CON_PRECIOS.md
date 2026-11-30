# Catálogo con precios

Registro del trabajo de la versión con precios del catálogo TUMALAC (Noviembre 2026).
El catálogo **sin precios** sigue siendo el principal y no cambió; esta versión sale del mismo código y los mismos datos.

## Resultado

| Archivo | Qué es |
|---|---|
| `output/Catalogo_TUMALAC_DD-MM-AA.pdf` | Catálogo sin precios (el de siempre) |
| `output/Catalogo_TUMALAC_CON_PRECIOS_DD-MM-AA.pdf` | Mismo catálogo con el precio unitario en cada tarjeta |

Cada tipo borra solo su versión anterior; en `output/` queda un PDF de cada uno.

## Regla de negocio

**El precio es siempre el precio por unidad**, nunca el del bulto. El nombre del producto trae la presentación del bulto (ej. `20U X 140GR`), por eso la etiqueta aclara **"x unidad"** para que no se lea como precio del bulto.

## Cómo generarlo

```bash
python3 src/plantilla_precios.py              # crea/actualiza data/precios.csv con todos los códigos
# completar la columna precio_unitario en data/precios.csv
python3 src/build_catalogo.py --con-precios   # genera el PDF con precios
python3 src/build_catalogo.py                 # genera el PDF sin precios
```

Al terminar, el script con `--con-precios` informa cuántos precios cargó y cuántos productos quedaron sin precio.

## Datos: `data/precios.csv`

- Separador `;`, codificación UTF-8 (con BOM, abre bien en Excel).
- Columnas: `codigo ; precio_unitario ; descripcion`. La descripción es solo ayuda para completar; el script no la lee.
- El precio acepta coma o punto decimal (`1234,56` · `1234.56` · `1.234,56` · `$ 1234,56`).
- Un código sin precio (celda vacía) sale **sin etiqueta** en el PDF. No rompe nada.
- Un valor que no se pueda leer como número se ignora y el script lo avisa.
- `plantilla_precios.py` es seguro de repetir: conserva los precios ya cargados y agrega los códigos nuevos. Deja afuera los productos excluidos del catálogo y los códigos `NUEVO…` (todavía sin código de Chess).
- Hoy son **1.050 códigos** y el archivo está **vacío** (no se cargó ningún precio real). Origen previsto de los precios: Chess ERP (falta definir cómo se exportan).

## Diseño de la etiqueta de precio

Ver también `DISENO.md`.

- **Pastilla** gris carbón (`#313133`) con bordes totalmente redondeados, 14 pt de alto; el ancho se ajusta al importe.
- **Importe** en blanco, Inter Bold 10,2 pt. Contraste blanco sobre carbón ≈ 13:1.
- **`$`** en verde azulado de marca (`#52BAAF`), Inter Bold 7,6 pt, para que el importe sea lo primero que se lee.
- **`x unidad`** a la derecha de la pastilla, gris `#4A4E51`, Inter Medium 7,2 pt.
- Formato argentino: punto de miles y coma decimal, siempre dos decimales (`$ 12.345,67`).
- La etiqueta está entre el nombre y la línea de presentación/código; todo escala con el factor `k` en las tarjetas grandes (marcas con 1–2 productos y hojas de 2 columnas).
- Para dejar lugar, el panel de la foto se achica **12 %** del alto de la tarjeta (de 81 % a 69 %) solo en la versión con precios. La versión sin precios no se tocó.

Primera versión descartada: precio en texto verde azulado (`#2E8F85`) sin fondo. Se leía débil sobre blanco, de ahí el rediseño con pastilla.

## Cambios en el código

- `src/build_catalogo.py`: flag `--con-precios`; funciones `_cargar_precios()` y `_fmt_precio()`; bloque de la etiqueta en `tarjeta()`; nombre de salida y limpieza de versiones anteriores por tipo; resumen de precios al final.
- `src/plantilla_precios.py`: nuevo; genera/actualiza `data/precios.csv`.
- `data/precios.csv`: nuevo; plantilla con los 1.050 códigos.

## Pendientes

- Cargar los precios reales (¿exportando de Chess ERP? ver abajo).
- Si el dato de Chess viene **por bulto**: convertir a unitario dividiendo por las unidades que figuran en el nombre (`20U X 140GR` → 20). Los nombres sin ese dato se revisan a mano.
- Definir qué se agrega en las hojas con espacio libre: ver [`HOJAS_CON_ESPACIO.md`](HOJAS_CON_ESPACIO.md).
- Agregar fecha de vigencia de precios en la portada de la versión con precios (propuesto, no aplicado).
