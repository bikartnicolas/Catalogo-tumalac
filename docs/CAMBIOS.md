# Registro de cambios

> **Regla del proyecto:** todo cambio (diseño, datos, imágenes, scripts) se anota acá y en el `.md` que corresponda (`DISENO.md`, `MARCA_Y_LOGO.md`, `MEJORAS.md`, `IMAGENES_A_REVISAR.md`).

## ✅ PORTADA CERRADA — v2.16 (Noviembre 2026)

El cliente aprobó la portada y el marco de página. Versión vigente: **v2.16**.
- Portada: logo 470 pt, título, frase, línea verde azulada, contacto en 4 columnas (Administración · E-mail · Instagram · Dirección).
- Marco: chaflanado y bicolor (ver `DISENO.md`).
- Pendientes del proyecto: páginas interiores; fotos cortadas (`IMAGENES_A_REVISAR.md`).

## v2.16 — Noviembre 2026 (marco chaflanado y bicolor)

**Pedido:** aplicar opciones 1 y 2 de la propuesta de bordes.

**Hecho**
1. **Esquinas en chaflán:** las 4 esquinas del marco se cortan a 45° (cateto 20 pt), como las facetas del logo. Reemplazan las esquinas redondeadas. El filete interior sigue la misma forma (cateto 15,6 pt).
2. **Marco bicolor:** línea exterior de 4 pt verde azulado en lados izquierdo y superior, carbón en derecho e inferior. Las diagonales de las esquinas superior-derecha e inferior-izquierda se parten por la mitad (mitad de cada color).
3. **Filete interior de 1 pt con colores invertidos** (carbón arriba/izquierda, verde azulado abajo/derecha).
4. Se quitaron los rombos de esquina (ya no hacen falta). Función `marco()` reescrita en `src/build_catalogo.py` (`_chaflan`, `_marco_bicolor`).
- Aplica a las 85 páginas. Capturas: `docs/capturas/portada_v2.16.png`, `docs/capturas/pagina2_v2.16.png`.

## v2.15 — Noviembre 2026 (bordes un poco más finos)

**Pedido:** bordes un poco más finos (v2.9 los había engrosado).

**Hecho**
- Línea verde azulado: 6 pt → **4 pt**.
- Filete carbón: 1,3 pt → **1 pt**, a 7,5 pt de la línea verde azulado.
- Rombos de esquina: media diagonal 10,5 → **8,5 pt**; núcleo 4,2 → 3,5 pt.
- Aplica a las 85 páginas. Capturas: `docs/capturas/portada_v2.15.png`, `docs/capturas/pagina2_v2.15.png`.

## v2.14 — Noviembre 2026 (contacto: Administración + pie con Instagram)

**Contexto:** los WhatsApp 2284 716374 y 2284 740640 son de la administración. El catálogo lo usa la vendedora para mostrar productos en persona; no se deja al cliente.

**Hecho**
- Portada: rótulo de la columna de WhatsApp "WHATSAPP" → **"ADMINISTRACIÓN"**.
- Pie de las 84 páginas interiores: "WhatsApp 2284 716374" → **"Instagram @tumalacdistribuidora"**.
- No se agregó número ni nombre de la vendedora.
- Capturas: `docs/capturas/portada_v2.14.png`, `docs/capturas/pagina2_v2.14.png`.

## v2.13 — Noviembre 2026 (vuelta a la composición v2.11)

**Feedback:** el cliente prefiere la versión v2.11 de la portada.

**Hecho**
- Se revirtió v2.12 (rebalanceo vertical y rombo separador). La portada vuelve a: logo 470 pt, línea verde azulada separadora, contacto anclado abajo con letras grandes.
- `src/build_catalogo.py` restaurado al estado de v2.11.
- Mejoras 3, 4 y 5 de la propuesta (fondo gris en contacto, etiqueta de edición, subtítulo en dos pesos) quedan **sin aplicar**; ver `MEJORAS.md`.
- **Versión vigente de portada: v2.11 / v2.13.** Captura: `docs/capturas/portada_v2.13.png`.

## v2.12 — Noviembre 2026 (rebalanceo de portada + rombo separador) — REVERTIDA en v2.13

**Pedido:** aplicar mejoras 1 y 2 de la propuesta.

**Hecho**
1. **Rebalanceo vertical:** el bloque logo + título + contacto se subió y se distribuyó de forma pareja (margen superior ≈ inferior, ~ 180 pt cada uno). El contacto ya no queda pegado al borde inferior; se eliminó el hueco entre título y contacto. Logo 470 → 490 pt de ancho.
2. **Rombo separador:** la línea verde azulada bajo la frase se reemplazó por rombo carbón con núcleo verde azulado, con una línea fina a cada lado (mismo motivo que las esquinas del marco). Nueva función `rombo()` en `src/build_catalogo.py`.
- Captura: `docs/capturas/portada_v2.12.png`.

## v2.11 — Noviembre 2026 (sin marca de agua, contacto más grande)

**Pedido:** quitar la marca de agua; aumentar el tamaño de las letras de contacto.

**Hecho**
- Marca de agua eliminada (código y archivo `isotipo_marca_agua.png` borrados). Portada vuelve a v2.9 + contacto ampliado. La prueba v2.10 queda registrada abajo.
- Contacto: números de WhatsApp 10,5 → **14 pt**; e-mail, Instagram y dirección 9,5 → **11,5 pt** (e-mail e Instagram se ajustan solos para entrar en una línea, ≈ 10,8 pt); rótulos 7 → **8,5 pt**; "CONTACTO" 8,5 → **10 pt**; íconos 12 → 14 pt de radio.
- Franja de contacto ensanchada (margen lateral 62 → 48 pt) para dar aire a las columnas.
- Captura: `docs/capturas/portada_v2.11.png`.

## v2.10 — Noviembre 2026 (prueba: marca de agua en portada)

**Pedido:** aplicar la opción 2 (faceta del logo como marca de agua) para evaluar.

**Hecho**
- Nuevo archivo `assets/logo/isotipo_marca_agua.png`: isotipo del logo (sin texto) con opacidad 11 %, conserva colores de marca.
- Portada: isotipo ampliado (400 pt), abajo a la derecha, recortado por el marco, detrás del contacto.
- Se probó primero detrás del logo/título (470 pt) y se descartó: competía con el logo.
- Es una **prueba**; se revierte quitando el bloque "marca de agua" de `portada()` en `src/build_catalogo.py`.
- Captura: `docs/capturas/portada_v2.10.png`.

## v2.9 — Noviembre 2026 (bordes más gruesos)

**Pedido:** bordes más gruesos.

**Hecho**
- Línea verde azulado del marco: 2,6 pt → **6 pt**.
- Filete carbón interior: 0,6 pt → **1,3 pt**, a 9 pt de la línea verde azulado.
- Rombos de esquina agrandados (media diagonal 7,5 → 10,5 pt; núcleo 3 → 4,2 pt).
- Aplica a las 85 páginas.
- Capturas: `docs/capturas/portada_v2.9.png`, `docs/capturas/pagina2_v2.9.png`.

## v2.8 — Noviembre 2026 (nuevo borde de hoja y contacto)

**Pedido:** mejorar el diseño de los bordes de la hoja; rediseñar los contactos.

**Hecho — borde (todas las páginas)**
- Marco anterior (banda gruesa + esquinas carbón) reemplazado por: línea verde azulado redondeada de 2,6 pt + filete carbón de 0,6 pt a 6 pt de distancia.
- Rombos en las 4 esquinas (carbón con núcleo verde azulado): eco de las facetas del logo.
- Más liviano: gana espacio visual para las tarjetas.
- Se probaron triángulos de esquina bicolor y se descartaron (aspecto tosco).

**Hecho — contacto (portada)**
- Caja con borde negro reemplazada por una franja limpia de 4 columnas, sin recuadro: WhatsApp (2 números) · E-mail · Instagram · Dirección.
- Cada columna: ícono circular verde azulado, rótulo en mayúsculas y datos centrados; separadores verticales grises finos.
- Encabezado "CONTACTO" centrado entre dos líneas finas.
- E-mail e Instagram en una sola línea (ajuste automático de tamaño).
- Dirección abreviada en la franja: "Av. Pellegrini 4900 · Olavarría, Bs. As. · Argentina".
- Capturas: `docs/capturas/portada_v2.8.png`, `docs/capturas/pagina2_v2.8.png`.

## v2.7 — Noviembre 2026 (contacto rediseñado)

**Pedido:** quitar "Nuestros rubros"; agregar 2.º WhatsApp y mail; mejorar el diseño del contacto; quitar "Comprando por cantidad, hacemos el mejor precio".

**Hecho**
- Eliminada la sección "NUESTROS RUBROS" (pastillas) de la portada.
- Eliminada la frase "Comprando por cantidad, hacemos el mejor precio." de la portada.
- Contacto nuevo: caja fina con borde negro y rótulo "CONTACTO", 2 columnas con íconos y rótulos:
  - WhatsApp **2284 716374** · WhatsApp **2284 740640**
  - E-mail **admtumalac@gmail.com** · Instagram **@tumalacdistribuidora**
  - Dirección: Av. Pellegrini 4900 · Olavarría, Buenos Aires, Argentina
- Logo y título bajados para equilibrar el espacio libre.
- Número 2 anotado como "2284 740640" (el cliente lo envió como "(2284)740640").
- Captura: `docs/capturas/portada_v2.7.png`.

## v2.6 — Noviembre 2026 (portada centrada en el logo)

**Feedback:** se prefiere la versión v2.4 (logo + rubros); quitar "Distribución regional"; contacto más sutil; lo más importante es el logo.

**Hecho**
- Vuelve la estructura v2.4 (logo arriba, título, rubros en pastillas). Se descarta el estilo de franjas de v2.5.
- Logo agrandado (470 pt de ancho): elemento principal de la portada.
- Se eliminó "Distribución regional" (ahora: "Venta mayorista y minorista").
- Contacto sutil: se quitó el panel oscuro "HACÉ TU PEDIDO". Quedan 2 líneas pequeñas (8,5 pt) con íconos: WhatsApp 2284 716374 · Instagram @tumalacdistribuidora / Av. Pellegrini 4900, Olavarría, Buenos Aires, Argentina.
- Frase comercial reducida bajo los rubros: "Comprando por cantidad, hacemos el mejor precio."
- Captura: `docs/capturas/portada_v2.6.png`.

## v2.5 — Noviembre 2026 (portada minimalista)

**Feedback:** la portada v2.3/v2.4 no gustó; debe ser más minimalista. Referencia enviada por el cliente: portada de otra empresa con franjas diagonales redondeadas en esquinas, título enorme y año en color con sombra.

**Hecho**
- Se adoptó el **estilo** de la referencia (no su marca, colores ni textos): franjas diagonales redondeadas en esquina superior izquierda e inferior derecha, en carbón y verde azulado del logo.
- Título "CATÁLOGO" gigante (Inter Bold) y "2026" en verde azulado con sombra suave.
- Frases: "Todo para tu negocio, en un solo lugar" · "Venta mayorista y minorista · Distribución regional".
- Se eliminó el panel oscuro de contacto y las pastillas de rubros. Contacto en 3 líneas pequeñas abajo a la izquierda (WhatsApp, dirección, Instagram).
- Logo arriba a la derecha. Se mantiene el marco de página con los colores del logo.
- No se copió la frase "Más de 15 años…" de la referencia (dato no verificado de TUMALAC).
- Captura: `docs/capturas/portada_v2.5.png`.

## v2.4 — Noviembre 2026 (Instagram en portada)

**Dato recibido:** Instagram de la empresa: https://www.instagram.com/tumalacdistribuidora/

**Hecho**
- Fila nueva en el bloque de contacto: ícono Instagram + `@tumalacdistribuidora` ("SEGUINOS EN INSTAGRAM").
- Bloque de contacto ahora con 3 filas: WhatsApp · Dirección · Instagram.
- Captura: `docs/capturas/portada_v2.4.png`.

## v2.3 — Noviembre 2026 (rediseño de portada)

**Pedido:** resaltar contacto y dirección, modificar frases.

