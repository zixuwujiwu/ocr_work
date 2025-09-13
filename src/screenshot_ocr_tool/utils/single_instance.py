"""
单实例管理器

确保程序只能运行一个实例，如果已有实例在运行，则激活现有窗口。
"""

import os
import sys
import tempfile
import logging
import psutil
from pathlib import Path
from typing import Optional


class SingleInstanceManager:
    """单实例管理器"""
    
    def __init__(self, app_name: str = "ScreenshotOCR"):
        """
        初始化单实例管理器
        
        Args:
            app_name: 应用程序名称，用于创建锁文件
        """
        self.app_name = app_name
        self.lock_file_path = Path(tempfile.gettempdir()) / f"{app_name}.lock"
        self.pid_file_path = Path(tempfile.gettempdir()) / f"{app_name}.pid"
        self.logger = logging.getLogger(__name__)
    
    def is_already_running(self) -> bool:
        """
        检查是否已有实例在运行
        
        Returns:
            如果已有实例在运行返回True，否则返回False
        """
        try:
            # 检查锁文件是否存在
            if not self.lock_file_path.exists():
                return False
            
            # 检查PID文件是否存在
            if not self.pid_file_path.exists():
                self._cleanup_lock_files()
                return False
            
            # 读取PID
            try:
                with open(self.pid_file_path, 'r') as f:
                    pid = int(f.read().strip())
            except (ValueError, FileNotFoundError):
                self._cleanup_lock_files()
                return False
            
            # 检查进程是否还在运行
            try:
                process = psutil.Process(pid)
                # 检查进程名称是否匹配
                if self.app_name.lower() in process.name().lower() or 'python' in process.name().lower():
                    # 检查命令行参数是否包含我们的程序
                    cmdline = ' '.join(process.cmdline())
                    if 'run.py' in cmdline or 'screenshot_ocr_tool' in cmdline:
                        self.logger.info(f"发现已运行的实例，PID: {pid}")
                        return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                # 进程不存在或无权限访问
                self._cleanup_lock_files()
                return False
            
            # 如果进程存在但不匹配，清理锁文件
            self._cleanup_lock_files()
            return False
            
        except Exception as e:
            self.logger.error(f"检查实例状态失败: {e}")
            return False
    
    def create_lock(self) -> bool:
        """
        创建锁文件
        
        Returns:
            如果创建成功返回True，否则返回False
        """
        try:
            # 检查锁文件是否已存在
            if self.lock_file_path.exists():
                # 检查PID是否有效
                try:
                    with open(self.lock_file_path, 'r') as f:
                        pid = int(f.read().strip())
                    
                    # 检查进程是否还在运行
                    try:
                        process = psutil.Process(pid)
                        cmdline = ' '.join(process.cmdline())
                        if 'run.py' in cmdline or 'screenshot_ocr_tool' in cmdline:
                            self.logger.info(f"发现已运行的实例，PID: {pid}")
                            return False
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        # 进程不存在，删除旧锁文件
                        self._cleanup_lock_files()
                except (ValueError, FileNotFoundError):
                    # 锁文件损坏，删除
                    self._cleanup_lock_files()
            
            # 创建锁文件
            with open(self.lock_file_path, 'w') as f:
                f.write(str(os.getpid()))
            
            # 创建PID文件
            with open(self.pid_file_path, 'w') as f:
                f.write(str(os.getpid()))
            
            self.logger.info(f"单实例锁已创建，PID: {os.getpid()}")
            return True
            
        except Exception as e:
            self.logger.error(f"创建锁文件失败: {e}")
            return False
    
    def remove_lock(self) -> None:
        """移除锁文件"""
        try:
            self._cleanup_lock_files()
            self.logger.info("单实例锁已移除")
        except Exception as e:
            self.logger.error(f"移除锁文件失败: {e}")
    
    def _cleanup_lock_files(self) -> None:
        """清理锁文件"""
        try:
            if self.lock_file_path.exists():
                self.lock_file_path.unlink()
            if self.pid_file_path.exists():
                self.pid_file_path.unlink()
        except Exception as e:
            self.logger.error(f"清理锁文件失败: {e}")
    
    def get_running_pid(self) -> Optional[int]:
        """
        获取正在运行的实例的PID
        
        Returns:
            正在运行的实例的PID，如果没有则返回None
        """
        try:
            if not self.pid_file_path.exists():
                return None
            
            with open(self.pid_file_path, 'r') as f:
                pid = int(f.read().strip())
            
            # 验证进程是否还在运行
            try:
                process = psutil.Process(pid)
                cmdline = ' '.join(process.cmdline())
                if 'run.py' in cmdline or 'screenshot_ocr_tool' in cmdline:
                    return pid
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
            
            return None
            
        except Exception as e:
            self.logger.error(f"获取运行实例PID失败: {e}")
            return None
    
    def send_activation_signal(self, pid: int) -> bool:
        """
        向指定PID发送激活信号
        
        Args:
            pid: 目标进程PID
            
        Returns:
            如果发送成功返回True，否则返回False
        """
        try:
            # 在Windows上，我们可以通过发送窗口消息来激活窗口
            # 这里我们创建一个简单的激活文件作为信号
            signal_file = Path(tempfile.gettempdir()) / f"{self.app_name}.activate"
            with open(signal_file, 'w') as f:
                f.write(str(os.getpid()))
            
            self.logger.info(f"已发送激活信号到PID: {pid}")
            return True
            
        except Exception as e:
            self.logger.error(f"发送激活信号失败: {e}")
            return False
    
    def check_activation_signal(self) -> bool:
        """
        检查是否有激活信号
        
        Returns:
            如果有激活信号返回True，否则返回False
        """
        try:
            signal_file = Path(tempfile.gettempdir()) / f"{self.app_name}.activate"
            if signal_file.exists():
                signal_file.unlink()  # 删除信号文件
                return True
            return False
        except Exception as e:
            self.logger.error(f"检查激活信号失败: {e}")
            return False
