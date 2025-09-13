"""
结果展示模块

负责显示OCR识别结果。
"""

import logging
import tkinter as tk
from tkinter import ttk, scrolledtext
from typing import Optional, Callable
import pyautogui
from PIL import Image


class ResultDisplayModule:
    """结果展示模块"""
    
    def __init__(self):
        """初始化结果展示模块"""
        self.logger = logging.getLogger(__name__)
        self.result_window: Optional[tk.Toplevel] = None
        self.text_widget: Optional[scrolledtext.ScrolledText] = None
        self.copy_callback: Optional[Callable] = None
        self.save_text_callback: Optional[Callable] = None
        self.save_image_callback: Optional[Callable] = None
        self.retry_callback: Optional[Callable] = None
        self.current_image: Optional[Image.Image] = None
    
    def show_result(self, text: str, image: Optional[Image.Image] = None, callbacks: dict = None) -> None:
        """
        显示识别结果
        
        Args:
            text: 识别出的文本
            image: 截图图像
            callbacks: 回调函数字典，包含copy、save_text、save_image、retry等回调
        """
        try:
            if callbacks is None:
                callbacks = {}
                
            self.copy_callback = callbacks.get('copy')
            self.save_text_callback = callbacks.get('save_text')
            self.save_image_callback = callbacks.get('save_image')
            self.retry_callback = callbacks.get('retry')
            self.current_image = image
            
            self._create_result_window()
            self._display_text(text)
            self._position_window()
            
            self.logger.info("结果窗口已显示")
            
        except Exception as e:
            self.logger.error(f"显示结果失败: {e}")
            raise
    
    def _create_result_window(self) -> None:
        """创建结果窗口"""
        self.result_window = tk.Toplevel()
        self.result_window.title("OCR识别结果")
        self.result_window.resizable(True, True)
        
        # 设置窗口属性
        self.result_window.attributes('-topmost', True)
        
        # 创建主框架
        main_frame = ttk.Frame(self.result_window, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.result_window.columnconfigure(0, weight=1)
        self.result_window.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # 创建标题标签
        title_label = ttk.Label(main_frame, text="识别结果:", font=('Arial', 12, 'bold'))
        title_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        
        # 创建文本显示区域
        self.text_widget = scrolledtext.ScrolledText(
            main_frame,
            wrap=tk.WORD,
            width=50,
            height=15,
            font=('Arial', 10)
        )
        self.text_widget.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # 创建按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, sticky=(tk.W, tk.E))
        
        # 创建按钮
        self._create_buttons(button_frame)
        
        # 绑定事件
        self._bind_events()
    
    def _create_buttons(self, parent: ttk.Frame) -> None:
        """创建操作按钮"""
        # 复制按钮
        copy_btn = ttk.Button(
            parent,
            text="复制",
            command=self._on_copy_clicked
        )
        copy_btn.grid(row=0, column=0, padx=(0, 5))
        
        # 保存文本按钮
        save_text_btn = ttk.Button(
            parent,
            text="保存文本",
            command=self._on_save_text_clicked
        )
        save_text_btn.grid(row=0, column=1, padx=(0, 5))
        
        # 保存图片按钮
        save_image_btn = ttk.Button(
            parent,
            text="保存图片",
            command=self._on_save_image_clicked
        )
        save_image_btn.grid(row=0, column=2, padx=(0, 5))
        
        # 重新识别按钮
        retry_btn = ttk.Button(
            parent,
            text="重新识别",
            command=self._on_retry_clicked
        )
        retry_btn.grid(row=0, column=3, padx=(0, 5))
        
        # 关闭按钮
        close_btn = ttk.Button(
            parent,
            text="关闭",
            command=self._on_close_clicked
        )
        close_btn.grid(row=0, column=4)
    
    def _bind_events(self) -> None:
        """绑定事件"""
        if self.result_window:
            # 绑定键盘快捷键
            self.result_window.bind('<Control-c>', lambda e: self._on_copy_clicked())
            self.result_window.bind('<Control-s>', lambda e: self._on_save_clicked())
            self.result_window.bind('<Escape>', lambda e: self._on_close_clicked())
            self.result_window.bind('<F5>', lambda e: self._on_retry_clicked())
            
            # 设置焦点
            self.result_window.focus_set()
    
    def _display_text(self, text: str) -> None:
        """显示文本"""
        if self.text_widget:
            self.text_widget.delete(1.0, tk.END)
            self.text_widget.insert(1.0, text)
            
            # 选中所有文本
            self.text_widget.tag_add(tk.SEL, "1.0", tk.END)
            self.text_widget.mark_set(tk.INSERT, "1.0")
            self.text_widget.see(tk.INSERT)
    
    def _position_window(self) -> None:
        """定位窗口位置"""
        if self.result_window:
            # 获取屏幕尺寸
            screen_width = pyautogui.size().width
            screen_height = pyautogui.size().height
            
            # 设置窗口大小
            window_width = 500
            window_height = 400
            
            # 计算位置（屏幕右侧中央）
            x = screen_width - window_width - 50
            y = (screen_height - window_height) // 2
            
            # 设置窗口位置和大小
            self.result_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    def _on_copy_clicked(self) -> None:
        """复制按钮点击事件"""
        try:
            if self.copy_callback:
                text = self.text_widget.get(1.0, tk.END).strip()
                self.copy_callback(text)
                self._show_feedback("文本已复制到剪贴板")
            else:
                self.logger.warning("复制回调函数未设置")
                
        except Exception as e:
            self.logger.error(f"复制操作失败: {e}")
    
    def _on_save_text_clicked(self) -> None:
        """保存文本按钮点击事件"""
        try:
            if self.save_text_callback:
                text = self.text_widget.get(1.0, tk.END).strip()
                self.save_text_callback(text)
                self._show_feedback("文本已保存")
            else:
                self.logger.warning("保存文本回调函数未设置")
                
        except Exception as e:
            self.logger.error(f"保存文本操作失败: {e}")
    
    def _on_save_image_clicked(self) -> None:
        """保存图片按钮点击事件"""
        try:
            if self.save_image_callback and self.current_image:
                self.save_image_callback(self.current_image)
                self._show_feedback("图片已保存")
            elif not self.current_image:
                self._show_feedback("没有图片可保存")
            else:
                self.logger.warning("保存图片回调函数未设置")
                
        except Exception as e:
            self.logger.error(f"保存图片操作失败: {e}")
    
    def _on_retry_clicked(self) -> None:
        """重新识别按钮点击事件"""
        try:
            if self.retry_callback:
                self.retry_callback()
                self._close_window()
            else:
                self.logger.warning("重新识别回调函数未设置")
                
        except Exception as e:
            self.logger.error(f"重新识别操作失败: {e}")
    
    def _on_close_clicked(self) -> None:
        """关闭按钮点击事件"""
        self._close_window()
    
    def _close_window(self) -> None:
        """关闭窗口"""
        if self.result_window:
            self.result_window.destroy()
            self.result_window = None
            self.text_widget = None
    
    def _show_feedback(self, message: str) -> None:
        """显示操作反馈"""
        try:
            # 创建临时提示窗口
            feedback_window = tk.Toplevel(self.result_window)
            feedback_window.title("提示")
            feedback_window.resizable(False, False)
            feedback_window.attributes('-topmost', True)
            
            # 创建标签
            label = ttk.Label(feedback_window, text=message, padding="10")
            label.pack()
            
            # 自动关闭
            feedback_window.after(2000, feedback_window.destroy)
            
        except Exception as e:
            self.logger.error(f"显示反馈失败: {e}")
    
    def update_text(self, text: str) -> None:
        """
        更新显示文本
        
        Args:
            text: 新的文本内容
        """
        if self.text_widget:
            self._display_text(text)
    
    def is_window_open(self) -> bool:
        """
        检查窗口是否打开
        
        Returns:
            窗口是否打开
        """
        return self.result_window is not None and self.result_window.winfo_exists()
    
    def close(self) -> None:
        """关闭结果窗口"""
        self._close_window()
