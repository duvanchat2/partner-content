@echo off
rem Doble clic para instalar el motor de Creator OS en Windows.
rem Abre scripts\instalar-windows.ps1 sin cambiar la politica de PowerShell del equipo.
rem Para solo revisar (sin instalar nada): instalar-windows.bat -Revisar
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\instalar-windows.ps1" %*
echo.
pause
