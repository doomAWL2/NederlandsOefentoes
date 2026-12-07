@echo off
chcp 65001 >nul
title Oefentoets bouwen
cd /d "%~dp0"

echo === Benodigde pakketten installeren ===
python -m pip install --upgrade pyinstaller pywebview
if errorlevel 1 goto fout

echo === De webpagina kopieren en de exe bouwen ===
copy /Y "..\index.html" "index.html" >nul
python -m PyInstaller --noconfirm --onefile --windowed --name Oefentoets --add-data "index.html;." main.py
if errorlevel 1 goto fout

echo.
echo Klaar! De losse exe staat hier:
echo   %~dp0dist\Oefentoets.exe
echo.
pause
exit /b 0

:fout
echo.
echo Er ging iets mis. Controleer of Python is geinstalleerd (python.org, vink "Add python.exe to PATH" aan).
pause
exit /b 1
