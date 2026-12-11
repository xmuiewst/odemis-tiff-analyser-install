@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul 2>&1
title ODEMIS TIFF Analyser - 卸载
cd /d "%~dp0"

echo.
echo  将删除虚拟环境 .venv 与桌面快捷方式
echo.
choice /C YN /N /M "  确认卸载？[Y/N] "
if errorlevel 2 exit /b 0

if exist ".venv" (
    rmdir /s /q ".venv"
    echo   已删除 .venv
)

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$p=[Environment]::GetFolderPath('Desktop')+'\ODEMIS TIFF Analyser.lnk';" ^
  "if (Test-Path $p) { Remove-Item $p -Force; '  已删除桌面快捷方式' }" >nul 2>&1

echo.
echo  卸载完成。程序源码仍保留在本目录，可重新运行 install.bat 安装。
echo.
pause
