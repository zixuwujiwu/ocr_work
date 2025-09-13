#!/usr/bin/env python3
"""
无控制台启动器

用于启动截图文字识别工具，不显示控制台窗口。
"""

import sys
import os
import subprocess
import ctypes
from pathlib import Path


def hide_console():
    """隐藏控制台窗口"""
    try:
        # 获取控制台窗口句柄
        console_window = ctypes.windll.kernel32.GetConsoleWindow()
        if console_window:
            # 隐藏控制台窗口
            ctypes.windll.user32.ShowWindow(console_window, 0)  # SW_HIDE
    except:
        pass


def main():
    """主函数"""
    try:
        # 隐藏控制台窗口
        hide_console()
        
        # 获取脚本所在目录
        script_dir = Path(__file__).parent.absolute()
        
        # 切换到脚本目录
        os.chdir(script_dir)
        
        # 检查虚拟环境
        python_path = script_dir / "venv" / "Scripts" / "python.exe"
        if not python_path.exists():
            # 显示错误对话框
            ctypes.windll.user32.MessageBoxW(
                0, 
                "错误：未找到虚拟环境，请先运行 setup.bat 安装依赖", 
                "截图文字识别工具", 
                0x10  # MB_ICONERROR
            )
            return 1
        
        # 启动主程序
        run_script = script_dir / "run.py"
        if not run_script.exists():
            ctypes.windll.user32.MessageBoxW(
                0, 
                "错误：未找到 run.py 文件", 
                "截图文字识别工具", 
                0x10  # MB_ICONERROR
            )
            return 1
        
        # 使用subprocess启动，不显示控制台
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startupinfo.wShowWindow = subprocess.SW_HIDE
        
        process = subprocess.Popen(
            [str(python_path), str(run_script)],
            startupinfo=startupinfo,
            creationflags=subprocess.CREATE_NO_WINDOW
        )
        
        # 等待进程结束
        process.wait()
        return process.returncode
        
    except Exception as e:
        # 显示错误对话框
        try:
            ctypes.windll.user32.MessageBoxW(
                0, 
                f"启动失败：{str(e)}", 
                "截图文字识别工具", 
                0x10  # MB_ICONERROR
            )
        except:
            pass
        return 1


if __name__ == "__main__":
    sys.exit(main())


