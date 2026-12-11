# Catálogo web de TUMALAC

Este directorio contiene la versión web del catálogo publicado en Sites. Incluye la interfaz, las fotos, las ofertas, el carrito y el código del Worker. La base D1 de clientes vive en el alojamiento de Sites.

## Editar y comprobar

Desde este directorio, ejecutá los siguientes comandos con Node.js y `tar` disponibles.

```sh
node build.mjs
node --check dist/server/index.js
```

- `dist/index.html`, `dist/account.html` y `dist/style.css` contienen la interfaz.
- `dist/offers.mjs` define las promociones.
- `dist/app.mjs`, `dist/categories.mjs` y `dist/cart.mjs` manejan el catálogo, la clasificación y el carrito.
- `worker.mjs` y `accounts.mjs` contienen las rutas y la autenticación.
- `drizzle/` contiene las migraciones de D1.

El archivo `dist/server/index.js` se genera al ejecutar el build. Para llevar un cambio a la web pública, hay que publicarlo por separado en el proyecto existente de Sites después de revisarlo en GitHub.

Las fotos, el logo y los archivos de tipografía vienen en `medios.tar.gz`. El primer build los extrae a `dist/`. Si editás esos medios, actualizá el archivo con:

```sh
tar -czf medios.tar.gz -C dist photos logo.png fonts/dm-sans.woff2 fonts/space-grotesk.woff2
```
