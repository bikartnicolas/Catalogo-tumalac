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

Para quitar la tarea, ejecutá
`Unregister-ScheduledTask -TaskName TumalacCatalogoChess -Confirm:$false`
en PowerShell.
