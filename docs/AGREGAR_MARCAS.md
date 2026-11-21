# Cómo agregar marcas o productos

Regla: el catálogo se arma solo desde `data/productos.json`. Marcas en orden alfabético, productos dentro de cada marca de menor a mayor código, páginas calculadas automáticamente.

1. Agregar el producto a `data/productos.json` con los campos:
   `codigo`, `nombre`, `marca`, `imagen_limpia` (ruta a la foto), `img_ancho`, `img_alto`, `bordes_cortados` (lista vacía si la foto está completa).
2. Foto nueva: guardarla en `assets/products_clean/` (fondo blanco, producto completo, sin recortes).
3. Marca nueva: alcanza con poner el nombre en `marca`. La banda y el lugar en el orden alfabético se generan solos.
4. Regenerar: `python3 src/build_catalogo.py`.
5. Si se actualiza el Excel de precios: reemplazar `data/fuentes/plantillaPreciosCompleta.xlsx` y correr `python3 src/aplicar_marcas.py`.
6. Sin foto: el producto sale con el recuadro "IMAGEN NO DISPONIBLE".

## Quitar una marca (discontinuada)
- Agregar su nombre (como figura en `marca`) a `data/marcas_excluidas.json` y regenerar. Para volver a ponerla, sacarla de la lista.
- Si se prefiere editar el PDF ya generado, alcanza con borrar las hojas de la marca (el pie no tiene numeración, no se desordena nada).
