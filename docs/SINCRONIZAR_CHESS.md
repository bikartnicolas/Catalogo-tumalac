# Catálogo con precios de Chess en Windows

El sincronizador consulta la Lista Genérica (Lista 1) cada minuto. Cuando cambia
un importe aplicable, genera un PDF nuevo. Cada hora copia el último PDF
generado a Descargas con el nombre `Catalogo_TUMALAC_CON_PRECIOS.pdf`. La
primera copia se genera durante la instalación.

## Instalación

1. Cloná este repositorio completo en la PC donde querés guardar el PDF.
2. Instalá Python 3 con el lanzador `py`.
3. En PowerShell, desde la raíz del repositorio, ejecutá:

   ```powershell
   .\instalar-catalogo-chess.ps1 -EnvChess 'C:\ruta\sistema-precios\scripts\.env'
   ```

El instalador reutiliza las variables `CHESS_USER` y `CHESS_PASS` del archivo
local que usa `sistema-precios`. El catálogo se actualiza por la API de Chess.
Guardá el archivo de credenciales fuera del repositorio.

La tarea `TumalacCatalogoChess` corre en la sesión de Windows del usuario.
Los registros quedan en `%LOCALAPPDATA%\Tumalac\CatalogoChess\sincronizacion.log`.
Si Chess falla o un artículo queda sin precio vigente, se conserva la última
copia válida. Si el PDF está abierto y Windows bloquea su reemplazo, la copia
se reintenta en la próxima consulta.

## Límite de consultas de Chess (error 429)

Chess acepta alrededor de **una consulta cada minuto y medio** con este usuario;
si se le pide más, responde `HTTP 429` y la consulta se pierde. El sincronizador
está armado alrededor de ese límite:

- **Una consulta cada 100 segundos.** Normalmente es la lista de precios, así
  que el catálogo refleja un cambio de precio en menos de 2 minutos.
- **Artículos de a un lote.** Los datos de artículo (pesable / anulado) se
  refrescan una vez por día, de a un lote de 100 por vuelta, alternando con los
  precios (mientras dura la descarga, los precios se consultan cada ~3 minutos).
  El avance se guarda en `articulos_parcial.json`: si la PC se apaga o Chess
  corta, se retoma desde el último lote. Mientras tanto se usa la última lista
  completa (`articulos.json`), o la copia inicial del repositorio
  (`data/chess/articulos.json`) si la caché está vacía.
- **Artículos nuevos al instante.** Si un código del catálogo tiene precio en
  Chess pero no está en la lista guardada, se pide su ficha sola en la vuelta
  siguiente, sin esperar a la descarga diaria.
- **Reintentos.** En la primera sincronización (`--una-vez`, la que corre el
  instalador) se reintenta ante 429, errores 5xx o cortes de red esperando 30,
  60 y 120 s (o lo que indique Chess en `Retry-After`). Si la sesión vence
  (401), vuelve a loguearse solo.
- El log registra cada lote descargado y el código HTTP de cada falla.

**Usar este usuario de Chess solo para el catálogo.** Cualquier otro programa o
script que consulte la API con el mismo usuario comparte el límite y hace que
lleguen 429.

Después de actualizar el repositorio (`git pull`), reiniciá la tarea para que
tome el cambio:
`Stop-ScheduledTask -TaskName TumalacCatalogoChess; Start-ScheduledTask -TaskName TumalacCatalogoChess`.

Para quitar la tarea, ejecutá
`Unregister-ScheduledTask -TaskName TumalacCatalogoChess -Confirm:$false`
en PowerShell.
