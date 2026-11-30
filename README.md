# Catálogo TUMALAC Distribuidora

Rediseño del catálogo comercial (85 páginas, 1.006 productos, sin precios).

**Resultado:** `output/Catalogo_TUMALAC_DD-MM-AA.pdf` (lleva la fecha en que se generó)
**Original (referencia):** [`original/Catalogo_TUMALAC_original.pdf`](original/Catalogo_TUMALAC_original.pdf)

## Estructura

| Carpeta / archivo | Contenido |
|---|---|
| `output/` | PDF final generado |
| `original/` | Catálogo original, sin tocar |
| `data/productos.json` | Los 1.006 productos: código, nombre, sección, imagen |
| `assets/logo/` | Logo (alta resolución, recortado y referencia) |
| `assets/fonts/` | Tipografía Inter (TTF) |
| `assets/products/` | Fotos tal como vienen del original |
| `assets/products_clean/` | Fotos limpias y recortadas (las que usa el PDF) |
| `src/` | Scripts para extraer, limpiar y generar |
| `docs/` | Registro de cambios, mejoras, marca, diseño |

## Documentación

- [`docs/CATALOGO_CON_PRECIOS.md`](docs/CATALOGO_CON_PRECIOS.md) — versión con precios: datos, diseño de la etiqueta, pendientes
- [`docs/HOJAS_CON_ESPACIO.md`](docs/HOJAS_CON_ESPACIO.md) — hojas con espacio libre y qué agregar
- [`docs/CAMBIOS.md`](docs/CAMBIOS.md) — qué se cambió y por qué (versión por versión)
- [`docs/DISENO.md`](docs/DISENO.md) — especificación visual (grilla, medidas, tipografía)
- [`docs/MARCA_Y_LOGO.md`](docs/MARCA_Y_LOGO.md) — logo, colores y reglas de uso
- [`docs/MEJORAS.md`](docs/MEJORAS.md) — pendientes y próximas mejoras
- [`docs/IMAGENES_A_REVISAR.md`](docs/IMAGENES_A_REVISAR.md) — fotos que vienen cortadas de origen

## Regenerar el catálogo

```bash
pip install reportlab pypdf pillow fonttools
python3 src/extraer_datos.py original/Catalogo_TUMALAC_original.pdf   # solo si se parte del PDF original
python3 src/limpiar_imagenes.py
python3 src/build_catalogo.py
```

## Versión con precios

```bash
python3 src/plantilla_precios.py            # crea/actualiza data/precios.csv (código;precio) con todos los códigos
# completar la columna precio_unitario (precio por UNIDAD, no por bulto; coma o punto decimal) y después:
python3 src/build_catalogo.py --con-precios   # -> output/Catalogo_TUMALAC_CON_PRECIOS_DD-MM-AA.pdf
```

Sin el flag `--con-precios` sale el catálogo sin precios. Los productos sin precio cargado quedan sin la línea de precio (el script avisa cuántos son).

Para corregir un nombre/código: editar `data/productos.json` y volver a correr `build_catalogo.py`.
