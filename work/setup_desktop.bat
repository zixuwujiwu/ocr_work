@echo off
chcp 65001 >nul
title 设置桌面快捷方式

echo ========================================
echo    截图文字识别工具 - 桌面快捷方式设置
echo ========================================
echo.

REM 获取脚本所在目录
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

echo 📋 正在设置桌面快捷方式...
echo.

REM 检查Python环境
echo 🔍 检查Python环境...
if not exist "venv\Scripts\python.exe" (
    echo ❌ 错误：未找到虚拟环境
    echo 请先运行以下命令安装依赖：
    echo python -m venv venv
    echo venv\Scripts\activate
    echo pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

echo ✅ Python环境检查通过
echo.

REM 创建图标
echo 🎨 创建程序图标...
"venv\Scripts\python.exe" create_icon.py
if errorlevel 1 (
    echo ❌ 创建图标失败
    pause
    exit /b 1
)
echo.

REM 创建快捷方式
echo 📋 创建桌面快捷方式...
"venv\Scripts\python.exe" create_desktop_shortcut.py
if errorlevel 1 (
    echo ❌ 创建快捷方式失败
    pause
    exit /b 1
)
echo.

echo ========================================
echo 🎉 设置完成！
echo ========================================
echo.
echo 现在你可以：
echo • 双击桌面上的 "截图文字识别工具" 图标启动程序
echo • 在开始菜单中找到 "截图文字识别工具" 文件夹
echo • 使用 Windows 搜索功能搜索 "截图文字识别工具"
echo.
echo 或者直接双击 "启动截图OCR工具.bat" 文件启动程序
echo.

pause


