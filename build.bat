@echo off
pyinstaller --noconfirm --clean --onefile --windowed --add-data "assets;assets" --collect-all periodictable --name PeriodicTable main.py
if errorlevel 1 exit /b %errorlevel%
echo Built dist\PeriodicTable.exe
