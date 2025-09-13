#!/usr/bin/env python3
"""
静默启动器

完全隐藏控制台窗口的启动脚本，用于开机自启动。
"""

import sys
import os
import subprocess
import ctypes
import ctypes.wintypes

def hide_console():
    """隐藏控制台窗口"""
    try:
        # 方法1：使用ctypes隐藏控制台
        console_window = ctypes.windll.kernel32.GetConsoleWindow()
        if console_window:
            ctypes.windll.user32.ShowWindow(console_window, 0)  # SW_HIDE
        
        # 方法2：设置控制台窗口为不可见
        try:
            import msvcrt
            # 重定向标准输入输出到空设备
            devnull = os.open(os.devnull, os.O_RDWR)
            os.dup2(devnull, 0)  # stdin
            os.dup2(devnull, 1)  # stdout
            os.dup2(devnull, 2)  # stderr
        except:
            pass
            
    except Exception:
        pass

def main():
    """主函数"""
    # 立即隐藏控制台
    hide_console()
    
    # 添加src目录到Python路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.join(current_dir, 'src')
    sys.path.insert(0, src_dir)
    
    try:
        # 导入并运行主程序
        from screenshot_ocr_tool.main import main
        main()
    except Exception as e:
        # 静默处理错误，不显示任何信息
        pass

if __name__ == "__main__":
    main()

