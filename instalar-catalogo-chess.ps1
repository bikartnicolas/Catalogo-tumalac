param(
    [string]$EnvChess,
    [string]$Destino
)
$ErrorActionPreference = 'Stop'

if (-not $EnvChess) {
    $EnvChess = Read-Host 'Ruta completa de sistema-precios\scripts\.env'
}
$EnvChess = (Resolve-Path -LiteralPath $EnvChess).Path
if (-not $Destino) {
    $Descargas = (New-Object -ComObject Shell.Application).NameSpace('shell:Downloads').Self.Path
    $Destino = Join-Path $Descargas 'Catalogo_TUMALAC_CON_PRECIOS.pdf'
}
$Destino = [IO.Path]::GetFullPath($Destino)
$Python = (& py -3 -c "import sys; print(sys.executable)").Trim()
if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $Python)) {
    throw 'Instalá Python 3 para Windows y seleccioná el instalador de py.'
}
$Cache = Join-Path $env:LOCALAPPDATA 'Tumalac\CatalogoChess'
$Script = Join-Path $PSScriptRoot 'src\sincronizar_chess.py'

& $Python -m pip install reportlab pypdf pillow fonttools python-dotenv tzdata
if ($LASTEXITCODE -ne 0) { throw 'No se pudieron instalar las dependencias.' }

$Nombre = 'TumalacCatalogoChess'
# Si ya estaba instalada, se frena para que no compita con la primera sincronización
# (Chess corta con error 429 si recibe más de ~1 consulta por minuto y medio).
if (Get-ScheduledTask -TaskName $Nombre -ErrorAction SilentlyContinue) {
    Stop-ScheduledTask -TaskName $Nombre
}

Write-Host 'Primera sincronización con Chess. Puede tardar unos minutos.'
& $Python $Script --env $EnvChess --cache $Cache --destino $Destino --una-vez
if ($LASTEXITCODE -ne 0) { throw 'La primera sincronización falló. Revisá el error anterior.' }

$Identidad = [Security.Principal.WindowsIdentity]::GetCurrent().Name
$PythonW = Join-Path (Split-Path $Python) 'pythonw.exe'
$Argumentos = '"{0}" --env "{1}" --cache "{2}" --destino "{3}"' -f $Script, $EnvChess, $Cache, $Destino
$Accion = New-ScheduledTaskAction -Execute $PythonW -Argument $Argumentos -WorkingDirectory $PSScriptRoot
$Inicio = New-ScheduledTaskTrigger -AtLogOn -User $Identidad
$Usuario = New-ScheduledTaskPrincipal -UserId $Identidad -LogonType Interactive
$Opciones = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1)
Register-ScheduledTask -TaskName $Nombre -Action $Accion -Trigger $Inicio -Principal $Usuario -SettingsSet $Opciones -Force | Out-Null
Start-ScheduledTask -TaskName $Nombre
Write-Host "Catálogo listo en $Destino"
Write-Host "Para ver la actividad, abrí $Cache\sincronizacion.log"
