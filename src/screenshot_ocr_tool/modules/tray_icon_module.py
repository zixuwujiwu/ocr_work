"""
托盘图标模块

负责系统托盘图标和右键菜单。
"""

import logging
import tkinter as tk
from tkinter import messagebox
from typing import Optional, Callable
import pystray
from PIL import Image, ImageDraw
import threading


class TrayIconModule:
    """托盘图标模块"""
    
    def __init__(self):
        """初始化托盘图标模块"""
        self.logger = logging.getLogger(__name__)
        self.icon: Optional[pystray.Icon] = None
        self.is_running = False
        
        # 回调函数
        self.show_settings_callback: Optional[Callable] = None
        self.quit_callback: Optional[Callable] = None
        self.screenshot_callback: Optional[Callable] = None
        self.show_window_callback: Optional[Callable] = None
    
    def create_icon_image(self, size: int = 64) -> Image.Image:
        """
        创建托盘图标图像
        
        Args:
            size: 图标大小
            
        Returns:
            图标图像
        """
        try:
            # 创建图像
            image = Image.new('RGB', (size, size), color='white')
            draw = ImageDraw.Draw(image)
            
            # 绘制简单的OCR图标（相机+文字）
            # 绘制相机主体
            camera_x = size // 4
            camera_y = size // 4
            camera_w = size // 2
            camera_h = size // 2
            
            draw.rectangle([camera_x, camera_y, camera_x + camera_w, camera_y + camera_h], 
                          outline='black', width=2)
            
            # 绘制镜头
            lens_x = camera_x + camera_w // 4
            lens_y = camera_y + camera_h // 4
            lens_r = camera_w // 4
            draw.ellipse([lens_x, lens_y, lens_x + lens_r * 2, lens_y + lens_r * 2], 
                        outline='black', width=2)
            
            # 绘制文字线条
            text_y = camera_y + camera_h + 5
            draw.line([camera_x, text_y, camera_x + camera_w, text_y], fill='black', width=1)
            draw.line([camera_x, text_y + 3, camera_x + camera_w - 5, text_y + 3], fill='black', width=1)
            draw.line([camera_x, text_y + 6, camera_x + camera_w - 10, text_y + 6], fill='black', width=1)
            
            return image
            
        except Exception as e:
            self.logger.error(f"创建图标图像失败: {e}")
            # 返回一个简单的默认图标
            image = Image.new('RGB', (size, size), color='blue')
            return image
    
    def create_menu(self) -> pystray.Menu:
        """
        创建右键菜单
        
        Returns:
            菜单对象
        """
        try:
            menu = pystray.Menu(
                pystray.MenuItem("显示窗口", self._on_show_window_clicked),
                pystray.MenuItem("截图识别", self._on_screenshot_clicked),
                pystray.MenuItem("设置", self._on_settings_clicked),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("退出", self._on_quit_clicked)
            )
            
            return menu
            
        except Exception as e:
            self.logger.error(f"创建菜单失败: {e}")
            return pystray.Menu(pystray.MenuItem("退出", self._on_quit_clicked))
    
    def start(self) -> None:
        """启动托盘图标"""
        try:
            if self.is_running:
                self.logger.warning("托盘图标已在运行")
                return
            
            # 创建图标图像
            icon_image = self.create_icon_image()
            
            # 创建菜单
            menu = self.create_menu()
            
            # 创建托盘图标
            self.icon = pystray.Icon(
                "ScreenshotOCR",
                icon_image,
                "截图文字识别工具",
                menu
            )
            
            # 在单独线程中运行
            self.icon_thread = threading.Thread(target=self._run_icon, daemon=True)
            self.icon_thread.start()
            
            self.is_running = True
            self.logger.info("托盘图标已启动")
            
        except Exception as e:
            self.logger.error(f"启动托盘图标失败: {e}")
            raise
    
    def _run_icon(self) -> None:
        """运行托盘图标"""
        try:
            if self.icon:
                self.icon.run()
        except Exception as e:
            self.logger.error(f"运行托盘图标失败: {e}")
    
    def stop(self) -> None:
        """停止托盘图标"""
        try:
            if self.icon and self.is_running:
                self.icon.stop()
                self.is_running = False
                self.logger.info("托盘图标已停止")
                
        except Exception as e:
            self.logger.error(f"停止托盘图标失败: {e}")
    
    def _on_show_window_clicked(self, icon: pystray.Icon, item: pystray.MenuItem) -> None:
        """显示窗口菜单项点击事件"""
        try:
            if self.show_window_callback:
                self.show_window_callback()
            else:
                self.logger.warning("显示窗口回调函数未设置")
                
        except Exception as e:
            self.logger.error(f"显示窗口菜单项点击失败: {e}")
    
    def _on_screenshot_clicked(self, icon: pystray.Icon, item: pystray.MenuItem) -> None:
        """截图菜单项点击事件"""
        try:
            if self.screenshot_callback:
                self.screenshot_callback()
            else:
                self.logger.warning("截图回调函数未设置")
                
        except Exception as e:
            self.logger.error(f"截图菜单项点击失败: {e}")
    
    def _on_settings_clicked(self, icon: pystray.Icon, item: pystray.MenuItem) -> None:
        """设置菜单项点击事件"""
        try:
            if self.show_settings_callback:
                self.show_settings_callback()
            else:
                self.logger.warning("设置回调函数未设置")
                
        except Exception as e:
            self.logger.error(f"设置菜单项点击失败: {e}")
    
    def _on_quit_clicked(self, icon: pystray.Icon, item: pystray.MenuItem) -> None:
        """退出菜单项点击事件"""
        try:
            if self.quit_callback:
                self.quit_callback()
            else:
                self.logger.warning("退出回调函数未设置")
                
        except Exception as e:
            self.logger.error(f"退出菜单项点击失败: {e}")
    
    def set_screenshot_callback(self, callback: Callable) -> None:
        """
        设置截图回调函数
        
        Args:
            callback: 截图回调函数
        """
        self.screenshot_callback = callback
    
    def set_settings_callback(self, callback: Callable) -> None:
        """
        设置设置回调函数
        
        Args:
            callback: 设置回调函数
        """
        self.show_settings_callback = callback
    
    def set_quit_callback(self, callback: Callable) -> None:
        """
        设置退出回调函数
        
        Args:
            callback: 退出回调函数
        """
        self.quit_callback = callback
    
    def set_show_window_callback(self, callback: Callable) -> None:
        """
        设置显示窗口回调函数
        
        Args:
            callback: 显示窗口回调函数
        """
        self.show_window_callback = callback
    
    def show_notification(self, title: str, message: str) -> None:
        """
        显示通知
        
        Args:
            title: 通知标题
            message: 通知消息
        """
        try:
            if self.icon:
                self.icon.notify(message, title)
                
        except Exception as e:
            self.logger.error(f"显示通知失败: {e}")
    
    def update_icon(self, image: Image.Image) -> None:
        """
        更新图标
        
        Args:
            image: 新的图标图像
        """
        try:
            if self.icon:
                self.icon.icon = image
                
        except Exception as e:
            self.logger.error(f"更新图标失败: {e}")
    
    def is_available(self) -> bool:
        """
        检查托盘图标是否可用
        
        Returns:
            是否可用
        """
        try:
            # 尝试创建图标来测试是否可用
            test_image = Image.new('RGB', (16, 16), color='white')
            test_icon = pystray.Icon("test", test_image)
            return True
            
        except Exception as e:
            self.logger.error(f"托盘图标不可用: {e}")
            return False
