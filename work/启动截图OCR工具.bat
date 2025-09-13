@echo off
chcp 65001 >nul

REM 获取脚本所在目录
set "SCRIPT_DIR=%~dp0"

REM 切换到脚本目录
cd /d "%SCRIPT_DIR%"

REM 检查虚拟环境是否存在
if not exist "venv\Scripts\python.exe" (
    echo 错误：未找到虚拟环境，请先运行 setup.bat 安装依赖
    echo.
    pause
    exit /b 1
)

REM 启动程序（无控制台窗口）
start /b "" "venv\Scripts\python.exe" run.py

REM 立即退出批处理，不等待程序结束
exit /b 0
