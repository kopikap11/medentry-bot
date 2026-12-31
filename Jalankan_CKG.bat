@echo off
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo [ERROR] Folder virtual environment ^(venv^) tidak ditemukan.
    echo Silakan lakukan instalasi terlebih dahulu sesuai panduan di PANDUAN_LOKAL.md.
    pause
    exit /b 1
)

"venv\Scripts\python.exe" main.py
if errorlevel 1 (
    echo.
    echo Terjadi error saat menjalankan program.
    pause
)

