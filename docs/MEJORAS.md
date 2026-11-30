# Mejoras pendientes / ideas

## Alta prioridad
- [ ] **Curar la lista de fotos cortadas** (archivo `data/fotos_cortadas.json` con códigos, revisado a ojo) para eliminar falsos positivos/negativos del detector automático. Decisión del cliente: placeholder hasta tener foto completa (ya implementado, ver `CAMBIOS.md` v2.2).
- [x] (RESUELTO v2.2) ~~DECISIÓN PENDIENTE — fotos cortadas (requisito: ninguna imagen cortada).** Opciones: (a) el cliente/proveedores aportan fotos completas y se reemplazan; (b) las fotos cortadas se reemplazan por una tarjeta neutra "Imagen no disponible" hasta tener foto nueva; (c) se mantienen tal cual. Ver `IMAGENES_A_REVISAR.md`.
- [ ] **Reemplazar fotos cortadas de origen** (ver [`IMAGENES_A_REVISAR.md`](IMAGENES_A_REVISAR.md)). Es la mejora visual que más falta: el recorte ya viene en la foto original y no se puede revertir por software.
- [ ] **Secciones por producto.** El original solo guarda el rubro por página (ej. "LACTEOS / FIAMBRES Y EMBUTIDOS"), por lo que hay productos bajo un rubro equivocado (ej. pág. 6: pastas El Sol bajo "LACTEOS"). Agregar campo `rubro` a cada producto en `data/productos.json` y paginar por rubro.
- [ ] **Corregir nombres truncados** del original (ej. cód. 428963 "PASTA DE MANI C/SAL MARINA (12U X").

## Media
- [ ] Portada (opcionales propuestos, no aplicados): fondo gris muy claro en la franja de contacto; etiqueta "EDICIÓN NOVIEMBRE 2026"; subtítulo en dos pesos. Probado y descartado: rebalanceo vertical + rombo separador (v2.12), marca de agua del isotipo (v2.10).
- [ ] Índice / tabla de contenidos con rubros y página (y hipervínculos).
- [ ] Portadas de rubro (una hoja de separación por categoría).
- [ ] Marcadores (bookmarks) del PDF por rubro, para navegar desde el celular.
- [ ] Botón/enlace de WhatsApp en el pie.
- [ ] Unificar mayúsculas/abreviaturas en nombres ("LIMP LIQ CRIST…").
- [ ] Fotos con fondo transparente o uniforme (hoy hay fondos blancos con sombras leves).

## Baja
- [ ] Versión liviana (≈5 MB) para WhatsApp y versión alta calidad para imprimir.
- [x] (HECHO v4.87–v4.89, falta cargar precios) Versión con precios. Ver [`CATALOGO_CON_PRECIOS.md`](CATALOGO_CON_PRECIOS.md).
- [ ] Cargar precios reales en `data/precios.csv` (idealmente desde un export de Chess ERP).
- [ ] Bloque de condiciones comerciales en las hojas con espacio libre (solo con precios). Ver [`HOJAS_CON_ESPACIO.md`](HOJAS_CON_ESPACIO.md).
- [ ] Línea "x bulto" en la tarjeta (precio unitario × unidades del nombre).
- [ ] Fecha de vigencia de precios en la portada de la versión con precios.
- [ ] Generar el catálogo directamente desde Chess ERP / Google Sheets.