**Hecho**
- Bloque de contacto destacado: panel carbón con cabecera verde azulada "HACÉ TU PEDIDO".
- WhatsApp **2284 716374** en tamaño grande (32 pt) con ícono.
- Dirección **Av. Pellegrini 4900, Olavarría, Buenos Aires, Argentina** con ícono de ubicación.
- Frases nuevas: "Todo para tu negocio, en un solo lugar" · "Venta mayorista y minorista · Distribución regional" · "Comprando por cantidad, hacemos el mejor precio." · "Edición Noviembre 2026".
- Rubros en pastillas con borde negro (17 rubros) bajo el rótulo "NUESTROS RUBROS".
- Logo más grande (400 pt) y con transparencia real (sin caja gris).
- Captura: `docs/capturas/portada_v2.3.png`.

**Regla:** cada mejora se entrega con captura (carpeta `docs/capturas/`).

## v2.2 — Noviembre 2026 (placeholder para fotos cortadas)

**Decisión del cliente:** reemplazar por un placeholder las fotos cortadas hasta tener una foto completa.

**Hecho**
- `src/build_catalogo.py`: las fotos marcadas como cortadas se dibujan como tarjeta neutra "IMAGEN NO DISPONIBLE" (gris claro + acento verde azulado); nombre y código se mantienen.
- Por defecto se aplica al **grupo A** (cortadas a los costados: 267 productos). Con `python3 src/build_catalogo.py --incluir-b` se extiende al grupo B (borde inferior/superior, hasta 835 en total).
- PDF regenerado (≈ 11,8 MB).

**Limitaciones conocidas (honestas)**
- La detección es automática y **no es perfecta**: hay falsos positivos (ej. quesos redondos completos como Pategrás quedaron con placeholder) y falsos negativos (potes cortados por abajo, ej. untables Manfrey, siguen mostrando la foto).
- Se aplicó solo el grupo A porque el grupo B (568 + 181 con borde inferior) incluye muchos productos completos con encuadre ajustado; aplicarlo dejaría ~83 % del catálogo sin foto.
- Para garantizar "ninguna imagen cortada" hace falta una revisión manual (lista curada de códigos) o fotos nuevas. Ver `MEJORAS.md`.

## v2.1 — Noviembre 2026 (ronda de feedback)

**Feedback recibido del cliente**
- "El catálogo original está horrible: imágenes cortadas y desproporcionadas, tipografía horrible."
- "Todos los cambios deben estar registrados en archivos md."
- "No debe haber ninguna imagen cortada."

**Hecho**
- Se registraron en `.md` todos los cambios (este archivo + `DISENO.md`, `MARCA_Y_LOGO.md`, `MEJORAS.md`) y se agregó la regla de registro de arriba.
- Se mejoró la detección de fotos cortadas en `src/limpiar_imagenes.py`: ahora analiza los 4 bordes (tramo continuo de contenido) y guarda `bordes_cortados` en `data/productos.json`.
- `docs/IMAGENES_A_REVISAR.md` se regeneró en dos grupos: (A) cortadas a los costados, prioridad alta; (B) borde inferior/superior, a revisar.
- Se reconoció una limitación: las fotos vienen truncadas **en el PDF original**; el contenido faltante no se puede recuperar, solo reemplazar por fotos completas. Pendiente de definición con el cliente (ver `MEJORAS.md`).
- Hallazgo: al menos una foto (pinza/cortapizza) viene con fondo negro; está en la lista de revisión.


## v2.0 — Noviembre 2026 (rediseño completo)

### Pedido original
1. Fondo **blanco**.
2. Recuadros de producto con **líneas negras**.
3. **Marco en los bordes** de cada hoja con los **colores del logo**.
4. Archivos `.md` para registrar cambios, mejoras y logo.

### Problemas detectados en la v1
- Fondo turquesa con ondas: competía con las fotos y ensuciaba la lectura.
- Imágenes **deformadas / recortadas**: cada foto se estiraba a una caja fija y traía líneas basura en el borde superior.
- Tipografía por defecto (DejaVu Sans negrita): pesada, genérica y poco legible en nombres largos.
- Logo dentro de un bloque blanco que "cortaba" el fondo en la cabecera.
- Tarjetas con borde casi invisible y código del producto en celeste, de bajo contraste.

### Cambios aplicados
| Pedido / problema | Cambio en v2 |
|---|---|
| Fondo blanco | Todas las páginas (portada incluida) en blanco puro. Se eliminó la imagen de fondo. |
| Recuadros negros | Tarjeta de producto con borde negro de 0,9 pt, esquinas redondeadas (6 pt), fondo blanco. |
| Marco con colores del logo | Banda verde azulado `#52BAAF` (5 pt) + filete interior carbón `#313133` + esquinas en carbón. En todas las páginas. |
| Imágenes cortadas/desproporcionadas | Limpieza de franja basura, recorte de márgenes blancos y ajuste **"contain"**: se centran respetando la proporción real, sin estirar. |
| Tipografía | Se reemplazó por **Inter** (Regular / Medium / SemiBold / Bold). Nombres centrados, máx. 3 líneas. |
| Logo | Versión de alta resolución, fondo blanco puro, sin caja; tamaño mayor en portada. |
| Código de producto | Pastilla con borde verde azulado y texto más oscuro (mejor contraste). |
| Banda de sección | Barra carbón con acento verde azulado y texto blanco. |
| Pie | Línea verde azulado, contacto WhatsApp y numeración `n / 85`. |

### Lo que NO cambió
- Cantidad de páginas (85) y numeración: coincide con el original.
- Orden de los productos, códigos y nombres (idénticos al original).
- Textos de portada y el aviso "Productos sin precios".

### Datos
- 1.006 productos extraídos del PDF original a `data/productos.json`.
- Nombres cortados en el original se mantienen tal cual (ej. cód. 428963 "…(12U X"): corregir en el JSON.

### Herramientas
- Generador en Python (`reportlab`); todo reproducible desde `src/`.

## v2.17 — Páginas interiores (mejoras 1, 2, 3 y 6)
1. Imagen más grande: zona de imagen 60 % → 64 % del alto de la tarjeta.
2. Nombre en negrita; la presentación (desde "X" o el primer número) va en gris, en línea aparte.
3. Código discreto: gris, 6,8 pt, esquina inferior derecha (se quitó la pastilla).
6. Pie: se quitó "Consultar disponibilidad". Queda TUMALAC DISTRIBUIDORA · Instagram + número de página.
- Captura: `docs/capturas/pagina2_v2.17.png`.
- Limitación: la marca no se separa en negrita (no hay campo de marca en los datos; la marca viene dentro de la presentación).

## v2.18 — Marca por producto (Excel del cliente)
- Fuente: `data/fuentes/plantillaPreciosCompleta.xlsx` (código, descripción, marca). Script: `src/aplicar_marcas.py` (cruza por código y agrega `marca` a `data/productos.json`).
- Cobertura: 979 de 1006 productos. Sin marca: 27 (códigos "NUEVO INGRESO" y códigos que no están en el Excel).
- Tarjeta: nombre en negrita · presentación en gris · **marca en negrita verde azulado** · código gris abajo a la derecha. Si la marca está al final del nombre, se quita de ahí para no repetirla.
- Captura: `docs/capturas/pagina2_v2.18.png`.
- Pendiente: el Excel trae descripciones algo distintas y más completas (ej. nombres truncados). No se reemplazaron; falta decisión.
- Observación: algunas marcas del Excel parecen dudosas (ej. cód. 142 QUESO CREMOSO CREMAC → marca "SOBRERO"). Revisar en el Excel.

## v2.19 — Se quita la cantidad por bulto
- Pedido de Nico: "(24U X 180GR)" → la cantidad del bulto no hace falta.
- Regla: `(NU X contenido)` se muestra solo como `contenido` (ej. 180GR, 290GR). Aplica a 564 productos.
- No se toca: "X 108U", "X 500GR", "X 8K" (sin paréntesis; no son cantidad de bulto por regla).
- Captura: `docs/capturas/pagina2_v2.19.png`.

## v2.20 — Catálogo dividido por marca
- Pedido de Nico: dividir las hojas por marca. Opciones elegidas: banda por marca con hojas corridas, orden alfabético.
- Cada marca tiene su banda carbón con el nombre. Las marcas chicas se acomodan una tras otra en la misma hoja; una banda nunca queda sola (necesita al menos 1–2 filas debajo). Si la marca sigue en otra hoja, la banda dice "· continuación".
- Productos sin marca (27): al final, bajo "OTROS PRODUCTOS".
- La cabecera ya no lleva banda de rubro. La línea de marca se quitó de la tarjeta (la da la banda).
- Páginas: 85 → 120. La numeración ya no coincide con el catálogo original.
- Duplicados: 16 códigos se repetían en el catálogo original (ej. 430018–430023, 430031); con mismo código y nombre se muestra uno solo. Código 427570 aparece con dos nombres distintos en el original: se mantienen ambos, revisar.
- Limitación: quedan huecos al pie de algunas hojas (la siguiente marca no entra). Se puede compactar con tarjetas más bajas o mezclando marcas en una fila.
- Capturas: `docs/capturas/marcas_v2.20_paginas2-6.png`.

## v2.21 — Compactación, orden por código y tipografía
1. Compactación: las puntas de marca (1–2 productos) comparten fila con la marca siguiente; cada marca tiene su banda sobre sus columnas. Páginas: 120 → 104.
2. Orden: dentro de cada marca, de menor a mayor código ("NUEVO INGRESO" al final).
3. Imagen protagonista: zona de imagen 64 % → 67 % del alto de la tarjeta; se quitó el separador.
4. Tipografía: nombre Inter Bold 8,6 pt (hasta 2 líneas); presentación Inter 7,8 pt gris; código 6,8 pt gris.
5. Estructura pensada para agregar marcas: ver `docs/AGREGAR_MARCAS.md`.
6. Captura: `docs/capturas/compacto_v2.21_paginas2-4.png`.
- Revisión de fotos: ver `docs/IMAGENES_A_REVISAR.md` (hallazgo: la mayoría de las fotos del original vienen cortadas de origen).

## v2.22 — Una marca por hoja + marca discontinuada
- Pedido de Nico: una marca por hoja, para poder quitar una marca borrando solo sus hojas.
- Cada marca arranca en hoja propia. Si no entra (más de 12 productos), sigue en la hoja siguiente con "· continuación". Páginas: 104 → 194.
- El pie ya no lleva número de página (al quitar una hoja se corrompería la numeración); ahora muestra el nombre de la marca de esa hoja.
- Marca quitada: **BOLICROK** (24 productos, escrita también "BOLICROCK" en algunos nombres). Se excluye con `data/marcas_excluidas.json` (lista de marcas); para quitar o volver a poner una marca se edita esa lista y se regenera. Páginas actuales: 191.
- Limitación: las marcas de 1–3 productos dejan la hoja casi vacía.
- Captura: `docs/capturas/una_marca_por_hoja_v2.22.png`.

## v2.23 — Tarjeta de producto rediseñada
- Panel de imagen arriba (67 % del alto), texto alineado a la izquierda, pie con línea fina y código ("CÓD. 730" con el número en negrita).
- Borde negro fino (0,8 pt), esquinas suaves (5 pt), pequeño acento verde azulado entre imagen y nombre.
- Placeholder nuevo: ícono de foto gris claro + "IMAGEN NO DISPONIBLE" (sin recuadro interior).
- Fondo del panel blanco, para que las fotos con fondo blanco no marquen un rectángulo.
- Captura: `docs/capturas/tarjetas_v2.23_pagina8.png`.

## v2.24 — Etiqueta (encabezado) de marca rediseñada
- Reemplaza la barra carbón por un encabezado limpio: acento vertical verde azulado, **nombre de la marca en Inter Bold 16 pt** (carbón), cantidad de productos a la derecha en gris, línea carbón fina debajo.
- Hojas siguientes de la misma marca: etiqueta verde azulada "CONTINUACIÓN" junto al nombre.
- Encabezado más bajo (24 pt) y área útil +4 pt: **entran 4 filas por hoja** (antes se estaban armando hojas de 3 filas). Páginas: 191 → 169.
- Captura: `docs/capturas/etiquetas_marca_v2.24.png`.

