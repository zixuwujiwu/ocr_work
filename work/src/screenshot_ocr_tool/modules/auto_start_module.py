"""
自启动管理模块

负责管理应用程序的开机自启动功能。
"""

import logging
import os
import sys
from pathlib import Path
from typing import Optional
import winreg


class AutoStartModule:
    """自启动管理模块"""
    
    def __init__(self, app_name: str = "ScreenshotOCR"):
        """
        初始化自启动管理模块
        
        Args:
            app_name: 应用程序名称
        """
        self.logger = logging.getLogger(__name__)
        self.app_name = app_name
        self.registry_key = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Run"
    
    def is_auto_start_enabled(self) -> bool:
        """
        检查是否已启用自启动
        
        Returns:
            是否已启用自启动
        """
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.registry_key) as key:
                try:
                    value, _ = winreg.QueryValueEx(key, self.app_name)
                    return bool(value)
                except FileNotFoundError:
                    return False
                    
        except Exception as e:
            self.logger.error(f"检查自启动状态失败: {e}")
            return False
    
    def enable_auto_start(self) -> bool:
        """
        启用自启动
        
        Returns:
            是否启用成功
        """
        try:
            # 获取当前可执行文件路径
            exe_path = self._get_executable_path()
            if not exe_path:
                self.logger.error("无法获取可执行文件路径")
                return False
            
            # 写入注册表
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.registry_key, 0, winreg.KEY_SET_VALUE) as key:
                winreg.SetValueEx(key, self.app_name, 0, winreg.REG_SZ, exe_path)
            
            self.logger.info(f"自启动已启用: {exe_path}")
            return True
            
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
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.registry_key, 0, winreg.KEY_SET_VALUE) as key:
                try:
                    winreg.DeleteValue(key, self.app_name)
                    self.logger.info("自启动已禁用")
                    return True
                except FileNotFoundError:
                    # 如果键不存在，说明已经禁用
                    self.logger.info("自启动已经是禁用状态")
                    return True
                    
        except Exception as e:
            self.logger.error(f"禁用自启动失败: {e}")
            return False
    
    def set_auto_start(self, enabled: bool) -> bool:
        """
        设置自启动状态
        
        Args:
            enabled: 是否启用自启动
            
        Returns:
            是否设置成功
        """
        if enabled:
            return self.enable_auto_start()
        else:
            return self.disable_auto_start()
    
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
            
            # 如果是Python脚本
            script_path = os.path.abspath(sys.argv[0])
            
            # 检查是否是run.py
            if script_path.endswith('run.py'):
                # 使用python.exe运行run.py
                python_exe = sys.executable
                return f'"{python_exe}" "{script_path}"'
            
            # 其他情况
            return script_path
            
        except Exception as e:
            self.logger.error(f"获取可执行文件路径失败: {e}")
            return None
    
    def get_auto_start_path(self) -> Optional[str]:
        """
        获取当前自启动路径
        
        Returns:
            自启动路径，如果未设置则返回None
        """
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
            path = self.get_auto_start_path()
            if not path:
                return False
            
            # 处理带引号的路径 - 支持多个引号包围的路径
            import shlex
            try:
                # 使用shlex解析命令行参数
                parsed_args = shlex.split(path)
                if len(parsed_args) >= 2:
                    # 检查Python解释器和脚本文件
                    python_exe = parsed_args[0]
                    script_file = parsed_args[1]
                    return os.path.exists(python_exe) and os.path.exists(script_file)
                else:
                    # 单个路径
                    clean_path = parsed_args[0] if parsed_args else path
                    return os.path.exists(clean_path)
            except ValueError:
                # 如果shlex解析失败，使用简单方法
                if path.startswith('"') and path.endswith('"'):
                    path = path[1:-1]
                return os.path.exists(path)
            
        except Exception as e:
            self.logger.error(f"检查自启动路径有效性失败: {e}")
            return False
    
    def fix_auto_start_path(self) -> bool:
        """
        修复自启动路径
        
        Returns:
            是否修复成功
        """
        try:
            if not self.is_auto_start_enabled():
                return True
            
            if self.is_auto_start_path_valid():
                return True
            
            # 重新设置正确的路径
            return self.enable_auto_start()
            
        except Exception as e:
            self.logger.error(f"修复自启动路径失败: {e}")
            return False

