@echo off
chcp 65001 >nul 2>&1
cd /d "%~dp0"
if not exist ".venv\Scripts\pythonw.exe" (
    echo.
    echo  尚未安装，请先双击 install.bat 完成安装。
    echo.
    pause
    exit /b 1
)
start "" ".venv\Scripts\pythonw.exe" app.py