## v2.25 — Logo vectorial (nitidez)
- Consulta de Nico: ¿el logo se ve borroso? Sí, levemente: la fuente es un PNG de 1536×1024 con bordes suaves (no hay archivo mejor en el catálogo original) y el recorte por canal alfa dejaba un halo.
- Solución: logo **vectorizado** (2 colores: carbón y verde azulado) con `src/vectorizar_logo.py` → `assets/logo/logo_vector.json`. Se dibuja como trazos en el PDF: nítido a cualquier zoom o impresión.
- Se usa en la portada y en la cabecera de todas las hojas. Los PNG originales quedan como respaldo.
- Limitación: el vector sale del PNG; si algún borde de la letra tiene una pequeña irregularidad, viene del original. Lo ideal es pedir el logo en vector (.ai/.svg/.pdf) al diseñador y reemplazarlo.
- Capturas: `docs/capturas/portada_v2.25_logo_vectorial.png`, `docs/capturas/cabecera_v2.25_logo_vectorial.png`.

## v2.26 — Cabecera sin "Productos sin precios"
- Pedido de Nico: se quita la leyenda "Productos sin precios" de la esquina superior derecha. Queda solo "CATÁLOGO COMERCIAL".
- Captura: `docs/capturas/cabecera_v2.26.png`.

## v2.27 — Recuadros: mejoras 1, 2 y 5
1. Marcas con 1–2 productos: tarjetas grandes (×1,4), centradas en la hoja. Tope ×1,4 porque las fotos de origen miden ~225 px de ancho: agrandar más las deja borrosas.
2. Foto más protagonista: panel de imagen 67 % → 71 % (74 % en tarjeta grande). Nombre 8,4 pt (2 líneas máx.), presentación debajo, pie con código.
5. Producto "NUEVO INGRESO": cinta verde azulada "NUEVO" sobre la foto (sin texto de código en el pie).
- Se corrigió un error: la variable de escala se pisaba con la del parseo del nombre (texto gigante en algunas tarjetas).
- Capturas: `docs/capturas/tarjetas_v2.27.png`, `docs/capturas/tarjetas_v2.27_nuevo.png`.

## v2.28 — Monograma de marca en lugar de "IMAGEN NO DISPONIBLE"
- Producto sin foto (o con foto cortada): círculo verde azulado suave con la **inicial de la marca**, nombre de la marca debajo y logo Tumalac tenue abajo.
- Se quitaron el ícono de foto y el texto "IMAGEN NO DISPONIBLE".
- Al llegar la foto completa de un producto, el monograma se reemplaza solo (según `bordes_cortados` / `imagen_limpia`).
- Captura: `docs/capturas/monograma_v2.28.png`.

## v2.29 — Tarjetas sin recuadro
- Pedido de Nico: quitar los recuadros de los productos. Se quita el borde negro de la tarjeta; quedan foto, línea fina, nombre, presentación y código.
- Nota: el pedido original pedía recuadros con línea negra. Se revierte poniendo `RECUADRO = True` en `src/build_catalogo.py`.
- Captura: `docs/capturas/sin_recuadro_v2.29.png`.

## v2.30 — Más espacio para la foto, texto compacto
- Panel de foto 71 % → 77 % del alto de la tarjeta (78 % en tarjetas grandes).
- Texto compacto: nombre (hasta 2 líneas, 8,2 pt) pegado a la foto; una sola línea inferior con la presentación a la izquierda (gris) y el **código Chess a la derecha** ("CÓD. 730", número en negrita). Se quitó la línea separadora y la línea extra de presentación.
- Presentaciones largas (≈9 de 1006) reducen la letra hasta 5,4 pt para entrar en la línea.
- Captura: `docs/capturas/foto_mayor_v2.30.png`.

## v2.31 — Bloque de texto más bajo
- Panel de foto 77 % → 81 % del alto (80 % en tarjetas grandes); el texto ocupa menos altura.
- Nombre en una línea cuando entra (8,2 → 7,2 pt); si no entra, dos líneas de 7,4 pt con interlineado ajustado. Línea inferior (presentación + código) más baja.
- Captura: `docs/capturas/foto_mayor_v2.31.png`.

## v2.32 — Preparación para impresión en papel fotográfico (mejoras 3, 4 y 5; la 2 quitada)
3. Fotos a 300 ppp: cada foto se remuestrea a 300 ppp (LANCZOS + enfoque suave) en `assets/products_print/` (se regenera sola, no se sube a git). Evita el pixelado; **no recupera detalle**. Informe de nitidez real en `docs/CALIDAD_FOTOS.md`: mediana 141 ppi; 61 fotos < 100 ppi, 371 entre 100 y 150.
4. Márgenes de seguridad: marco a 22 pt (7,8 mm) del borde (antes 14 pt); margen de contenido 42 pt. 4 filas por hoja siguen entrando (tarjetas algo más bajas). Pie y cabecera reubicados.
5. Texto mínimo 7 pt: código, cinta NUEVO y presentación (las largas pasan a línea propia en vez de achicarse).
- Pestañas de letra (mejora 2): se implementaron y se **quitaron a pedido de Nico** (`PESTANIAS = False`).
- Archivo de salida más pesado (~64 MB) por la resolución de impresión.
- Pendiente de confirmar: tamaño de papel, encuadernado (margen extra del lado del anillado) y quién imprime.
- Captura: `docs/capturas/impresion_v2.32.png`.

## v2.33 — Pie con contacto, aire, contraportada y carpeta de fotos nuevas
1. Pie con contacto: íconos verde azulados con WhatsApp de administración (2284 716374), mail e Instagram a la izquierda; dirección (Av. Pellegrini 4900 · Olavarría) a la derecha. Texto 8 pt.
2. Más aire entre la última fila y el pie (pie a 64 pt, contenido desde 84 pt). Tarjetas ~3 pt más bajas.
3. El nombre de la marca ya no se repite en el pie (lo reemplaza la dirección).
4. **Contraportada** (última hoja): logo, "GRACIAS POR ELEGIRNOS" y la franja de contacto de la portada. Sin numeración. Páginas: 170.
- Fotos nuevas: se agregó la carpeta `assets/fotos_nuevas/` (guardar `CÓDIGO.jpg`; reemplaza solo al monograma o a la foto cortada, con recorte automático). Las fotos del catálogo original que no están cortadas siguen activas (`FOTOS_ORIGINALES = True`). Prioridades: `docs/FOTOS_FALTANTES.md`.
- Quedaron sin aplicar: línea entre filas (5) y contacto de la vendedora (6).

## v2.34 — Contraportada quitada
- Pedido de Nico: se quita la hoja final de contacto. Queda desactivada (`CONTRAPORTADA = False`) por si se quiere volver a activar. Páginas: 169. El pie de cada hoja mantiene el contacto.

## v2.35 — Descripción del sistema (sin la marca)
- Pedido de Nico: colocar la descripción que trae el sistema, p.ej. "TOMATE LATA X 8K CAYFAR" → "TOMATE LATA X 8K" (se quita **solo la marca**; el resto queda tal cual).
- Fuente: columna Descripción del Excel de Chess (`data/fuentes/plantillaPreciosCompleta.xlsx`, campo `desc_excel` en `data/productos.json`, cargado por `src/aplicar_marcas.py`). Sin Excel: descripción del catálogo viejo. `src/descripcion.py` quita la marca del final (la propia del producto y, si el Excel trae otra marca al final, cualquier marca conocida).
- Sin cambios de texto: mayúsculas, abreviaturas ("LIMP", "COND") y unidades ("(24U X 180GR)", "X 8K") quedan como en el sistema. Se probó antes una versión con mayúscula inicial y abreviaturas expandidas y se descartó por pedido.
- Las descripciones ocupan hasta 2 líneas; el código Chess queda abajo a la derecha. Ya no hay línea de presentación.
- Captura: `docs/capturas/descripcion_v2.35.png`.

## v2.36 — Fotos oficiales Manfrey (37/37)
- Pedido de Nico: buscar en la web las fotos de los productos, empezando por una marca de prueba. Fuente indicada: www.manfrey.com.ar (primero se probó con supermercados, pero traían diseños viejos).
- Se bajaron las 37 fotos de Manfrey desde las páginas de categoría del sitio oficial (diseño vigente, con octógonos), 1080–2000 px, PNG con fondo transparente pasado a blanco → `assets/fotos_nuevas/CÓDIGO.jpg`.
- Los archivos del sitio están nombrados con el código Manfrey, que coincide con Chess salvo: 428731→10713 (untable azul), 428235→11101 (rallado 40 g), 60213→60219 / 60214→60220 (Yofrey), 428276→60417 (trozos durazno), 428284→60106 (granola), 427246→40105 (DDL 3 kg clásico).
- Productos sin foto: 982 → 945. Captura: `docs/capturas/manfrey_v2.36.png`.

## v2.37 — Fotos oficiales La Porteña (36/74)
- Fuente: www.industrialaportena.com.ar (catálogo completo: 787 productos, recorrido por subcategoría). Emparejado por nombre, revisado a mano.
- Se cargaron **36** fotos con resolución suficiente (≥ 250 px útiles tras recortar el blanco) → `assets/fotos_nuevas/CÓDIGO.jpg`.
- **29** coinciden pero el sitio solo las tiene muy chicas (46–246 px): no se cargaron, quedan con monograma hasta decidir (ver lista en la conversación / `FOTOS_FALTANTES.md`).
- Sin equivalente seguro en el sitio (no se cargaron): budinera (sin medida), manguera 15 m (sin diámetro), cepillo hidrolavacoches, escoba eco, cepillo de uña, esponja acero 30 g, escobilla recta, cabo metálico, bolsa roja.
- Productos sin foto: 945 → 910. Captura: `docs/capturas/laportena_v2.37.png`.

## v2.38 — Fotos Cumaná (11 productos)
- Fuente: www.cumana.com.ar/productos (75 productos, una foto por producto) + Jumbo para presentaciones que el sitio no tiene (palmito trozos 800 g, morrón 185 g).
- Cargadas: cóctel 820 g, ananá rodajas, champiñones laminados 284 g, tomate perita 400 g, palmito trozos 800 g, morrón 185 g, atún desmenuzado natural, lomito de atún natural, harina de coco 1 kg, harina de almendra s/piel 1 kg, semillas de zapallo 1 kg.
- No se cargaron: frutos secos y semillas en paquetes chicos (120–250 g): el sitio solo muestra la bolsa de 1 kg y ningún supermercado online los tiene. La mayoría ya muestra la foto del catálogo original. Tampoco: maíz frito 1 kg (el sitio muestra otro sabor), morrón 750 g, champiñón entero 800 g, espárragos 330 g, tomate 2,9 kg, pistachos, frutillas, atún desmenuzado sin especificar.
- Productos sin foto nueva: 910 → 898. Captura: `docs/capturas/cumana_v2.38.png`.

## v2.39 — Fotos La Virginia (25/27) y Granix (23/23 únicos)
- La Virginia: tienda oficial www.lavirginia.com.ar (API de la tienda). Fotos en alta (1000–2560 px). Se borró el sello suelto "Sin TACC" en 4 fotos (café en saquitos e instantáneos). Faltan: cappuccino en saquitos (757) y café instantáneo doy pack (429998), sin equivalente en el sitio.
  - Ojo: el sitio muestra una sola presentación por producto (ej. café molido en paquete de 500 g/1 kg, frasco de 170 g); se usó esa foto también para las presentaciones chicas (125/250 g, 50/100 g).
- Granix: tiendagranix.com.ar (mapa del sitio). 23 productos, todos con foto de 1024 px salvo bizcochitos sésamo (392 px). Frutigran avena-sésamo-amaranto → se usó "Sésamo, amaranto y girasol" (variedad actual).
- Productos sin foto nueva: 898 → 844.

