"""
启动管理模块

负责管理应用程序的开机自启动功能，支持注册表和快捷方式两种方式。
"""

import logging
import os
import sys
from pathlib import Path
from typing import Optional
import winreg
import win32com.client


class StartupManager:
    """启动管理器"""
    
    def __init__(self, app_name: str = "ScreenshotOCR"):
        """
        初始化启动管理器
        
        Args:
            app_name: 应用程序名称
        """
        self.logger = logging.getLogger(__name__)
        self.app_name = app_name
        self.registry_key = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Run"
        
        # 启动文件夹路径
        self.startup_folder = os.path.join(
            os.path.expanduser("~"), 
            "AppData", "Roaming", "Microsoft", "Windows", 
            "Start Menu", "Programs", "Startup"
        )
        self.shortcut_path = os.path.join(self.startup_folder, f"{app_name}.lnk")
    
    def is_auto_start_enabled(self) -> bool:
        """
        检查是否已启用自启动
        
        Returns:
            是否已启用自启动
        """
        # 检查注册表方式
        registry_enabled = self._is_registry_enabled()
        
        # 检查快捷方式方式
        shortcut_enabled = self._is_shortcut_enabled()
        
        return registry_enabled or shortcut_enabled
    
    def _is_registry_enabled(self) -> bool:
        """检查注册表自启动是否启用"""
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.registry_key) as key:
                try:
                    value, _ = winreg.QueryValueEx(key, self.app_name)
                    return bool(value)
                except FileNotFoundError:
                    return False
                    
        except Exception as e:
            self.logger.error(f"检查注册表自启动状态失败: {e}")
            return False
    
    def _is_shortcut_enabled(self) -> bool:
        """检查快捷方式自启动是否启用"""
        try:
            return os.path.exists(self.shortcut_path)
        except Exception as e:
            self.logger.error(f"检查快捷方式自启动状态失败: {e}")
            return False
    
    def enable_auto_start(self) -> bool:
        """
        启用自启动（优先使用快捷方式方式）
        
        Returns:
            是否启用成功
        """
        try:
            # 先清理注册表方式
            self._disable_registry_autostart()
            
            # 使用快捷方式方式
            return self._enable_shortcut_autostart()
            
        except Exception as e:
            self.logger.error(f"启用自启动失败: {e}")
            return False
    
    def disable_auto_start(self) -> bool:
        """
        禁用自启动
        
        Returns:
            是否禁用成功
        """
        try:
            # 禁用注册表方式
            registry_success = self._disable_registry_autostart()
            
            # 禁用快捷方式方式
            shortcut_success = self._disable_shortcut_autostart()
            
            return registry_success and shortcut_success
            
        except Exception as e:
            self.logger.error(f"禁用自启动失败: {e}")
            return False
    
    def _enable_shortcut_autostart(self) -> bool:
        """启用快捷方式自启动"""
        try:
            # 获取可执行文件路径
            exe_path = self._get_executable_path()
            if not exe_path:
                self.logger.error("无法获取可执行文件路径")
                return False
            
            # 确保启动文件夹存在
            os.makedirs(self.startup_folder, exist_ok=True)
            
            # 创建快捷方式
            shell = win32com.client.Dispatch("WScript.Shell")
            shortcut = shell.CreateShortCut(self.shortcut_path)
            
            # 设置快捷方式属性 - 优先使用简化版本的VBS脚本
            silent_simple_vbs_path = os.path.join(os.path.dirname(exe_path), "启动截图OCR工具_静默_简化.vbs")
            simple_vbs_path = os.path.join(os.path.dirname(exe_path), "启动截图OCR工具_简化.vbs")
            silent_vbs_path = os.path.join(os.path.dirname(exe_path), "启动截图OCR工具_静默.vbs")
            vbs_path = os.path.join(os.path.dirname(exe_path), "启动截图OCR工具.vbs")
            
            if os.path.exists(silent_simple_vbs_path):
                # 使用简化版静默VBS脚本启动（完全隐藏控制台）
                shortcut.Targetpath = "wscript.exe"
                shortcut.Arguments = f'"{silent_simple_vbs_path}"'
            elif os.path.exists(simple_vbs_path):
                # 使用简化版VBS脚本启动
                shortcut.Targetpath = "wscript.exe"
                shortcut.Arguments = f'"{simple_vbs_path}"'
            elif os.path.exists(silent_vbs_path):
                # 使用静默VBS脚本启动（完全隐藏控制台）
                shortcut.Targetpath = "wscript.exe"
                shortcut.Arguments = f'"{silent_vbs_path}"'
            elif os.path.exists(vbs_path):
                # 使用普通VBS脚本启动
                shortcut.Targetpath = "wscript.exe"
                shortcut.Arguments = f'"{vbs_path}"'
            elif exe_path.endswith('.py'):
                # 如果是Python脚本，需要找到Python解释器
                python_exe = sys.executable
                shortcut.Targetpath = python_exe
                shortcut.Arguments = f'"{exe_path}" --autostart'
            else:
                # 如果是可执行文件
                shortcut.Targetpath = exe_path
                shortcut.Arguments = "--autostart"
            
            shortcut.WorkingDirectory = os.path.dirname(exe_path)
            shortcut.Description = "桌面截图文字识别工具"
            shortcut.IconLocation = shortcut.Targetpath
            
            # 保存快捷方式
            shortcut.save()
            
            self.logger.info(f"快捷方式自启动已启用: {self.shortcut_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"启用快捷方式自启动失败: {e}")
            return False
    
    def _disable_shortcut_autostart(self) -> bool:
        """禁用快捷方式自启动"""
        try:
            if os.path.exists(self.shortcut_path):
                os.remove(self.shortcut_path)
                self.logger.info("快捷方式自启动已禁用")
                return True
            else:
                self.logger.info("快捷方式自启动已经是禁用状态")
                return True
                
        except Exception as e:
            self.logger.error(f"禁用快捷方式自启动失败: {e}")
            return False
    
    def _enable_registry_autostart(self) -> bool:
        """启用注册表自启动"""
        try:
            # 获取可执行文件路径
            exe_path = self._get_executable_path()
            if not exe_path:
                self.logger.error("无法获取可执行文件路径")
                return False
            
            # 写入注册表
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.registry_key, 0, winreg.KEY_SET_VALUE) as key:
                winreg.SetValueEx(key, self.app_name, 0, winreg.REG_SZ, exe_path)
            
            self.logger.info(f"注册表自启动已启用: {exe_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"启用注册表自启动失败: {e}")
            return False
    
    def _disable_registry_autostart(self) -> bool:
        """禁用注册表自启动"""
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.registry_key, 0, winreg.KEY_SET_VALUE) as key:
                try:
                    winreg.DeleteValue(key, self.app_name)
                    self.logger.info("注册表自启动已禁用")
                    return True
                except FileNotFoundError:
                    # 如果键不存在，说明已经禁用
                    self.logger.info("注册表自启动已经是禁用状态")
                    return True
                    
        except Exception as e:
            self.logger.error(f"禁用注册表自启动失败: {e}")
            return False
    
    def _get_executable_path(self) -> Optional[str]:
        """
        获取可执行文件路径
        
        Returns:
            可执行文件路径
        """
        try:
            # 如果是打包后的exe文件
            if getattr(sys, 'frozen', False):
                return sys.executable
            
            # 如果是Python脚本，直接返回run.py的路径
            current_dir = os.path.dirname(os.path.abspath(__file__))
            # 从当前文件路径向上找到项目根目录
            project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_dir)))
            run_py_path = os.path.join(project_root, 'run.py')
            
            if os.path.exists(run_py_path):
                return run_py_path
            
            # 如果找不到run.py，尝试使用sys.argv[0]
            script_path = os.path.abspath(sys.argv[0])
            if script_path.endswith('run.py'):
                return script_path
            
            # 最后尝试当前目录下的run.py
            current_run_py = os.path.join(os.getcwd(), 'run.py')
            if os.path.exists(current_run_py):
                return current_run_py
            
            return None
            
        except Exception as e:
            self.logger.error(f"获取可执行文件路径失败: {e}")
            return None
    
    def get_auto_start_path(self) -> Optional[str]:
        """
        获取当前自启动路径
        
        Returns:
            自启动路径，如果未设置则返回None
        """
        # 优先检查快捷方式
        if self._is_shortcut_enabled():
            try:
                # 读取快捷方式的实际目标
                shell = win32com.client.Dispatch("WScript.Shell")
                shortcut = shell.CreateShortCut(self.shortcut_path)
                target_path = shortcut.Targetpath
                arguments = shortcut.Arguments
                
                # 组合完整的启动命令
                if arguments:
                    return f"{target_path} {arguments}"
                else:
                    return target_path
                    
            except Exception as e:
                self.logger.error(f"读取快捷方式内容失败: {e}")
                return self.shortcut_path
        
        # 检查注册表
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.registry_key) as key:
                try:
                    value, _ = winreg.QueryValueEx(key, self.app_name)
                    return value
                except FileNotFoundError:
                    return None
                    
        except Exception as e:
            self.logger.error(f"获取自启动路径失败: {e}")
            return None
    
    def is_auto_start_path_valid(self) -> bool:
        """
        检查自启动路径是否有效
        
        Returns:
            路径是否有效
        """
        try:
            # 检查快捷方式
            if self._is_shortcut_enabled():
                return os.path.exists(self.shortcut_path)
            
            # 检查注册表路径
            path = self.get_auto_start_path()
            if not path:
                return False
            
            # 处理带引号的路径
            import shlex
            try:
                parsed_args = shlex.split(path)
                if len(parsed_args) >= 2:
                    python_exe = parsed_args[0]
                    script_file = parsed_args[1]
                    return os.path.exists(python_exe) and os.path.exists(script_file)
                else:
                    clean_path = parsed_args[0] if parsed_args else path
                    return os.path.exists(clean_path)
            except ValueError:
                if path.startswith('"') and path.endswith('"'):
                    path = path[1:-1]
                return os.path.exists(path)
            
        except Exception as e:
            self.logger.error(f"检查自启动路径有效性失败: {e}")
            return False
    
    def get_auto_start_type(self) -> str:
        """
        获取自启动类型
        
        Returns:
            自启动类型：'shortcut', 'registry', 'none'
        """
        if self._is_shortcut_enabled():
            return 'shortcut'
        elif self._is_registry_enabled():
            return 'registry'
        else:
            return 'none'

