#!/usr/bin/env python3
"""
创建桌面快捷方式脚本

用于在桌面上创建程序启动快捷方式。
"""

import os
import sys
import win32com.client
from pathlib import Path


def create_desktop_shortcut():
    """创建桌面快捷方式"""
    try:
        # 获取当前脚本目录
        current_dir = Path(__file__).parent.absolute()
        
        # VBS启动器路径
        vbs_file = current_dir / "启动截图OCR工具.vbs"
        
        # 检查VBS文件是否存在
        if not vbs_file.exists():
            print(f"错误：未找到VBS启动器 {vbs_file}")
            return False
        
        # 获取桌面路径
        desktop = Path.home() / "Desktop"
        
        # 快捷方式路径
        shortcut_path = desktop / "截图文字识别工具.lnk"
        
        # 创建快捷方式
        shell = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(str(shortcut_path))
        
        # 设置快捷方式属性
        shortcut.Targetpath = str(vbs_file)
        shortcut.WorkingDirectory = str(current_dir)
        shortcut.Description = "截图文字识别工具 - 快速启动"
        
        # 设置图标（如果有的话）
        icon_path = current_dir / "icon.ico"
        if icon_path.exists():
            shortcut.IconLocation = str(icon_path)
        
        # 保存快捷方式
        shortcut.save()
        
        print(f"✅ 桌面快捷方式已创建：{shortcut_path}")
        print(f"📁 目标文件：{vbs_file}")
        print(f"📂 工作目录：{current_dir}")
        
        return True
        
    except Exception as e:
        print(f"❌ 创建桌面快捷方式失败：{e}")
        return False


def create_start_menu_shortcut():
    """创建开始菜单快捷方式"""
    try:
        # 获取当前脚本目录
        current_dir = Path(__file__).parent.absolute()
        
        # VBS启动器路径
        vbs_file = current_dir / "启动截图OCR工具.vbs"
        
        # 获取开始菜单程序文件夹
        start_menu = Path.home() / "AppData" / "Roaming" / "Microsoft" / "Windows" / "Start Menu" / "Programs"
        start_menu.mkdir(parents=True, exist_ok=True)
        
        # 创建程序文件夹
        app_folder = start_menu / "截图文字识别工具"
        app_folder.mkdir(exist_ok=True)
        
        # 快捷方式路径
        shortcut_path = app_folder / "截图文字识别工具.lnk"
        
        # 创建快捷方式
        shell = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(str(shortcut_path))
        
        # 设置快捷方式属性
        shortcut.Targetpath = str(vbs_file)
        shortcut.WorkingDirectory = str(current_dir)
        shortcut.Description = "截图文字识别工具"
        
        # 设置图标（如果有的话）
        icon_path = current_dir / "icon.ico"
        if icon_path.exists():
            shortcut.IconLocation = str(icon_path)
        
        # 保存快捷方式
        shortcut.save()
        
        print(f"✅ 开始菜单快捷方式已创建：{shortcut_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ 创建开始菜单快捷方式失败：{e}")
        return False


def main():
    """主函数"""
    print("🚀 正在创建程序快捷方式...")
    print()
    
    # 检查是否安装了pywin32
    try:
        import win32com.client
    except ImportError:
        print("❌ 错误：未安装 pywin32 模块")
        print("请运行以下命令安装：")
        print("pip install pywin32")
        return False
    
    success = True
    
    # 创建桌面快捷方式
    print("📋 创建桌面快捷方式...")
    if not create_desktop_shortcut():
        success = False
    
    print()
    
    # 创建开始菜单快捷方式
    print("📋 创建开始菜单快捷方式...")
    if not create_start_menu_shortcut():
        success = False
    
    print()
    
    if success:
        print("🎉 所有快捷方式创建成功！")
        print()
        print("现在你可以：")
        print("• 双击桌面上的 '截图文字识别工具' 图标启动程序")
        print("• 在开始菜单中找到 '截图文字识别工具' 文件夹")
        print("• 使用 Windows 搜索功能搜索 '截图文字识别工具'")
    else:
        print("⚠️ 部分快捷方式创建失败，请检查错误信息")
    
    return success


if __name__ == "__main__":
    main()
    input("\n按回车键退出...")