## v2.40 — Fotos Tostex (28), Multimax (5) y Veritas (22)
- Tostex: tostex.com.ar (páginas Cintitas y Dulces, packshots 3D). Faltan 10: chips choc 120 g (la foto del sitio mide 160 px), banana y DDL, coco y chips, chips colores 120 g, polvorones, merengues, cintitas anchas (sin sabor), galletas dulces c/avena, cookies chewy chips (solo está la de colores), galletita avena y semillas.
- Multimax: multimax.com.ar (fotos chicas, varios sobres por imagen; se recortó cada sobre). Cargadas: baño, vidrios, cocina/desengrasante, jabón líquido para diluir y con bicarbonato. Faltan: lavandina granulada y los 7 aromas de limpiador concentrado 150 ml (el sitio solo muestra lavanda, junto a otro envase).
- Veritas: isaenz.com.ar/veritas (Wix, fotos en alta). Faltan: jabón bebé sin perfume unitario, jabones Farmaco (Sarnol, aloe) y labial.
- Productos sin foto nueva: 844 → 788.

## v2.41 — Fotos Alco (7) y Samantha (20)
- Alco: alimentosalco.com.ar. Cargadas las 6 salsas 340 g y el puré de tomate 520 g. Falta el cóctel de frutas 820 g (el sitio tiene 4 y 5 frutas; no se sabe cuál es).
- Samantha: samantha.com.ar/tienda (catálogo completo, versión 1000 px). Faltan: fuentón 16 L, maceta, palangana, tabla de picar, esponjas doradas 15 y 30 g (foto muy chica), secador 40 inyectado, cepillo Cepy Jean, paño microfibra tecnología (foto con fondo oscuro).

## v2.42 — Fotos Gigante (2), Jardín (18), Bora/Borita/Bora Magic (15), Farmaco (2), VO5 (13)
- Gigante: joseguma.com. Casi todas las fotos del sitio son grupales (varias variedades juntas); solo se cargaron lavandina 1 L y barra quitamanchas.
- Jardín, Bora, Farmaco y VO5: isaenz.com.ar (páginas por marca, fotos en alta).
  - Ojo: varias fotos oficiales muestran juntas las dos presentaciones (900 cc + 4 L, 500 + 330 cc) o el shampoo con su acondicionador; se usó esa misma foto para cada presentación.
  - Faltan: desinfectante bebé X-5, suavizante Borita "B. Campo" (el sitio tiene "Brisa"), detergentes y jabones líquidos Borita (fotos grupales), suavizante bebé/tradicional 3 L.
- Productos sin foto nueva: 754 → 704.
- Peso del PDF: había llegado a 108 MB (GitHub no acepta más de 100 MB). Se corrigió en `src/build_catalogo.py`: las fotos nuevas se achican a 1000 px en el lado largo (alcanza para 300 ppp en la tarjeta más grande) y las imágenes se guardan en binario, sin codificación ASCII85. Resultado: 58 MB, sin pérdida visible.

## v2.43 — Fotos Centurión (24) y Lheritier / Pico Dulce / El Pocillo (17)
- Centurión: productoscenturion.com.ar. El sitio solo publica miniaturas de 221 × 332 px: alcanzan para la tarjeta pero no son de alta. Faltan: esencia de vainilla (100 y 28 cc), caldos, pasas de uva, fécula de maíz y ajo en polvo (el sitio muestra "ajo deshidratado").
- Lheritier: lheritier.com.ar (fotos de 245 × 470 px con mucho margen). Se cargaron solo las que quedan ≥ 250 px útiles. Quedan para buscar en otra fuente: turrones de 100 g, garrapiñadas, peladillas, maní/almendras/pasas con chocolate 80 g, maní confitado, caramelos duros 150 g, postre de maní 75 g, budín con chips, entre otros.

## v2.44 — Fotos Entrenuts (10), La Toscana (11), Menoyo (1), Olivares del César (1)
- Entrenuts: el sitio oficial bloquea el acceso automático (Cloudflare); se usaron las fotos de Jumbo y Carrefour. Faltan: pasta de maní con sal marina, proteica (sin sabor), ghee 150 g, miel líquida.
- La Toscana: no tiene sitio propio con fotos; se usaron Carrefour, Jumbo y Más Online. Faltan: aceituna verde frasco 200 g (la única foto es de una bandeja) y aceite con albahaca (la foto trae un cartel pegado).
- Menoyo (menoyo.com): aceite sabor manteca en aerosol. Los vinagres de 500 ml y 1 L no figuran (el sitio muestra 250 ml y 5 L, y no se sabe si son de alcohol o de vino).
- Olivares del César: casi todas las fotos del sitio son grupales y con fondo gris; solo se usó la de morrones 800 g.

## v2.45 — Fotos Alicante (43), Ravana (11), El Sol de Bella Vista (8), Don Marcos (10)
- Alicante: alicante.com.ar (tienda oficial; 43 de 46). Faltan: bolsa carne al pimentón, caldo de puerro, condimento para pescado.
- Ravana: ravana.com.ar (11 de 11).
- El Sol de Bella Vista: elsoldebellavista.com. Faltan: ñoquis 500 g (el sitio solo tiene el "super pack" de 1 kg) y ravioles pollo y verdeo (el sitio tiene "pollo y verdura").
- Don Marcos: donmarcos.com.ar (10 de 10; el arroz 1 kg y 500 g comparten foto, que muestra ambos).
- Don Alejandro (fadelsa.com.ar): el sitio no publica fotos de productos.

## v2.46 — Fotos Livian (9), Florida (6), X-5 (11)
- Livian: livian.com.ar (packshots en alta; las mayonesas originales de 100/250/500/900 cc comparten la foto del doypack).
- Florida: industrialaportena.com.ar (misma empresa). Faltan: bañadera 35 L, cesto para ropa, maceta teja 24, jardinera 45 y cuadrada 35 (fotos muy chicas).
- X-5 (y pastillas para inodoro Jardín): isaenz.com.ar. Falta el insecticida doble acción (no figura con ese nombre). Las lavandinas usan la foto de la línea (varias presentaciones juntas).
- Campo Austral y Don Alejandro: sus sitios no publican fotos de productos.

## v2.47 — Fotos de supermercados online: Deluxe (8), Chacabuco (5), Celusal (5), Biba (1)
- Marcas sin sitio oficial con fotos: se tomaron de Jumbo, Carrefour y Más Online (fotos de 1000 px).
- No disponibles (los supermercados muestran "imagen no disponible"): Orieta (dulces de batata y membrillo), Hadibell, Celusal salero 100 g y light 500 g. Biba almendras y quinoa: la foto trae un cartel pegado al costado.

## v2.48 — Webs oficiales: Orieta (9), Hadibell (8), Mapsa (6), Inalpa (4), Dulxelitos (3), Felpita (2) + supermercados (20)
- Orieta: orieta.com.ar (sachet, bandeja y mermeladas). El "dulce de batata prolight bandeja" usa la bandeja "sin azúcar agregada" de la web; las mermeladas "s/azúcar prolight" usan la línea "sin azúcar agregada". Revisar si corresponde.
- Hadibell: hadibell.com.ar (8 de 8).
- Mapsa: chocolatesmapsa.com (Micky avellana, bananita, maní, pistacho; chocolate taza 100 g y sin azúcar).
- Inalpa: inalpa.com.ar (lentejas, arvejas, choclo, jardinera con choclo).
- Dulxelitos: dulxelitos.com.ar (papas clásicas 1 kg, maní repelado 1 kg, maíz inflado 1 kg con la foto de la línea). Faltan papas serrano y pizza, maíz inflado 80 y 180 g.
- Felpita: felpita.com.ar (Maxirollo 200, servilletas x70). Papel higiénico 4 x 30 m queda pendiente: la web tiene doble y simple hoja.
- Supermercados (Carrefour, Jumbo, Más Online): La Merced (5, diseño nuevo), Genser (3), Doña Pupa (3), Natura mayonesa (2), Bonavita (3), Tutti chocolatada (1), Biba (3, se recortó el cartel lateral).
- Pendientes sin fuente: Inysa, Sol Pampeano (pastas cortas), Tutti Sports y jugo chicle, Cayfar, ATB, Frutafiel (las fotos de supermercado son de diseño viejo), Bonavita mostachol (solo aparece el rayado).

## v2.49 — Lheritier / Pico Dulce (8), El Pocillo (1), ATB (1)
- Lheritier / Pico Dulce (Jumbo, Carrefour y Más Online, con el diseño actual): caramelos duros de menta, miel y limón y cherry-mentol de 150 g; postre de maní de 75 g; Pico Dulce masticable, duro tradicional y Tubicolor de 150 g; chupetín Bola Loca de 160 g (la foto es frutilla y sandía; revisar si "FRUT" es eso).
- El Pocillo: malta en pote de 170 g (Jumbo).
- ATB: turrón de maní de 25 g (obleas-atb.com.ar). Las obleas de 92 g no se cargaron: en la web salen todos los sabores en una sola foto. Cubanitos: no figuran.
- Cumaná: la web solo muestra las bolsas de 1 kg y ningún supermercado online vende los paquetes chicos, así que siguen pendientes.
- La Porteña: la web solo tiene fotos chicas (ver v2.37), así que siguen pendientes.
- Lheritier: siguen pendientes los artículos de 80 y 100 g (turrones, garrapiñadas, peladillas, maní con chocolate, confitado). Las fotos que había en Jumbo ya no están disponibles.
- Productos sin foto: 471 → 461.

## v2.50 — Gigante (7)
- Fotos de Carrefour y Jumbo: lavandina 2 L, limpiadores líquidos de limón y lavanda de 900 cc, suavizantes Savia del Bosque y Rocío de Primavera de 900 cc, suavizante Fórmula Económica de 900 cc (azul) y de 800 cc (rosa).
- Siguen pendientes: detergente glicerina 750 cc, detergentes Ultra (273 y 445 ml) y suavizantes Notas de Suavidad y Capullos Violetas. Jumbo tenía las fotos con el diseño viejo y ya no están disponibles.
- Olivares del César (19): la web solo tiene fotos grupales sobre fondo gris y no hay venta online en supermercados. Siguen pendientes.
- Productos sin foto: 461 → 454.

## v2.51 — Tostex (1)
- Tostex: Cookies Chewy Chips de 160 g (Más Online). Se usó la de colores, porque es la única de 160 g; la de chocolate pesa 256 g.
- Siguen pendientes de Tostex:
  - Chips de colores y chips con chocolate de 120 g: los supermercados solo tienen las de 270 a 300 g.
  - Banana y DDL, coco y chips, polvorones, merengues, y avena y semillas de 88 g.
  - Cintitas anchas y galletas dulces con avena: el catálogo no indica el sabor.
- Bora / Borita (10): no están en la web de isaenz.com.ar ni en los supermercados online. Siguen pendientes.
- Productos sin foto: 454 → 453.

## v2.52
- Inysa (3): aceite de oliva, jugo de limón y edulcorante en sobre, de distribuidorapg.com.ar. Fotos de la caja de 200/400 u; el aceite de oliva se usó para 428892.

## v2.53
- Frutafiel (2): agua mineral 5 L (429303) y gaseosa sabor lima limón 3 L (429299), de frutafiel.com.

## v2.54
- Chacabuco (2): harina semolín 1 kg (429441) y premezcla pan de queso 300 g (429443), de alimentoschacabuco.com. Imágenes chicas (~300 px de alto).
- Don Alejandro: la web (micatalogodigital) solo tiene flyers con escenas de comida, sin fotos limpias de producto; no se cargó nada.

## v2.55
- Colosal (1): sal fina doypack 500 g (426087), de colosal.com.ar. La sal gruesa 1 kg no está en la web (solo doypack 500 g y salero).
- Marca ALA excluida del catálogo (agregada a `data/marcas_excluidas.json`), a pedido de Nico. 168 páginas.

## v2.56
- Colosal: sal gruesa (426088) con el doypack de 500 g (Nico confirmó que trabajan los paquetes; el catálogo dice 1 kg).
- Acapulco (1): palmitos en trozos 800 g (429026), de distribuidoraalpes.com.ar; tiene marca de agua tenue "Alpes" sobre la lata. El ananá en trozos 850 g no está en esa web.

## v2.57
- Alcázar: el vinagre de 500 ml (426151) se veía más grande que el de 1 L. Nuevo `data/escala_fotos.json` (código → factor) que achica la foto y la apoya en la misma base; 426151 al 78 % (luego 60 %).

