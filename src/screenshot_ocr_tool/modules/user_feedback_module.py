"""
用户反馈模块

负责用户界面反馈，如鼠标指针变化、按钮状态反馈、操作成功提示等。
"""

import logging
import tkinter as tk
from tkinter import ttk
from typing import Optional, Callable
import threading
import time


class UserFeedbackModule:
    """用户反馈模块"""
    
    def __init__(self):
        """初始化用户反馈模块"""
        self.logger = logging.getLogger(__name__)
        self.current_cursor = "arrow"
        self.feedback_windows = []
    
    def set_cursor(self, widget: tk.Widget, cursor: str) -> None:
        """
        设置鼠标指针样式
        
        Args:
            widget: 控件对象
            cursor: 指针样式
        """
        try:
            widget.configure(cursor=cursor)
            self.current_cursor = cursor
            
        except Exception as e:
            self.logger.error(f"设置鼠标指针失败: {e}")
    
    def set_loading_cursor(self, widget: tk.Widget) -> None:
        """
        设置加载指针样式
        
        Args:
            widget: 控件对象
        """
        self.set_cursor(widget, "watch")
    
    def set_normal_cursor(self, widget: tk.Widget) -> None:
        """
        设置正常指针样式
        
        Args:
            widget: 控件对象
        """
        self.set_cursor(widget, "arrow")
    
    def set_hand_cursor(self, widget: tk.Widget) -> None:
        """
        设置手型指针样式
        
        Args:
            widget: 控件对象
        """
        self.set_cursor(widget, "hand2")
    
    def set_crosshair_cursor(self, widget: tk.Widget) -> None:
        """
        设置十字指针样式
        
        Args:
            widget: 控件对象
        """
        self.set_cursor(widget, "crosshair")
    
    def show_loading_feedback(self, parent: tk.Widget, message: str = "处理中...") -> tk.Toplevel:
        """
        显示加载反馈
        
        Args:
            parent: 父控件
            message: 加载消息
            
        Returns:
            加载窗口对象
        """
        try:
            # 创建加载窗口
            loading_window = tk.Toplevel(parent)
            loading_window.title("处理中")
            loading_window.resizable(False, False)
            loading_window.attributes('-topmost', True)
            
            # 设置窗口大小和位置
            loading_window.geometry("200x100")
            self._center_window(loading_window, parent)
            
            # 创建内容
            frame = ttk.Frame(loading_window, padding="20")
            frame.pack(fill=tk.BOTH, expand=True)
            
            # 加载标签
            loading_label = ttk.Label(frame, text=message, font=('Arial', 10))
            loading_label.pack(pady=(0, 10))
            
            # 进度条
            progress = ttk.Progressbar(frame, mode='indeterminate')
            progress.pack(fill=tk.X)
            progress.start()
            
            # 添加到反馈窗口列表
            self.feedback_windows.append(loading_window)
            
            return loading_window
            
        except Exception as e:
            self.logger.error(f"显示加载反馈失败: {e}")
            return None
    
    def hide_loading_feedback(self, loading_window: tk.Toplevel) -> None:
        """
        隐藏加载反馈
        
        Args:
            loading_window: 加载窗口对象
        """
        try:
            if loading_window and loading_window.winfo_exists():
                loading_window.destroy()
                
            # 从反馈窗口列表中移除
            if loading_window in self.feedback_windows:
                self.feedback_windows.remove(loading_window)
                
        except Exception as e:
            self.logger.error(f"隐藏加载反馈失败: {e}")
    
    def show_success_message(self, parent: tk.Widget, message: str, duration: int = 2000) -> None:
        """
        显示成功消息
        
        Args:
            parent: 父控件
            message: 成功消息
            duration: 显示时长（毫秒）
        """
        try:
            # 创建成功消息窗口
            success_window = tk.Toplevel(parent)
            success_window.title("成功")
            success_window.resizable(False, False)
            success_window.attributes('-topmost', True)
            
            # 设置窗口大小和位置
            success_window.geometry("250x80")
            self._center_window(success_window, parent)
            
            # 创建内容
            frame = ttk.Frame(success_window, padding="15")
            frame.pack(fill=tk.BOTH, expand=True)
            
            # 成功图标和消息
            icon_label = ttk.Label(frame, text="✓", font=('Arial', 16), foreground='green')
            icon_label.pack(side=tk.LEFT, padx=(0, 10))
            
            message_label = ttk.Label(frame, text=message, font=('Arial', 10))
            message_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            # 自动关闭
            success_window.after(duration, lambda: self._close_feedback_window(success_window))
            
            # 添加到反馈窗口列表
            self.feedback_windows.append(success_window)
            
        except Exception as e:
            self.logger.error(f"显示成功消息失败: {e}")
    
    def show_error_message(self, parent: tk.Widget, message: str, duration: int = 3000) -> None:
        """
        显示错误消息
        
        Args:
            parent: 父控件
            message: 错误消息
            duration: 显示时长（毫秒）
        """
        try:
            # 创建错误消息窗口
            error_window = tk.Toplevel(parent)
            error_window.title("错误")
            error_window.resizable(False, False)
            error_window.attributes('-topmost', True)
            
            # 设置窗口大小和位置
            error_window.geometry("300x100")
            self._center_window(error_window, parent)
            
            # 创建内容
            frame = ttk.Frame(error_window, padding="15")
            frame.pack(fill=tk.BOTH, expand=True)
            
            # 错误图标和消息
            icon_label = ttk.Label(frame, text="✗", font=('Arial', 16), foreground='red')
            icon_label.pack(side=tk.LEFT, padx=(0, 10))
            
            message_label = ttk.Label(frame, text=message, font=('Arial', 10), wraplength=200)
            message_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            # 自动关闭
            error_window.after(duration, lambda: self._close_feedback_window(error_window))
            
            # 添加到反馈窗口列表
            self.feedback_windows.append(error_window)
            
        except Exception as e:
            self.logger.error(f"显示错误消息失败: {e}")
    
    def show_info_message(self, parent: tk.Widget, message: str, duration: int = 2500) -> None:
        """
        显示信息消息
        
        Args:
            parent: 父控件
            message: 信息消息
            duration: 显示时长（毫秒）
        """
        try:
            # 创建信息消息窗口
            info_window = tk.Toplevel(parent)
            info_window.title("提示")
            info_window.resizable(False, False)
            info_window.attributes('-topmost', True)
            
            # 设置窗口大小和位置
            info_window.geometry("250x80")
            self._center_window(info_window, parent)
            
            # 创建内容
            frame = ttk.Frame(info_window, padding="15")
            frame.pack(fill=tk.BOTH, expand=True)
            
            # 信息图标和消息
            icon_label = ttk.Label(frame, text="ℹ", font=('Arial', 16), foreground='blue')
            icon_label.pack(side=tk.LEFT, padx=(0, 10))
            
            message_label = ttk.Label(frame, text=message, font=('Arial', 10))
            message_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            # 自动关闭
            info_window.after(duration, lambda: self._close_feedback_window(info_window))
            
            # 添加到反馈窗口列表
            self.feedback_windows.append(info_window)
            
        except Exception as e:
            self.logger.error(f"显示信息消息失败: {e}")
    
    def update_button_state(self, button: ttk.Button, enabled: bool, text: Optional[str] = None) -> None:
        """
        更新按钮状态
        
        Args:
            button: 按钮对象
            enabled: 是否启用
            text: 按钮文本（可选）
        """
        try:
            if enabled:
                button.configure(state='normal')
                self.set_normal_cursor(button)
            else:
                button.configure(state='disabled')
                self.set_loading_cursor(button)
            
            if text:
                button.configure(text=text)
                
        except Exception as e:
            self.logger.error(f"更新按钮状态失败: {e}")
    
    def show_progress_feedback(self, parent: tk.Widget, message: str, progress_callback: Callable) -> None:
        """
        显示进度反馈
        
        Args:
            parent: 父控件
            message: 进度消息
            progress_callback: 进度回调函数
        """
        try:
            # 创建进度窗口
            progress_window = tk.Toplevel(parent)
            progress_window.title("进度")
            progress_window.resizable(False, False)
            progress_window.attributes('-topmost', True)
            
            # 设置窗口大小和位置
            progress_window.geometry("300x120")
            self._center_window(progress_window, parent)
            
            # 创建内容
            frame = ttk.Frame(progress_window, padding="20")
            frame.pack(fill=tk.BOTH, expand=True)
            
            # 进度消息
            message_label = ttk.Label(frame, text=message, font=('Arial', 10))
            message_label.pack(pady=(0, 10))
            
            # 进度条
            progress_bar = ttk.Progressbar(frame, mode='determinate')
            progress_bar.pack(fill=tk.X, pady=(0, 10))
            
            # 进度标签
            progress_label = ttk.Label(frame, text="0%", font=('Arial', 9))
            progress_label.pack()
            
            # 在单独线程中执行进度任务
            def run_progress():
                try:
                    progress_callback(progress_bar, progress_label, message_label)
                except Exception as e:
                    self.logger.error(f"进度任务执行失败: {e}")
                finally:
                    # 关闭进度窗口
                    progress_window.after(0, lambda: self._close_feedback_window(progress_window))
            
            progress_thread = threading.Thread(target=run_progress, daemon=True)
            progress_thread.start()
            
            # 添加到反馈窗口列表
            self.feedback_windows.append(progress_window)
            
        except Exception as e:
            self.logger.error(f"显示进度反馈失败: {e}")
    
    def _center_window(self, window: tk.Toplevel, parent: tk.Widget) -> None:
        """
        窗口居中显示
        
        Args:
            window: 要居中的窗口
            parent: 父控件
        """
        try:
            window.update_idletasks()
            width = window.winfo_width()
            height = window.winfo_height()
            
            if parent:
                parent_x = parent.winfo_x()
                parent_y = parent.winfo_y()
                parent_width = parent.winfo_width()
                parent_height = parent.winfo_height()
                
                x = parent_x + (parent_width - width) // 2
                y = parent_y + (parent_height - height) // 2
            else:
                x = (window.winfo_screenwidth() - width) // 2
                y = (window.winfo_screenheight() - height) // 2
            
            window.geometry(f"{width}x{height}+{x}+{y}")
            
        except Exception as e:
            self.logger.error(f"窗口居中失败: {e}")
    
    def _close_feedback_window(self, window: tk.Toplevel) -> None:
        """
        关闭反馈窗口
        
        Args:
            window: 要关闭的窗口
        """
        try:
            if window and window.winfo_exists():
                window.destroy()
                
            # 从反馈窗口列表中移除
            if window in self.feedback_windows:
                self.feedback_windows.remove(window)
                
        except Exception as e:
            self.logger.error(f"关闭反馈窗口失败: {e}")
    
    def close_all_feedback(self) -> None:
        """关闭所有反馈窗口"""
        try:
            for window in self.feedback_windows.copy():
                self._close_feedback_window(window)
                
        except Exception as e:
            self.logger.error(f"关闭所有反馈窗口失败: {e}")
    
    def get_current_cursor(self) -> str:
        """
        获取当前鼠标指针样式
        
        Returns:
            当前指针样式
        """
        return self.current_cursor






