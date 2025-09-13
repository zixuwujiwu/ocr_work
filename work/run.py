#!/usr/bin/env python3
"""
启动脚本

用于启动截图文字识别工具。
支持自启动模式，开机自启动时自动关闭窗口。
"""

import sys
import os

# 添加src目录到Python路径
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.insert(0, src_dir)

# 导入单实例管理器
from screenshot_ocr_tool.utils.single_instance import SingleInstanceManager

def is_autostart_mode():
    """检查是否为自启动模式"""
    # 检查命令行参数
    if '--autostart' in sys.argv:
        return True
    
    # 检查环境变量
    if os.environ.get('SCREENSHOT_OCR_AUTOSTART') == '1':
        return True
    
    # 检查是否从启动文件夹启动
    try:
        import psutil
        current_process = psutil.Process()
        parent_process = current_process.parent()
        
        # 如果父进程是explorer.exe，可能是自启动
        if parent_process and 'explorer' in parent_process.name().lower():
            return True
    except:
        pass
    
    return False

if __name__ == "__main__":
    # 隐藏控制台窗口（所有模式）
    try:
        import ctypes
        import ctypes.wintypes
        
        # 获取控制台窗口句柄
        console_window = ctypes.windll.kernel32.GetConsoleWindow()
        if console_window:
            # 隐藏控制台窗口
            ctypes.windll.user32.ShowWindow(console_window, 0)  # SW_HIDE
    except:
        pass
    
    # 创建单实例管理器
    single_instance = SingleInstanceManager()
    
    # 先尝试创建锁文件
    if not single_instance.create_lock():
        # 程序已在运行，发送激活信号（静默模式）
        running_pid = single_instance.get_running_pid()
        if running_pid:
            single_instance.send_activation_signal(running_pid)
        
        # 退出当前实例
        sys.exit(0)
    
    # 检查是否为自启动模式
    if is_autostart_mode():
        # 设置环境变量，让主程序知道这是自启动模式
        os.environ['SCREENSHOT_OCR_AUTOSTART'] = '1'
    
    try:
        from screenshot_ocr_tool.main import main
        main()
    except ImportError as e:
        print(f"导入错误: {e}")
        print("请确保已安装所有依赖包")
        single_instance.remove_lock()
        sys.exit(1)
    except Exception as e:
        print(f"启动失败: {e}")
        single_instance.remove_lock()
        sys.exit(1)
    finally:
        # 确保清理锁文件
        single_instance.remove_lock()