## v2.58
- Colosal: reemplazadas sal fina 500 g (426087) y sal gruesa 1000 g (426088) por las fotos del paquete que pasó Nico (las que se trabajan).

## v2.59
- Alicante: caldo/sabor en polvo puerro (725), foto provista por Nico. (La descripción del Excel dice "CALDO PUERRO (12U X B)LA VIRGINIA".)

## v2.60
- Alcázar: foto nueva del vinagre 500 ml (426151) provista por Nico; escala 75 % para que el de 1 L se vea más grande.

## v2.61
- Canale (3): puré de tomate 520 g (430014), peras en trozos 340 g (430017) y duraznos en trozos 340 g (430016), fotos provistas por Nico. La de duraznos es chica (250 px).

## v2.62
- ATB: turrón de maní 25 g (429835) reemplazado por la foto que pasó Nico.

## v2.63
- Aldente: agregados al catálogo fideo tirabuzón (428058) y mostachol (428059), 15U x 500 g, tomados de `plantillaPreciosCompleta.xlsx`, con las fotos que pasó Nico. La hoja Aldente queda con 3 productos.

## v2.64
- Marcas con 1 solo producto: la tarjeta (grande) va alineada a la izquierda en vez de centrada, para dejar lugar a productos nuevos. Las de 2 productos siguen centradas.

## v2.65
- Aldente spaghetti 500 g (428060): la foto vieja venía cortada abajo; reemplazada por la de Más Online (paquete completo).

## v2.66
- Regla de oro: ninguna imagen cortada. Las fotos del catálogo original con borde inferior/superior cortado (grupo B, 252 sin foto nueva) ahora salen como placeholder "Sin foto" por defecto (`--solo-a` vuelve al comportamiento anterior).
- Revisadas las fotos nuevas que tocan el borde del archivo (23): son recortes ajustados al envase, no cortes del producto.

## v2.67
- Acapulco: ananá en trozos 850 g (429028), foto provista por Nico.

## v2.68
- Alco: cóctel de frutas 820 g (430011), foto provista por Nico.

## v2.69
- Alicante: condimento para pescados 25 g (731), foto provista por Nico (sin el sello Sin TACC suelto).

## v2.70
- Alicante: cocina en bolsa pimentón (4041), foto provista por Nico.

## v2.71
- Búsqueda masiva en supermercados online (Carrefour, Jumbo, Disco, Vea, Más Online, Día, Cordiez, Toledo): 84 fotos nuevas, revisadas una por una (marca, variedad y tamaño). Recortados los carteles laterales de las tiendas. Faltan 347.
- Cargadas: 428674 (Manteca Primer Premio Calidad Extra 100 G); 428675 (Manteca Tradicional 200 Grs Primer Premio); 429073 (Salame Fuet 150 Grs Campo Austral); 429152 (Mortadela Mini Campo Austral 300 G); 429435 (Fideos Bonavita Mostachol 500 G); 428272 (Dulce De Leche Granja De Oro 400 Gr); 429826 (Galletita Mafalda triángulo hojaldre 150 g.); 428477 (Harina De Avena Cumana Libre De Gluten Sin Tacc 400g); 426298 (Aceite de oliva Cocinero extra virgen pet 250 cc); 427137 (Aceite de Oliva Cocinero Extra Virgen 500ml); 428050 (Vinagre de vino blanco Menoyo 500 cc.); 430083 (Vinagre de alcohol Menoyo 1lt); 429689 (Galletitas Tostex Cintitas Anchas Mostaza Y Miel 125g); 427521 (Puré de tomate Molto tetra 520 g.); 426099 (Yerba mate Encuentro paquete 1 kg); 426100 (Yerba mate Encuentro paquete 500 grs); 427645 (Yerba mate Mañanita bajo polvo 4flex 1 kg); 430081 (Jugo Smudis Naranja 500ml); 429082 (Sal gruesa Celusal salero 1 kg.); 428966 (Miel Liquida Entrenuts 500gr); 428528 (Lavandina Limpialin Clasica 55g 2lt); 428529 (Lavandina Limpialin Clasica 55g 1lt); 430075 (Limpiador En Crema Cif Multiuso 250ml); 430076 (Limpiador En Crema Cif Rosas Y Jazmines 500ml); 430082 (Jugo de limón menta y jengibre Estancia los Naranjos 500 cc.); 427570 (Fideos Tirabuzón Matarazzo Mix Legumbres Libre De Gluten 500gr); 430000 (Edulcorante Tuy Líquido Sweet 200cc); 428990 (Sal fina light Celusal caja 500 g.); 428478 (Avena Tradicional Cumaná Sin Gluten 400g); 429690 (Galletitas Dulces Tostex Con Avena Y Pasas 270 G); 427414 (Yerba mate sin palo 4flex Taragüi 500 g.); 429029 (Edulcorante líquido Tuy sucra pet 200 cc.); 428744 (Jugo natural Tutti sabor chicle tetra 200 ml); 429300 (Gaseosa pomelo Frutafiel línea dorada 3 lts); 430080 (Jugo Sabor Multifruta 500 Ml Las Brisas); 428997 (Sal fina light Genser salero 90 g.); 428964 (Pasta de maní Protein Entrenuts Salted Caramel 370 grs); 428766 (Jabón de tocador Veritas glicerina bebé 120 g.); 428484 (Mix Frutos Pasas Cumaná 120g); 429998 (Café Instantáneo Suave La Virginia Clásico Doy Pack 100 Gr.); 427039 (Suplemento Dietario Enaccion Colageno Complex 270 Gr); 427520 (Fideos Spaghetti X 500 Gr Marolio); 429827 (Larguitas De Hojaldre Mafalda X150g); 428471 (Semillas de Quinoa Cumaná 150g); 427633 (Aceite Rocio Vegetal Natura 120 Gr.); 428323 (Rallado La Quesera 40 Gr); 428182 (Queso azul Vanguard horma x kg); 429269 (QUESO CREMOSO); 429271 (Queso Mozzarella Mediterranea X 250 Gr); 429862 (Pechuga de pavo fet Campo Austral 150 g.); 429170 (FRUTILLAS COMUNES); 427464 (Vinagre de Alcohol 500 Ml Marolio); 430161 (Corta pizza Loekemeyer mango ergonómico); 430165 (Pelapapas Loekemeyer mango plástico ergonómico); 430167 (Abrelatas uña acero 8 Cm Loekemeyer); 429809 (Chupetin Bola Loca Tutti Frutti Lheritier 184 Gr); 427042 (Suplemento Dietario Ena Ripped X 60 Capsulas); 430068 (Papel Higiénico Elegante Blanco Max 80mts); 430071 (Rollo de cocina Elegante x3 50 paños); 428546 (LIMP CONCENTRADO PINO); 428475 (Semillas de Lino Cumaná 150g); 428547 (Limpiador multiuso Multimax para diluir marina (rinde 5 litros) 150 ml.); 428548 (Limpiador multiuso Multimax para diluir lavanda (rinde 5 litros) 150 ml.); 428549 (Limpiador multiuso Multimax para diluir cherry (rinde 5 litros) 150 ml.); 428551 (Limpiador multiuso Multimax para diluir citrico limón (rinde 5 litros) 150 ml.); 428552 (Limpiador multiuso Multimax para diluir citronella (rinde 5 litros) 150 ml.); 428550 (Limpiador multiuso Multimax para diluir coco vainilla (rinde 5 litros) 150 ml.); 430104 (Queso Por Salut Media Horma Cremac x Kg); 430073 (Papel Higiénico Elegante Doble Hoja 30m 4u); 710 (Yerba Mate Cocido Litoral 25 Saq); 429205 (Malta Fortificada X 190 Gr El Pocillo); 428166 (Insecticida X-5 Mata Cucarachas 360 Ml); 428540 (Limpiador En Polvo Bicarbonato I Love Bicarbonato 100g); 429901 (GALLETITAS SANDWICH); 426364 (Galleta Deluxe De Arroz Bañada Dulce De Leche 108 Gr); 428545 (Lavandina Multimax Concentrada Rinde 5l 40g); 424752 (Paño Samantha de microfibra tecnológica); 426363 (Galleta Deluxe De Arroz Bañada Limón 108 Gr); 430168 (Afilador para cuchillo Loekemeyer); 428987 (Sal fina Celusal 100 g.); 429156 (Fiambre De Cerdo Cocido Campo Austral Kg); 430079 (Toallas Femeninas Ladysoft Ultradelgada Suave Con Alas - 8 U); 424583 (Pure De Tomate Santa Isabel X520g); 430164 (Sacacorchos de Acero y Madera x 1 Un Loekemeyer)

## v2.72
- Segunda vuelta: Coto Digital (5 fotos) y búsqueda con abreviaturas expandidas en los supermercados (3 fotos): Smudis naranja-frutilla 1 L, Genser sal finas hierbas 250 g, Leberwurst Campo Austral 200 g, Mañanita 500 g, danbo El Prado, atún Cumaná desmenuzado 170 g, Elegante higiénico hoja simple x4, I Love percarbonato 40 g.
- Control de bordes (regla de oro): se quitaron 7 fotos que venían cortadas de origen (aceite Cocinero 250/500, Celusal light, Genser 90 g, rollo Elegante x3, pasta de maní Protein, Elegante Confort). Faltan 345.
- Fuentes agotadas para el resto: webs oficiales sin catálogo (Sol Pampeano, Centurión, Has, Upper Crock, Cayfar, Samos, Puric Air, Guadix, Chocolart no responden o son otra empresa); Google/Bing Imágenes bloqueados desde el servidor.

## v2.73
- Acapulco ananá en trozos (429028): la foto tenía fondo transparente y salía negro; ahora fondo blanco. Revisadas todas las fotos nuevas: era la única.

## v2.74
- ATB cubanitos 160 g (429834): foto de cubanitos sueltos provista por Nico (sin paquete).

## v2.75
- Bonavita rigatti 500 g (427258), foto provista por Nico.

## v2.76
- Borita suavizante brisa de campo (428212), foto provista por Nico (doypack 900 cm³; el Excel dice "90 CM3").

## v2.77
- Borita jabón líquido ropa Ecodaily 800 cc (428226), foto provista por Nico. El envase dice también "Hipoalergénico"; el 429076 (hipoalergénico 800 cc) queda sin foto hasta confirmar si es el mismo.

## v2.78
- Borita jabón líquido para diluir 500 ml (428247), foto provista por Nico.

## v2.79
- Borita jabón líquido hipoalergénico 800 cc (429076), foto provista por Nico (chica, ~225 px).

## v2.80
- Borita suavizante aroma a bebé 900 cm³ (428210): reemplazada la foto vieja (doypack + bidón 4 L, diseño anterior) por el doypack actual que pasó Nico.

## v2.81
- Quitado del catálogo: fiambre cocido de cerdo para emparedados Campo Austral (429075), a pedido de Nico. Nuevo `data/productos_excluidos.json` (lista de códigos a ocultar).

## v2.82
- Campo Austral: mortadela bocha (429155) y panceta salada cocida y ahumada entera (429074), fotos provistas por Nico.

## v2.83
- Cara de Perro Malbec (429212): foto de la botella Cabernet Sauvignon provista por Nico (misma línea; Nico pidió usarla igual). Fondo gris con pedestal.

## v2.84
- Cayfar (5): mermelada ciruela (1116) y durazno (1115), cajón membrillo (1109), batata (1111) y batata/cacao (1112) 5 kg, fotos provistas por Nico. Fondos grises aclarados a blanco. Faltan tomate lata 8 kg (40) y mermelada damasco (1117).

## v2.85
- Quitada la mermelada de damasco Cayfar (1117), a pedido de Nico.

## v2.86
- Cayfar tomate triturado lata 8 kg (40), foto provista por Nico. Cayfar queda completo.

## v2.87
- Celusal: sal fina light estuche 500 g (428990) y sal gruesa estuche 1 kg (429081), fotos provistas por Nico.

## v2.88
- Genser sal fina salero sport 300 g (429083), foto provista por Nico.

## v2.89
- Chacabuco harina integral + semillas (429440), foto provista por Nico (envase 750 g; el Excel dice 1 kg). La premezcla semillas 300 g (429444) sigue sin foto.

