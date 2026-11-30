# Especificación de diseño v2

## Página
- A4 vertical (595,28 × 841,89 pt). Fondo blanco.
- **Marco (v2.16)**: rectángulo con esquinas chaflanadas a 45° (cateto 20 pt) a 14 pt del borde, trazo 4 pt: `#52BAAF` arriba/izquierda y `#313133` abajo/derecha (diagonales TR y BL partidas por la mitad). Filete interior 1 pt a 21,5 pt con los colores invertidos. Sin rombos.
- Margen de contenido: 34 pt.

## Cabecera
- Logo a la izquierda (alto 40 pt).
- "CATÁLOGO COMERCIAL" (Inter Bold 13) y "Productos sin precios" (Inter 8, gris) a la derecha.
- Banda de sección: alto 20 pt, fondo carbón, borde negro 0,9 pt, acento verde azulado a la izquierda, texto Inter SemiBold 8,5 blanco. Las secciones combinadas se separan con " · ".

## Grilla de productos
- 3 columnas × 4 filas = 12 por página; separación 9 pt.
- Tarjeta: fondo blanco, **borde negro 0,9 pt**, radio 6 pt.
- Imagen: 60 % del alto de la tarjeta, modo *contain* (centrada, sin deformar).
- Separador gris claro `#D9DCDD` 0,5 pt.
- Nombre: Inter SemiBold 7,6 / interlineado 9,2, centrado, máx. 3 líneas (si se pasa, termina en "…").
- Código: pastilla de borde verde azulado, texto Inter Medium 7 en `#2E8F85`. Si el código es "NUEVO INGRESO" se muestra tal cual.

## Pie
- Línea verde azulado 0,8 pt, texto Inter 7,5 gris, página `n / 85` Inter SemiBold 8.

## Portada
- Logo grande centrado, título Inter Bold 30, subtítulo en verde azulado oscuro, regla verde azulado, rubros, y caja de contacto con borde negro (mismo lenguaje que las tarjetas).

## Tipografía
- **Inter** (SIL OFL). Pesos usados: Regular, Medium, SemiBold, Bold. Archivos TTF en `assets/fonts/`.

## Placeholder de imagen
- Se usa cuando la foto viene cortada de origen: caja gris `#F3F5F5` con borde `#D9DCDD`, acento verde azulado y el texto "IMAGEN / NO DISPONIBLE" (Inter SemiBold 7,5, gris). Mantiene nombre y código.

## Requisito de uso: impresión en papel fotográfico
- El catálogo se imprime en físico, en papel fotográfico (dato de Nico). Aplica a todas las mejoras futuras.
- Consecuencias: (1) navegación impresa (índice, pestañas de letra), no marcadores digitales; (2) calidad de foto en impresión (las fotos de origen miden ~225 px: revisar nitidez a 300 ppp); (3) márgenes de seguridad y sangrado, y margen extra del lado del encuadernado; (4) texto mínimo legible (≥ 7 pt); (5) costo por hoja: una marca por hoja deja hojas casi vacías en papel caro; (6) un solo lado impreso, así que quitar una marca = sacar su hoja sin afectar otras.
- Datos a confirmar: tamaño de papel, encuadernado (carpeta, anillado, espiral) y quién imprime.

## Etiqueta de precio (solo versión con precios)

Pastilla carbón `#313133`, 14 pt de alto, bordes redondeados completos; importe en Inter Bold 10,2 pt blanco; `$` en Inter Bold 7,6 pt verde azulado `#52BAAF`; leyenda "x unidad" en Inter Medium 7,2 pt `#4A4E51` a la derecha. Va entre el nombre y la fila presentación/código. El panel de la foto pasa de 81 % a 69 % del alto de la tarjeta. Detalle y motivos en [`CATALOGO_CON_PRECIOS.md`](CATALOGO_CON_PRECIOS.md).
