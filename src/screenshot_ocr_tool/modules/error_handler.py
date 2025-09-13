"""
错误处理模块

负责异常处理和用户提示。
"""

import logging
import traceback
from typing import Optional, Callable, Any
import tkinter as tk
from tkinter import messagebox


class ErrorHandler:
    """错误处理器"""
    
    def __init__(self):
        """初始化错误处理器"""
        self.logger = logging.getLogger(__name__)
        self.error_callbacks: list[Callable[[str, str], None]] = []
    
    def add_error_callback(self, callback: Callable[[str, str], None]) -> None:
        """
        添加错误回调函数
        
        Args:
            callback: 错误回调函数，参数为(错误信息, 详细信息)
        """
        self.error_callbacks.append(callback)
    
    def remove_error_callback(self, callback: Callable[[str, str], None]) -> None:
        """
        移除错误回调函数
        
        Args:
            callback: 要移除的回调函数
        """
        if callback in self.error_callbacks:
            self.error_callbacks.remove(callback)
    
    def handle_error(self, error: Exception, context: str = "", show_dialog: bool = True) -> None:
        """
        处理错误
        
        Args:
            error: 异常对象
            context: 错误上下文
            show_dialog: 是否显示错误对话框
        """
        error_msg = str(error)
        error_detail = traceback.format_exc()
        
        # 记录日志
        self.logger.error(f"{context}: {error_msg}")
        self.logger.debug(f"错误详情: {error_detail}")
        
        # 调用回调函数
        for callback in self.error_callbacks:
            try:
                callback(error_msg, error_detail)
            except Exception as e:
                self.logger.error(f"错误回调函数执行失败: {e}")
        
        # 显示错误对话框
        if show_dialog:
            self._show_error_dialog(context, error_msg)
    
    def _show_error_dialog(self, context: str, error_msg: str) -> None:
        """
        显示错误对话框
        
        Args:
            context: 错误上下文
            error_msg: 错误信息
        """
        try:
            # 创建隐藏的根窗口
            root = tk.Tk()
            root.withdraw()
            
            # 显示错误对话框
            title = "错误" if not context else f"错误 - {context}"
            messagebox.showerror(title, error_msg)
            
            # 销毁根窗口
            root.destroy()
            
        except Exception as e:
            self.logger.error(f"显示错误对话框失败: {e}")
    
    def handle_file_error(self, error: Exception, file_path: str, operation: str) -> None:
        """
        处理文件操作错误
        
        Args:
            error: 异常对象
            file_path: 文件路径
            operation: 操作类型
        """
        context = f"文件{operation}失败"
        error_msg = f"文件路径: {file_path}\n错误信息: {str(error)}"
        
        self.handle_error(error, context)
    
    def handle_ocr_error(self, error: Exception, image_path: Optional[str] = None) -> None:
        """
        处理OCR识别错误
        
        Args:
            error: 异常对象
            image_path: 图像路径
        """
        context = "OCR识别失败"
        if image_path:
            error_msg = f"图像路径: {image_path}\n错误信息: {str(error)}"
        else:
            error_msg = str(error)
        
        self.handle_error(error, context)
    
    def handle_screenshot_error(self, error: Exception) -> None:
        """
        处理截图错误
        
        Args:
            error: 异常对象
        """
        context = "截图失败"
        self.handle_error(error, context)
    
    def handle_config_error(self, error: Exception, operation: str) -> None:
        """
        处理配置错误
        
        Args:
            error: 异常对象
            operation: 操作类型
        """
        context = f"配置{operation}失败"
        self.handle_error(error, context)
    
    def handle_gui_error(self, error: Exception, component: str) -> None:
        """
        处理GUI错误
        
        Args:
            error: 异常对象
            component: GUI组件名称
        """
        context = f"GUI组件错误 - {component}"
        self.handle_error(error, context)
    
    def create_retry_handler(self, max_retries: int = 3) -> Callable[[Callable, tuple, dict], Any]:
        """
        创建重试处理器
        
        Args:
            max_retries: 最大重试次数
            
        Returns:
            重试处理函数
        """
        def retry_handler(func: Callable, *args, **kwargs) -> Any:
            """重试处理函数"""
            last_error = None
            
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    if attempt < max_retries:
                        self.logger.warning(f"操作失败，第{attempt + 1}次重试: {e}")
                    else:
                        self.logger.error(f"操作失败，已达到最大重试次数: {e}")
            
            # 所有重试都失败，抛出最后一个错误
            raise last_error
        
        return retry_handler