## v2.90
- Chasque perros adultos: 22 kg (428916) y 10 kg (428923) con la foto de Nico (bolsa "Carne"; en la de 10 kg se reemplazó "22Kg" por "10Kg").
- Quitada la hoja Chocolart (marca excluida), a pedido de Nico.
- Quitada la hoja Cif (marca excluida), a pedido de Nico.

## v2.91
- Condor cepillo dental Classic Flex x3 (430158), foto provista por Nico (recortado el logo suelto y fondo gris pasado a blanco). Falta el Plus x3 (430159).
- Condor cepillo dental Plus x3 (430159), foto provista por Nico. Condor completo.

## v2.92
- Cremac y Sobrero unificadas en una sola hoja "SOBRERO Y CAGNOLO" (3 productos). Nuevo `data/marcas_unificadas.json` (marca -> hoja). 165 páginas.

## v2.93
- Sobrero y Cagnolo: fotos de Nico para queso cremoso Cremac (142) y tybo (945); agregada la mozzarella cilindro Cremac (428203, tomada de la plantilla de precios) con su foto. Hoja con 4 productos, todos con foto.

## v2.94 — Cumaná completa (44 fotos)
- Fuente: www.cumana.com.ar (bolsas oficiales de 1 kg y latas) + fotos Cumaná ya cargadas.
- Paquetes chicos sin foto propia: se usa la bolsa oficial del mismo producto, o fotos ya cargadas del mismo producto en otro tamaño (lino, quinoa, harinas, zapallo, tomate 2,9 kg).
- Rótulo editado sobre el doypack de 120 g (mix c/pasas): nueces mariposa, nueces extra light, pistachos (4), avellanas, goji, mix frutos secos 120/250 g y mix c/pasas 250 g.
- Rótulo editado en bolsa 1 kg: maíz frito clásico/queso/barbacoa, harina de almendra con piel. Avena: "TRADICIONAL" → "INSTANTÁNEA".
- Cumaná: 0 faltantes.

## v2.95 — Olivares del César con fotos oficiales (18/20)
- Fuente: www.olivaresdelcesar.com.ar (fotos de artículos). Se quitó el fondo gris (normalización por fondo estimado) y se recortó cada envase sin cortar.
- Frasco verdes: verde 00 1/2/5 kg. Frasco descarozadas: 1/2/5 kg. Frasco rellenas: c/morrón 2 kg y 2,8 kg. Balde negras: negra 00 1/2 kg y en aceite.
- Rodajas: bidón recortado de la foto grupal. Pepinillos: grupo sin el balde de atrás. Cebollitas, pickles, ajíes y anchoas: foto grupal oficial.
- Morrones 800 g: se reemplazó por la misma foto sin fondo gris.
- Sin foto: sachets 80 g y 100 g (la web no los tiene).

## v2.96 — Olivares: sachets
- Fotos de Nico: sachet descarozadas 80 g (430051) y verdes enteras 100 g (430052). Olivares del César completa.

## v2.97 — La Porteña completa
- 25 fotos de industrialaportena.com.ar (mismo producto o el más parecido del catálogo web). Las fotos chicas se ampliaron a 500 px con enfoque suave.
- Parecidos de la web: budinera nº 22, tostador enlozado con difusor, jarro enlozado nº 10 (jarrón aluminio), escoba plástica (escoba eco), cepillo lava autos (hidrolavacoches), bolsa residuos 60x90 (bolsa roja), cesto a pedal 22 L (recipiente residuo), cabo forrado (cabo metálico).
- 12 genéricas de supermercados online: rejillas americana/cocina/pabilo, franela, repasador toalla, pizzera, vertedor doble y 750 cc, pisapapas, mamaderas (2), hermético rectangular. Vaso sorbito: misma foto del vaso sorbito chico.
- La manguera cristal mantiene la foto del catálogo original.

## v2.98 — Lheritier completa (19 fotos)
- Fuente: catálogos PDF de lheritier.com.ar (527 general y 528 Fiestas). Productos recortados de la página y fondo de rayas quitado (rembg).
- Confituras 80 g: maní c/chocolate, maní confitado, garrapiñada de maní (2 códigos), garrapiñada de almendras, almendras c/chocolate, peladillas; pasa de uva usa la bolsa "Pasas de uva con chocolate".
- Turrones: maní c/miel 100 g (foto de 120 g) y 250 g, coco, maní c/chocolate, maní c/frutas, almendras. Budín con chips: budín con pepitas de chocolate.
- Caramelo masticable 300 g: Pico Dulce masticable. Caramelos duro flor 150 g: Pico Dulce Flow 150 g. Mini paletas Play Pop (sin el cartel "Nuevo"). Salsa Pico Dulce: salsa de chocolate 200 g.

## v2.99 — Gigante completa (10 fotos)
- Fuente: catálogo PDF de Guma (joseguma.com, NUEVO-CATALAGO-1.pdf). Imágenes extraídas con su transparencia, sobre blanco.
- Suavizantes doypack 900: Notas de Suavidad (428036) y Capullos Violetas (428037). Lavavajilla glicerina 750 (428031).
- Ultra 445 ml: frutilla, pomelo, kiwi. Ultra 273 ml (frutilla, limón, pomelo, kiwi): misma botella, al 80 % para que se vea más chica que la de 445.

## v3.00 — Centurión completa (8 fotos)
- Web oficial productoscenturion.com.ar: ajo deshidratado 25 g (ajo en polvo), pasas de uva, esencia de vainilla 28 cc y 100 cc (foto de la línea con los 3 tamaños, ampliada).
- Similares (sin foto en la web): caldos gallina/carne/verdura x12 → cajas genéricas Primer Precio (Toledo); fécula de maíz → Dicomere.

## v3.01 — Sol Pampeano completa
- Fotos de Nico: mostachol (liso y rayado), celentano, foratti, moño, dedales.
- Codo y codito: se usa la foto del celentano (mismo tipo de fideo, sin foto propia).

## v3.02 — Samantha completa
- Web oficial samantha.com.ar: esponja dorada 15 g y 30 g, secador todogoma 40 (secador 40 inyectado), cepillo para ropa (Cepy Jean).
- Similares de La Porteña (Samantha no los publica): fuentón 16 L, palangana 9 L, maceta teja 30 cm (nº 31). 430223 es "Recipiente p/residuo 22 L" (según la lista de precios; el nombre interno decía tabla de picar): se usa el cesto a pedal 22 L de La Porteña.

## v3.03 — El Sol de Bella Vista completa
- elsoldebellavista.com: ñoquis 500 g (bolsa de ñoquis de papa, al 80 % para diferenciarlo del de 1 kg) y ravioles pollo y verdeo 1 kg. Las otras 8 ya tenían la foto oficial.

## v3.04 — Tostex completa
- tostex.com.ar: banana & chips 240 g (banana y ddl), coco & chips 240 g.
- Chips c/chocolate y chips de colores 120 g: misma foto que la de 270 g, al 80 %.
- Similares (no están en la web): galletita avena y semillas → Tostex avena y miel 270 g; polvorones → Smams polvorones vainilla; merengues → La Amistad mini merengues.

## v3.05 — El Pocillo completa
- lheritier.com.ar (cat. 12): endulzante sucralosa 180 ml, endulzante clásico 180 ml y 400 ml, cebada 115 g (pack oferta; se usa para cebada fortificada 115 g).

## v3.06 — Florida completa
- plasticosflorida.com.ar (API de la tienda): bañera bebé 35 L (bañadera 35 L), cesto rectangular para ropa, maceta etrusca nº 24 (teja nº 24), maceta cuadrada nº 35, maceta jardinera nº 45. Fondo emparejado a blanco y recortadas sin cortar.

## v3.07 — Se quita la marca Samos
- Agregada a `data/marcas_excluidas.json` (pedido de Nico).

## v3.08 — Upper Crock, Master Crock, Hucal, Biohas y Purific Air
- hucalbalanceados.com: Upper Crock criadores 21 kg, cachorros 10 kg (bolsa celeste), adulto raza pequeña 15 kg (bolsa amarilla adulto); Biohas criadores 20 kg.
- Similares: Master Crock raza pequeña y adultos → bolsa Upper Crock adulto; gatos Upper Crock, gatos urinary y Master Crock urinary → Simpli Crock gatos (misma empresa, la web no tiene esas bolsas); piedras sanitarias 10/20 kg → foto de la web (gato en bandeja sanitaria).
- Purific Air (lacoopeencasa.coop): pote ropa limpia y lavanda 300 g; neutro → repuesto neutro; pinox → pote ropa limpia; relax → pote lavanda.

## v3.09 — Piedras sanitarias y gatos Crock
- Piedras sanitarias 10/20 kg: foto de Nico (piedras blancas).
- Se quitan las fotos de Simpli Crock gatos en Upper Crock gatos, Upper Urinary y Master Crock Urinary (no correspondían); quedan sin foto.

## v3.10 — Upper Crock y Master Crock (fotos de Nico)
- Upper Crock: criadores 21 kg, gatos 10 kg, urinary, adultos (en adulto raza pequeña 15 kg).
- Master Crock adulto small breed 15 kg: raza pequeña 15 kg y adultos 20 kg.
- Master Crock urinary (428912) sigue sin foto.

## v3.11 — Azúcar Independencia
- Foto de Nico (429974); se borraron los carteles de oferta/precio de arriba y se dejó solo la bolsa.

## v3.12 — Master Crock gatos
- Foto de Nico (Master Crock Sterilized gato 7 kg) en Gatos Urinary Master Crock 7 kg (428912). Master Crock completa.

