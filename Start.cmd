@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -File "%~dp0render.ps1"
pause
