"""
截图模块

负责屏幕截图功能。
"""

import logging
from typing import Optional, Tuple
from PIL import Image
import pyautogui
import tkinter as tk
from tkinter import Canvas
import keyboard
import threading


class ScreenshotModule:
    """截图模块"""
    
    def __init__(self):
        """初始化截图模块"""
        self.logger = logging.getLogger(__name__)
        self.screenshot_window: Optional[tk.Toplevel] = None
        self.canvas: Optional[Canvas] = None
        self.start_x = 0
        self.start_y = 0
        self.end_x = 0
        self.end_y = 0
        self.is_selecting = False
        self.screenshot_callback: Optional[callable] = None
        self.esc_listener_active = False
        
        # 配置pyautogui
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.1
    
    def start_screenshot(self, callback: callable) -> None:
        """
        开始截图
        
        Args:
            callback: 截图完成后的回调函数
        """
        try:
            self.screenshot_callback = callback
            self._create_screenshot_window()
            self._start_esc_listener()
            self.logger.info("截图窗口已创建")
            
        except Exception as e:
            self.logger.error(f"启动截图失败: {e}")
            raise
    
    def _create_screenshot_window(self) -> None:
        """创建截图选择窗口"""
        try:
            # 先截取全屏图像（画面暂停）
            self.logger.info("正在截取全屏图像...")
            self.full_screen_image = pyautogui.screenshot()
            
            # 获取屏幕尺寸
            screen_width = self.full_screen_image.width
            screen_height = self.full_screen_image.height
            
            # 创建全屏窗口
            self.screenshot_window = tk.Toplevel()
            self.screenshot_window.attributes('-fullscreen', True)
            self.screenshot_window.attributes('-topmost', True)
            self.screenshot_window.attributes('-alpha', 1.0)  # 不透明
            self.screenshot_window.configure(bg='black')
            
            # 设置窗口属性以接收键盘事件
            self.screenshot_window.focus_force()
            self.screenshot_window.grab_set_global()
            
            # 创建画布
            self.canvas = Canvas(
                self.screenshot_window,
                width=screen_width,
                height=screen_height,
                bg='black',
                highlightthickness=0
            )
            self.canvas.pack()
            
            # 在画布上显示截取的图像
            self._display_screenshot()
            
            # 绑定鼠标事件
            self.canvas.bind('<Button-1>', self._on_mouse_press)
            self.canvas.bind('<B1-Motion>', self._on_mouse_drag)
            self.canvas.bind('<ButtonRelease-1>', self._on_mouse_release)
            
            # 绑定键盘事件
            self.screenshot_window.bind('<KeyPress>', self._on_key_press)
            self.screenshot_window.bind('<Escape>', self._on_escape)
            
            # 确保窗口可以接收键盘事件
            self.screenshot_window.focus_set()
            
            # 显示提示信息
            self._show_instructions()
            
            self.logger.info("截图选择窗口已创建，画面已暂停")
            
        except Exception as e:
            self.logger.error(f"创建截图窗口失败: {e}")
            raise
    
    def _start_esc_listener(self) -> None:
        """启动ESC键全局监听"""
        try:
            if not self.esc_listener_active:
                self.esc_listener_active = True
                keyboard.add_hotkey('esc', self._on_global_esc, suppress=True)
                self.logger.info("ESC键全局监听已启动")
        except Exception as e:
            self.logger.error(f"启动ESC监听失败: {e}")
    
    def _stop_esc_listener(self) -> None:
        """停止ESC键全局监听"""
        try:
            if self.esc_listener_active:
                keyboard.remove_hotkey('esc')
                self.esc_listener_active = False
                self.logger.info("ESC键全局监听已停止")
        except Exception as e:
            self.logger.error(f"停止ESC监听失败: {e}")
    
    def _on_global_esc(self) -> None:
        """全局ESC键事件处理"""
        self.logger.info("全局ESC键被按下，退出截图")
        self._close_screenshot_window()
        # 通知主窗口截图已取消
        if self.screenshot_callback:
            self.screenshot_callback(None)
    
    def _display_screenshot(self) -> None:
        """在画布上显示截取的图像"""
        try:
            if self.canvas and hasattr(self, 'full_screen_image'):
                # 将PIL图像转换为Tkinter可用的格式
                from PIL import ImageTk
                self.tk_image = ImageTk.PhotoImage(self.full_screen_image)
                
                # 在画布上显示图像
                self.canvas.create_image(0, 0, anchor='nw', image=self.tk_image)
                
        except Exception as e:
            self.logger.error(f"显示截图失败: {e}")
    
    def _show_instructions(self) -> None:
        """显示操作提示"""
        if self.canvas:
            # 创建半透明覆盖层显示提示
            self.canvas.create_rectangle(
                0, 0, self.canvas.winfo_reqwidth(), 80,
                fill='black', stipple='gray50', outline=''
            )
            self.canvas.create_text(
                self.canvas.winfo_reqwidth() // 2,
                40,
                text="拖拽鼠标选择截图区域，按ESC取消",
                fill='white',
                font=('Arial', 16),
                anchor='center'
            )
    
    def _on_mouse_press(self, event) -> None:
        """鼠标按下事件"""
        self.start_x = event.x
        self.start_y = event.y
        self.is_selecting = True
        
        # 清除之前的矩形
        self.canvas.delete('selection')
    
    def _on_mouse_drag(self, event) -> None:
        """鼠标拖拽事件"""
        if self.is_selecting:
            # 清除之前的矩形
            self.canvas.delete('selection')
            
            # 绘制选择矩形
            self.canvas.create_rectangle(
                self.start_x, self.start_y, event.x, event.y,
                outline='red', width=2, tags='selection'
            )
    
    def _on_mouse_release(self, event) -> None:
        """鼠标释放事件"""
        if self.is_selecting:
            self.end_x = event.x
            self.end_y = event.y
            self.is_selecting = False
            
            # 执行截图
            self._capture_screenshot()
    
    def _on_key_press(self, event) -> None:
        """通用键盘事件处理"""
        self.logger.info(f"按键事件: {event.keysym}")
        if event.keysym == 'Escape':
            self._on_escape(event)
    
    def _on_escape(self, event) -> None:
        """ESC键事件"""
        self.logger.info("ESC键被按下，退出截图")
        self._close_screenshot_window()
        # 通知主窗口截图已取消
        if self.screenshot_callback:
            self.screenshot_callback(None)
    
    def _capture_screenshot(self) -> None:
        """从全屏图像中提取选择的区域"""
        try:
            # 计算截图区域
            x1 = min(self.start_x, self.end_x)
            y1 = min(self.start_y, self.end_y)
            x2 = max(self.start_x, self.end_x)
            y2 = max(self.start_y, self.end_y)
            
            # 确保区域有效
            if x2 - x1 < 10 or y2 - y1 < 10:
                self.logger.warning("截图区域太小")
                self._close_screenshot_window()
                return
            
            # 从全屏图像中裁剪选择的区域
            if hasattr(self, 'full_screen_image'):
                screenshot = self.full_screen_image.crop((x1, y1, x2, y2))
                self.logger.info(f"从暂停画面中提取区域: ({x1}, {y1}, {x2}, {y2})")
            else:
                # 如果没有全屏图像，回退到实时截图
                self._close_screenshot_window()
                import time
                time.sleep(0.1)
                screenshot = pyautogui.screenshot(region=(x1, y1, x2 - x1, y2 - y1))
                self.logger.info(f"实时截图完成，区域: ({x1}, {y1}, {x2}, {y2})")
            
            # 关闭截图窗口
            self._close_screenshot_window()
            
            # 调用回调函数
            if self.screenshot_callback:
                self.screenshot_callback(screenshot)
                
        except Exception as e:
            self.logger.error(f"截图失败: {e}")
            self._close_screenshot_window()
            raise
    
    def _close_screenshot_window(self) -> None:
        """关闭截图窗口"""
        # 停止ESC监听
        self._stop_esc_listener()
        
        if self.screenshot_window:
            # 释放grab
            try:
                self.screenshot_window.grab_release()
            except:
                pass
            self.screenshot_window.destroy()
            self.screenshot_window = None
            self.canvas = None
        
        # 清理全屏图像
        if hasattr(self, 'full_screen_image'):
            del self.full_screen_image
        if hasattr(self, 'tk_image'):
            del self.tk_image
    
    def capture_full_screen(self) -> Image.Image:
        """
        截取全屏
        
        Returns:
            全屏截图
        """
        try:
            screenshot = pyautogui.screenshot()
            self.logger.info("全屏截图完成")
            return screenshot
            
        except Exception as e:
            self.logger.error(f"全屏截图失败: {e}")
            raise
    
    def capture_region(self, x: int, y: int, width: int, height: int) -> Image.Image:
        """
        截取指定区域
        
        Args:
            x: 起始X坐标
            y: 起始Y坐标
            width: 宽度
            height: 高度
            
        Returns:
            区域截图
        """
        try:
            screenshot = pyautogui.screenshot(region=(x, y, width, height))
            self.logger.info(f"区域截图完成，区域: ({x}, {y}, {width}, {height})")
            return screenshot
            
        except Exception as e:
            self.logger.error(f"区域截图失败: {e}")
            raise
    
    def save_screenshot(self, image: Image.Image, file_path: str) -> bool:
        """
        保存截图
        
        Args:
            image: 截图图像
            file_path: 保存路径
            
        Returns:
            是否保存成功
        """
        try:
            image.save(file_path)
            self.logger.info(f"截图已保存到: {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"保存截图失败: {e}")
            return False