## v3.13 — Borita (fotos de Nico)
- Suavizante bebé 3 L, jabón Ecodaily 3 L, jabón + toque de suavizante 800 cc (sin el cartel lateral) y 3 L, suavizante tradicional (doypack 900 cc, usado en tradicional 3 L).
- Falta: detergente Bora 135 cc (428204).
- v3.14: detergente Bora 135 cc (428204) con foto de Nico. Bora completa.
- v3.15: se quita la marca Desticlor (pedido de Nico).
- v3.16: arroz Dominante 1 kg y 500 g (fotos de Nico; el de 500 g al 80 % para que se vea más chico). Dominante completa.
- v3.17: se quita el cóctel 4 frutas Dos Santos Pereira (213), su única hoja (pedido de Nico).
- v3.18: Doña Pacha premezcla pizza y premezcla universal 500 g (fotos de Nico). Doña Pacha completa.
- v3.19: quitada marca DSG.
- v3.20: Dulxelitos completa (web oficial): papas sabor serrano/pizza con foto de las clásicas 1 kg, maíz inflado 80 g y 180 g con la bolsa de 80 g (180 g a escala 1.0, 80 g a 0.8).
- v3.21: Elegante: papel higiénico 6U simple hoja (430072) y premium 4U doble hoja (430073) con fotos de Nico.
- v3.22: Elegante rollo de cocina (430071) con foto de Nico. Elegante completa.
- v3.23: 429444 Chacabuco blend de harinas 400 g con foto de Nico.
- v3.24: quitada la marca Doña Aurora. Don Alejandro: mortadela (427791), salchichón primavera (427790) y fiambre de cerdo cocido azul (428063) con fotos de Nico, fondos quitados. Pendientes: 427765 (fiambre p/ emparedados, la foto sale cortada) y queso de cerdo (sin código en el catálogo).
- v3.25: quitados El Prado (429268 queso tybo/danbo, 429445 queso sardo) y rollo de cocina Sussex (427483).
- v3.26: Natural Tost (7 productos "NUEVO INGRESO") con fotos de la web de Marinozzi, fondo verde quitado; el armado ahora busca la foto de los productos sin código como `NUEVO_<orden>.jpg`. Quitados los 3 productos ENA (427041, 427042, 427071) y el caldo de verdura Molto (127).
- v3.27: quitada la marca Taragüí (hoja completa).
- v3.28: quitada la marca Tambolac (hoja completa).
- v3.29: Orloc x 1 kg: se agregaron 10 productos de la lista de precios (424822, 426182, 428457, 428725–428730, 428951) y fotos de la tienda El Criollo para todos menos cacao dulce (428951, sin foto). 428724 flan chocolate con foto nueva. Flan vainilla dietético usa la foto del flan vainilla; gelatina de anana usa la foto de la bolsa de 5 kg (no hay de 1 kg).
- v3.30: 1507 (mayonesa 500 g) y 426193 (mayonesa 3 kg) pasan de VARIOS a la marca NATURA.
- v3.31: mayonesa Natura 500 g (1507) y 3 kg (426193) con fotos de Nico.
- v3.32: Cayfar: quitado el fondo gris de 1111, 1112, 1115 y 1116. El Gallego (429550) y Gallardo (428002, marca asignada) quedan unificados en una sola hoja "EL GALLEGO Y GALLARDO"; ambas sin foto (Instagram bloquea el acceso y la búsqueda web no las encontró).
- v3.33: tomate triturado Gallardo (428002) y El Gallego (429550) con fotos de Nico (marca de agua de PhotoRoom recortada; El Gallego recortado de la escena).
- v3.34: quitado el vino Eon Chardonnay (429219).
- v3.35: quitadas las fotos de 428155, 429253, 429254 y 429255 (Centurión: fécula y caldos); quedan con el logo de marca hasta tener fotos reales. Nuevo `data/sin_foto.json` fuerza 'sin foto'.
- v3.36: esponja exfoliante Extralimp (430232) pasa a la hoja LA PORTEÑA, con foto de Nico.
- v3.37: Felpita completa: papel higiénico 4 rollos (428263), rollo de cocina Cartabella Daily (428264) y bobina de limpieza 360 m (430026), con fotos de Nico.
- v3.38: Frigorífico 73: panceta salada (429866) con foto del catálogo del proveedor y agregado jamón crudo (428673, de la lista de precios) con su foto.
- v3.39: Frutafiel completa: gaseosa sabor naranja 3 L (429301) y cola 3 L (429302), fotos de Nico.
- v3.40: Gentleman peras en mitades (429025) con foto de Nico.
- v3.41: Gentleman y Acapulco comparten hoja ("GENTLEMAN Y ACAPULCO"); Upper Crock y Biohas comparten hoja ("UPPER CROCK Y BIOHAS"). Cara de Perro (429212): quitado el fondo de la foto. Observación: la botella de la foto dice Cabernet Sauvignon y el producto es Malbec.
- v3.42: Chasque se une a la hoja de Upper Crock y Biohas ("UPPER CROCK, BIOHAS Y CHASQUE"); Cóndor (cepillos dentales 430158 y 430159) pasa a la hoja de La Porteña.
- v3.43: Golden Saft (cerveza lager 1 L, 429836) con foto de Nico y unificada con Frutafiel en la hoja "FRUTAFIEL Y GOLDEN SAFT".
- v3.44: dulce de leche Granja de Oro (428272) pasa a la hoja de Manfrey.
- v3.45: Guadix (espátula 430153, pinza ensalada 430194, espumadera 430212, pinza para hielo 430193) con fotos de Nico y unida a la hoja de La Porteña. La pinza para hielo usa la foto de una pinza de pasta (similar).
- v3.46: Has: criadores premium 24% 20 kg (428909, con la foto de Adultos premium 24%, de la misma línea) y criadores 18% 20 kg (428918) con fotos de Nico. Quedan sin foto Has cachorros (428919) y gatos (428920).
- v3.47: Has: gatos pescado (428920) y cachorros clásico (428919) con fotos de Nico (la bolsa de cachorros se recortó de una placa promocional). Hucal y Has se unen a la hoja de Upper Crock, Biohas y Chasque ("UPPER CROCK, BIOHAS, CHASQUE, HUCAL Y HAS", 14 productos). I Love Bicarbonato se une a Multimax ("MULTIMAX E I LOVE BICARBONATO").
- v3.48: Ilolay queso untable monoporción x 108 u (541) con foto de Nico.
- v3.49: Ilolay: agregados leche en polvo sobres (129), queso rallado 8 g (186) y dulce de leche monoporción (380) de la lista de precios, con fotos de Nico. Falta la manteca monoporción (300). Quitada la marca La Merced (5 yerbas: 427143, 427144, 427148, 427149, 429143).
- v3.50: quitada la marca La Quesera (428323 queso rallado 40 g).
- v3.51: La Toscana aceituna verde frasco (429008) con foto de Nico.
- v3.52: quitada la marca Doña Pacha (hoja completa).
- v3.53: Entrenuts completa: pasta de maní proteica (428964) y con sal marina (428963) con fotos de Nico; ghee 150 g (428969) usa la foto del ghee 300 g a escala 0.8.
- v3.54: Genser sal fina dietética 90 g (428997) con foto de Nico.
- v3.55: quitada la marca Ladysoft (toalla femenina 430079). Cappuccino La Virginia tradicional 10 sobres (757) con foto de Nico (banner naranja de la derecha recortado). Lekemeyer (corta queso cromado 430160) pasa a la hoja de La Porteña.
- v3.56: Loekemeyer (corta pizza, saca corcho, pelapapas, abrelatas, afila cuchillos) pasa a la hoja de La Porteña, igual que Lekemeyer. Litoral (mate cocido 710) pasa a la hoja de La Virginia.
- v3.57: Mafalda completa: mini bizcochos (429828) con la bolsa de 180 g y triángulo 30U x 100 g (429829) con la foto del triángulo 150 g (similar). Quitada la marca Marolio (2 productos).
- v3.58: Master Crock se une a la hoja de Upper Crock, Biohas, Chasque, Hucal y Has (17 productos). Menoyo (vinagres 428050 y 430083, aceite 430084 y otros) se une a la hoja de Alcázar (5 productos). Quitada la marca Matarazzo.
- v3.59: Merecido (429889) y Perseguido (429883, 429885) pasan a la hoja de Don Marcos (15 productos). Fotos de Nico: Merecido con su foto (con el plato de arroz), Perseguido 1 kg con la bolsa Don Marcos doble Carolina 1 kg y 500 g con la Don Marcos parboil (similares).
- v3.60: quitada la marca Miracolo (polenta 429569).
- v3.61: Mi Chifus (428922) con foto de Nico y pasa a la hoja de Upper Crock/Hucal/Has, junto a las piedras sanitarias (18 productos). Neosol galletitas dulces 360 g (429903) con foto de Nico.
- v3.62: Olive Oil aceite de oliva 500 cc (430201) con foto de Nico, fondo quitado.
- v3.63: Aldente y Bonavita pasan a la hoja de Sol Pampeano (16 productos, hoja "Sol Pampeano, Bonavita y Aldente"). 131 páginas.
- v3.64: Inysa con fotos de Nico (vinagre 427514, aceto 428894, aceite de maíz 427513, queso rallado 428895, sal 427512), fondo gris quitado; azúcar 428897 sigue sin foto. Molto pasa a la hoja de Canale (4 productos). Quedan 42 sin foto.
- v3.65: Playadito 500 g (427147) y 1 kg (429142) con fotos de Nico; pasa a la hoja "Mañanita y Playadito" (4 productos). Quedan 40 sin foto.
- v3.66: Olive Oil pasa a la hoja de La Toscana (hoja "La Toscana y Olive Oil").
- v3.67: Cacao dulce Orloc 1 kg (428951) con foto de Nico. Poopy Pets (428921, foto de Nico) pasa a la hoja de Upper Crock/Hucal/Has junto a las piedras sanitarias. Puric Air pasa a la hoja de Multimax e I Love Bicarbonato. Se quita Skip (428298).
- v3.68: Suka rallador plano (430215) con foto de Nico; pasa a la hoja de La Porteña.
- v3.69: Sulleg papel higiénico x 6 (430070) con foto de Nico. Tecnocom manguera 15 m (430202) con foto de Nico; pasa a la hoja de La Porteña.
- v3.70: Tutti Sports isotónicas (cool blue 428738, frutas tropicales 428737, manzana 428736) con fotos de Nico. Tuy pasa a la hoja de La Virginia. Quedan 31 sin foto.
- v3.71: Se quitan los productos 424624 (Mr. Trapo piso gris LP), 426298 y 427137 (aceites de oliva Cocinero) y 420015 (durazno en mitades 820 g). Veritas protector labial con manteca de cacao (428773) con foto de Nico. Quedan 27 sin foto.
- v3.72: Se quita Molto puré de tomate 520 g (427521).
- v3.73: Dominante (2 arroces) pasa a la hoja de Don Marcos. El Pocillo (5 productos) pasa a la hoja de Lheritier.
- v3.74: Fotos de Centurión cargadas (429253 gallina, 429254 carne, 429255 verdura); quedan sin foto solo fécula 428155.
- v3.75: Don Alejandro F.Cocido de pollo 427765 sin foto (placeholder). Se borró también la foto nueva 427765.jpg.
- v3.76: Independencia (azúcar 429974) pasa a la hoja de Doña Ana.
- v3.77: Foto de Inysa azúcar en sobres 428897 cargada.
- v3.78: Manguera cristal 430204 con fondo blanco (antes gris).
- v3.79: Foto de Primer Premio manteca x200g (428675) reemplazada.
- v3.80: Agregado Neosol galletitas dulces monoporción x25g (429904) con foto; no estaba en productos.json.
- v3.81: Agregado Probo morcilla envasada al vacío (418758) con foto; no estaba en productos.json.
- v3.82: Hoja Sol Pampeano, Bonavita y Aldente ordenada por marca (Aldente, Bonavita, Sol Pampeano). Se agregó data/hojas_orden_por_marca.json para poder hacerlo en otras hojas unificadas.
- v3.83: Agregados 5 vinos Selada (429213, 429214, 429215, 429216, 429222) y foto de 429223, con fotos de seladawines.com. Hoja nueva 'EON Y SELADA' (Eon y Selada unificadas).
- v3.84: Cara de Perro (429212) pasa a la hoja de Eon y Selada (ahora 'EON, SELADA Y CARA DE PERRO'). La hoja de Doña Ana pasa a llamarse 'DOÑA ANA E INDEPENDENCIA'.
- v3.85: Genser y Celusal en una hoja ('CELUSAL Y GENSER', 15 productos). Florida (10 productos) pasa a la hoja de La Porteña.
- v3.86: Foto del rollo de cocina Sulleg (430069) cargada.
- v3.87: Agregado Sulleg papel higiénico 4U x 30mt (429660) con foto. Creada la marca HERBAL (queso sardo 424048) y unificada con Vanguard en la hoja 'VANGUARD Y HERBAL'.
- v3.88: Herbal: fotos del sardo (424048) y agregado queso tybo Herbal (427599) con foto. Quitados Enaccion colágeno complex limonada (427039) y 230027 (avena instantánea).
- v3.89: Creada la marca SMUDIS (428377) y unificada con Tutti en la hoja 'TUTTI Y SMUDIS' (10 productos).
- v3.90: Genser y Celusal vuelven a ser hojas separadas (Celusal 9 productos, Genser 6). El 429083 (sal salero sport, Genser) pasa de Celusal a Genser.
- v3.91: Fotos Don Alejandro: bondiola (428939) y salchicha x190g (430278) recortadas de flyers. Fiambre cocido de pollo (427765) sigue sin foto: la foto enviada está cortada abajo por el guante.
- v3.92: Quitada la hoja LIMPIALIN (2 lavandinas: 428528, 428529).
- v3.93: Manfrey: queso untable azul (428731) ubicado junto a los otros untables (data/orden_despues_de.json). Quitado Rocío vegetal clásico Natura (427633). Foto de la salchicha Don Alejandro (430278) rehecha: solo el paquete, enderezado.
- v3.94: Foto del queso tybo Herbal (427599) reemplazada por la de frente, enderezada.
- v3.95: 430081 (jugo de naranja) junto a Smudis en la hoja Tutti y Smudis. Creadas las marcas NATURAL TOST (7 tostadas) y LAS BRISAS (430080, 430082). Quitado Puré de tomate Santa Isabel (424583).
- v3.96: Foto del salame milán Don Alejandro (428609) cargada.
- v3.97: Foto del fiambre cocido de pollo Don Alejandro (427765) cargada (extremo inferior completado). Hoja de Don Marcos ahora se titula 'DON MARCOS, MERECIDO, PERSEGUIDO Y DOMINANTE'. Quitado 427765 de sin_foto.json.
- v3.98: Inysa: fondo gris eliminado en las 9 fotos (427512, 427513, 427514, 428892 a 428897).
- v3.99: La Porteña: fotos nuevas de franela frizada (424598) y rejilla pabilo doble especial (424714).
- v4.00: Macetas (430236 a 430242): fondo gris eliminado en las fotos. Rejillas americana (424690) y cocina doble pesada (424692): pendiente quitar marcas de terceros de las fotos.
- v4.01: Rejilla cocina doble pesada (424692): foto nueva de La Porteña con su propia etiqueta (reemplaza la de Home Care). Pendiente: rejilla americana (424690) con etiqueta de Carrefour.
- v4.02: Rejilla pabilo doble especial (424714): foto nueva. Hoja Alcazar ahora titulada 'ALCAZAR Y MENOYO'.
- v4.03: Alco: foto nueva del cóctel de fruta (430011) y producto nuevo durazno mitades (430012).
- v4.04: Nueva marca 4 CONDES: jamón cocido con cuero (428973) con foto. Rejilla americana (424690) sigue pendiente.
- v4.05: Quitado fécula de maíz Centurión (428155).
- v4.06: Hoja 4 CONDES ubicada debajo de la hoja Don Alejandro.
- v4.07: Hojas agrupadas por categoría (data/categorias.json) con hoja separadora por categoría: 14 categorías, 133 páginas.
- v4.08: Quitadas las hojas separadoras de categoría (el orden por categoría se mantiene). Samantha va con La Porteña en Hogar y bazar. El Pocillo vuelve a hoja propia dentro de Infusiones. Lheritier queda como estaba. 119 páginas.
- v4.09: Herbal y Vanguard en hojas separadas (Lácteos y quesos). 120 páginas.
- v4.10: Probo: salame bastón picado grueso (418754) y picado fino (418755) con foto del salame y etiqueta Probo armada (reemplaza la etiqueta de la marca original). 120 páginas.
- v4.11: Etiqueta Probo de los salames rehecha con el estilo de la etiqueta real de Probo (tira roja/azul, tipografía con serif).
- v4.12: Quitados los salames Probo 418754 y 418755 (no gustaron).
- v4.13: Las Brisas: agregados jugo naranja (430101) y naranja/frutas (430114), sin foto. Pendiente: fotos.
- v4.14: Las Brisas: fotos de jugo naranja (430101) y naranja/frutilla (430114).
- v4.15: VO5 unificada con Hadibell ('HADIBELL Y VO5', 21 productos) para que el código 429032 no ocupe una hoja solo. 119 páginas.
- v4.16: Nueva marca ABEDUL: mermelada monoporción (430143) con foto. Hadibell y VO5 vuelven a hojas separadas; quitado el código 429032 para que VO5 no tenga hoja de un solo producto. 120 páginas.
- v4.17: Aldente, Bonavita y Sol Pampeano en hojas separadas. 121 páginas.
- v4.18: Encuentro: té (427960) y mate cocido (427961) x25 saquitos con foto; hoja Encuentro debajo de Mañanita y Playadito. Quitado el rótulo 'CONTINUACIÓN' de las hojas. 121 páginas.
- v4.19: Hoja Ilolay debajo de Manfrey.
- v4.20: Hoja Sol Pampeano debajo de Bonavita.
- v4.21: Hoja Genser debajo de Celusal.
- v4.22: Rejilla americana (424690): foto nueva sin etiqueta de terceros.
- v4.23: Azúcar Doña Ana (428667): foto nueva recortada sobre blanco.
- v4.24: Lácteos Gauchito: agregado queso sardo sin pintar (167) con foto.
- v4.25: Manfrey: leche sachet entera (30110) y descremada (429756) x 1 lt con foto.
- v4.26: Gauchito: fotos de sardo pintado (166) y sbrinz (267) reemplazadas por versiones de mayor resolución; nombre del sbrinz corregido (salía 'QUESO SBRINZ EL').
- v4.27: Diseño v2 aplicado a todo el PDF: línea del título y del pie en gris fino, sin guion verde sobre los nombres, marco sin filete interior, nombres y textos de presentación más legibles.
- v4.28: Manfrey pasa a ser la primera marca del catálogo, seguida de Ilolay.
- v4.29: Hoja Primer Premio debajo de Sobrero y Cagnolo.
- v4.30: Hoja Sobrero y Cagnolo titulada 'SOBRERO Y CAGNOLO / CREMAC'.
- v4.31: Dulce de leche Granja de Oro (428272) como último producto de la hoja Manfrey.
- v4.32: Hoja Mediterránea debajo de Sobrero y Cagnolo / Cremac.
- v4.33: Hoja Especies Centurión debajo de Alicante.
- v4.34: Queso sardo Herbal (424048): fondo gris eliminado.
- v4.35: Hoja Sobrero y Cagnolo / Cremac con 2 productos por fila y fotos más grandes (data/hojas_2_columnas.json). Observación: foto de mozzarella cilindro (428203) con los extremos cortados.
- v4.36: Manfrey: crema x 3 lt (50103) y x 5 lt (50104). Cremac: crema de leche x 5 lt (430103). Hoja Sobrero y Cagnolo / Cremac pasa a 3 filas de 2 (hasta 6 productos por hoja). 121 páginas.
- v4.37: Crema Manfrey 200 ml (50101): foto achicada al 78 % para que quede proporcionada con la de 350 ml.
- v4.38: Hoja Abedul debajo de Ilolay.
- v4.39: Nueva marca PUELO (mermeladas monoporción durazno 427441, ciruela 427442 sin foto, damasco 427443, frutilla 427444) debajo de Ilolay. 122 páginas.
- v4.40: Puelo: foto de mermelada de ciruela (427442).
- v4.41: Abedul dentro de la hoja de Puelo ('PUELO Y ABEDUL') con una divisoria de marca (data/hojas_con_divisoria.json). 121 páginas.
- v4.42: Hoja titulada 'PUELO' (Abedul queda marcado con su divisoria); fotos de Abedul más grandes; agregada leche descremada Abedul (430144). 121 páginas.
- v4.43: Hoja Puelo/Abedul: nombres 'monoporción' con presentación (Caja x N u · gramaje) en data/nombres_comerciales.json y rótulo 'LÍNEA MONOPORCIÓN' junto al título y a la divisoria.
- v4.44: Hoja Ilolay: nombres 'monoporción', presentaciones y rótulo 'LÍNEA MONOPORCIÓN'.
- v4.45: Manfrey: agregado Yogur Yofrey Natural 140 g (428591).
- v4.46: INYSA movida debajo de Puelo/Abedul (Lácteos).
- v4.47: Quitada la hoja MAPSA.
- v4.48: Manfrey: los 4 dulces de leche juntos (40104, 40210, 427246, 428272).
- v4.49: Vanguard dentro de la hoja Herbal con divisoria.
- v4.50: todas las hojas con 2+ marcas (salvo Manfrey, La Porteña y Upper Crock) agrupan por marca con línea divisoria; paginado por altura con ajuste de tamaño.
- v4.51: Don Alejandro: fotos reales de fiambre cocido de pollo (427765) y de cerdo (428063); nombres completos.
- v4.52: títulos de hojas con divisorias muestran solo la primera marca (data/hojas_titulo.json); las demás marcas figuran en su divisoria, sin repetir.
- v4.53: Campo Austral: agregado Salame Milán Imperiale s/TACC (429154).
- v4.54: hoja Canale: título sin Molto (no tiene productos Molto).
- v4.55: foto nueva Triángulo de hojaldre Macarena (429829).
- v4.56: foto nueva Polvorones Tostex (429042).
- v4.57: foto nueva Merenguitos Tostex (429047); quitados 428728 (gelatina ananá Orloc) y 428204.
- v4.58: Inalpa: agregados 429765, 429766, 427711; quitados Chacabuco 426910, 429437, 429438.
- v4.59: Olivares: agregados 12 condimentos x 1 kg (147, 888, 1043, 1044, 1045, 424577, 424906, 426124, 429089, 429090, 429764, 430049), por ahora sin foto; al final de la hoja.
- v4.60: Menoyo: agregados 428048, 428049, 428816, 428818, 428945.
- v4.61: Menoyo: agregados 428817, 428819, 428820, 428822; las hojas de continuación repiten la divisoria de la marca.
- v4.62: foto de vinagre de manzana Menoyo 250 ml (428822) reemplazada.
- v4.63: marca TEREPIN agregada (11 productos, sin foto por ahora) en Galletitas, snacks y golosinas.
- v4.64: Menoyo: agregado Oliva extra virgen 500 ml (428821).
- v4.65: Terepin: fotos de 427626, 430090, 430092, 430111.
- v4.66: Terepin: fotos de 430093, 430094, 430095, 430096, 430097 (marca de agua OKS quitada).
- v4.67: Terepin: foto de pepas de batata (430110).
- v4.68: Terepin: foto de pepas membrillo 500 g (430091); hoja completa.
- v4.69: Olivares: fotos de orégano, provenzal, chimichurri y comino molido (1045, 1043, 426124, 424906).
- v4.70: Olivares: fotos de cúrcuma, albahaca y curry (429090, 430049, 429764).
- v4.71: Olivares: fotos de adobo pizza, pimentón dulce y pimienta blanca (1044, 888, 147).
- v4.72: Olivares: fotos de ají molido y ajo en polvo (424577, 429089); condimentos x 1 kg completos.
- v4.73: Inalpa: agregados 426249 (jardinera) y 429767 (mix choclo/zanahoria); hoja completa (9 productos).
- v4.74: Probo: agregados salamín 3622 (418750) y chorizo colorado (427602) con fotos tomadas en depósito (recorte manual, calidad menor).
- v4.75: Probo: salames bastón picado fino (418755) y grueso (418754).
- v4.76: Probo: foto nueva del chorizo colorado (427602), completa y sobre fondo blanco.
- v4.77: Probo: chorizo colorado girado en vertical, como la pechera.
- v4.78: Probo: chorizo colorado con la orientación de la pechera (arco abajo, puntas arriba).
- v4.79: marca LOPARDO agregada (jamón cocido natural 424856 con foto; pechera 59 sin foto) en Fiambres y embutidos.
- v4.80: Don Alejandro: agregado Jamón crudo (430277) con foto del pernil de cerdo.
- v4.81: marca BUENAS SIERRAS (B.S) agregada en Fiambres y embutidos: panceta ahumada con cuero (430115) y panceta salada (430116), con foto.
- v4.82: Lopardo: pechera (59) con foto; ya no usa placeholder.
- v4.83: portada: agregado horario de atención (lunes a viernes 7 a 19 hs, sábados 7 a 12.30 hs).
- v4.84: Don Marcos: agregado Arroz parboil x 5 kg (430282) con foto, a continuación de los arroces largo fino.
- v4.85: el PDF se genera con la fecha en el nombre (Catalogo_TUMALAC_DD-MM-AA.pdf); al regenerar se reemplaza el anterior.
- v4.86: Cumaná: agregada Cereza marasch (428904) con foto, a continuación de los espárragos.
- v4.87: versión con precios: `python3 src/build_catalogo.py --con-precios` genera `Catalogo_TUMALAC_CON_PRECIOS_DD-MM-AA.pdf`; los precios salen de `data/precios.csv` (plantilla con los 1.050 códigos, `src/plantilla_precios.py`). El catálogo sin precios no cambió. Ver `CATALOGO_CON_PRECIOS.md`.
- v4.88: el precio es siempre unitario: la etiqueta lleva la leyenda "x unidad" y la columna del CSV se llama `precio_unitario`.
- v4.89: etiqueta de precio rediseñada: pastilla carbón con importe blanco (contraste ≈ 13:1), `$` verde azulado, "x unidad" gris al costado; el panel de la foto se achica 12 % en la versión con precios.
- v4.90: documentación de la versión con precios (`CATALOGO_CON_PRECIOS.md`) y análisis de hojas con espacio libre (`HOJAS_CON_ESPACIO.md`).
