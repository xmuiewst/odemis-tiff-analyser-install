@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul 2>&1
title ODEMIS TIFF Analyser - 安装
cd /d "%~dp0"

echo.
echo  ============================================================
echo    ODEMIS TIFF Analyser  安装程序
echo  ============================================================
echo.

set "PYEXE="
for %%P in ("py -3" "python") do (
    if not defined PYEXE (
        %%~P -c "import sys; sys.exit(0 if sys.version_info>=(3,11) else 1)" >nul 2>&1
        if not errorlevel 1 set "PYEXE=%%~P"
    )
)

if not defined PYEXE (
    echo  [错误] 没有找到 Python 3.11 或更高版本
    echo.
    echo  请先安装 Python：
    echo      https://www.python.org/downloads/
    echo.
    echo  安装时务必勾选 "Add python.exe to PATH"，然后重新运行本脚本。
    echo.
    pause
    exit /b 1
)

echo  [1/4] 找到 Python
%PYEXE% --version
echo.

echo  [2/4] 创建虚拟环境 .venv
if exist ".venv\Scripts\python.exe" (
    echo        已存在，跳过
) else (
    %PYEXE% -m venv .venv
    if errorlevel 1 (
        echo.
        echo  [错误] 创建虚拟环境失败
        pause
        exit /b 1
    )
    echo        完成
)
echo.

echo  [3/4] 安装依赖（约 2-5 分钟，请耐心等待）
echo.
".venv\Scripts\python.exe" -m pip install --upgrade pip --quiet --disable-pip-version-check
".venv\Scripts\python.exe" -m pip install -r requirements.txt --disable-pip-version-check
if errorlevel 1 (
    echo.
    echo  [错误] 依赖安装失败
    echo        常见原因：网络不通，可改用国内镜像重试：
    echo        .venv\Scripts\python.exe -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    pause
    exit /b 1
)
echo.
echo        依赖安装完成
echo.

echo  [4/4] 创建快捷方式
powershell -NoProfile -ExecutionPolicy Bypass -Command "$w=New-Object -ComObject WScript.Shell; $l=$w.CreateShortcut([Environment]::GetFolderPath('Desktop')+'\ODEMIS TIFF Analyser.lnk'); $l.TargetPath='%CD%\run.bat'; $l.WorkingDirectory='%CD%'; $l.Description='ODEMIS CL spectral TIFF analyser'; $l.IconLocation='%CD%\assets\app.ico'; $l.Save()" >nul 2>&1
if errorlevel 1 (
    echo        快捷方式创建失败（不影响使用，可双击 run.bat 启动）
) else (
    echo        桌面快捷方式已创建
)
echo.

echo  ============================================================
echo    安装完成
echo  ============================================================
echo.
echo    启动方式：双击桌面快捷方式，或运行 run.bat
echo    卸载方式：运行 uninstall.bat
echo.
choice /C YN /N /M "  现在启动程序？[Y/N] "
if errorlevel 2 goto :end
start "" ".venv\Scripts\pythonw.exe" app.py
:end
echo.
pause