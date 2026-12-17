@echo off
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "V=%LOCALAPPDATA%\TumalacLista1\venv"
if not exist "%V%\Scripts\python.exe" (
  py -3.12 -m venv "%V%" || goto error
)
set "P=%V%\Scripts\python.exe"
"%P%" -m pip install -r requisitos.txt || goto error
"%P%" -m playwright install chromium || goto error
echo Autoriza Google y luego inicia sesion en Chess marcando Permanecer conectado.
echo Esta prueba puede publicar un PDF si cambian los precios.
"%P%" actualizar.py --instalar || goto error
set "APP=%CD%\actualizar.py"
powershell.exe -NoProfile -Command "$ErrorActionPreference='Stop'; $at=(Get-Date).Date.AddHours((Get-Date).Hour+1); $t=New-ScheduledTaskTrigger -Once -At $at -RepetitionInterval (New-TimeSpan -Hours 1); $a=New-ScheduledTaskAction -Execute ($env:V+'\Scripts\pythonw.exe') -Argument ('-X utf8 '+[char]34+$env:APP+[char]34); $s=New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 35); Register-ScheduledTask -TaskName 'TumalacLista1' -Trigger $t -Action $a -Settings $s -Force" || goto error
echo Tarea TumalacLista1 instalada. No muevas la carpeta.
pause
exit /b 0
:error
echo Error de instalacion. Revisa el mensaje anterior y %%LOCALAPPDATA%%\TumalacLista1\registro.log
pause
exit /b 1
