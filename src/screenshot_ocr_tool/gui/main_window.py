"""
主窗口

应用程序的主窗口，负责协调各个模块的工作。
"""

import logging
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
import threading
import keyboard
from ..utils.single_instance import SingleInstanceManager

from ..modules.screenshot_module import ScreenshotModule
from ..modules.ocr_module import OCRModule
from ..modules.result_display_module import ResultDisplayModule
from ..modules.text_operation_module import TextOperationModule
from ..modules.file_management_module import FileManagementModule
from ..modules.tray_icon_module import TrayIconModule
from ..modules.settings_module import SettingsModule
from ..modules.user_feedback_module import UserFeedbackModule


class MainWindow:
    """主窗口类"""
    
    def __init__(self, config_manager, error_handler):
        """
        初始化主窗口
        
        Args:
            config_manager: 配置管理器
            error_handler: 错误处理器
        """
        self.logger = logging.getLogger(__name__)
        self.config_manager = config_manager
        self.error_handler = error_handler
        
        # 检查是否为自启动模式
        self.is_autostart_mode = self._is_autostart_mode()
        
        # 初始化各个模块
        self.screenshot_module = ScreenshotModule()
        self.ocr_module = OCRModule()
        self.result_display_module = ResultDisplayModule()
        self.text_operation_module = TextOperationModule()
        self.file_management_module = FileManagementModule(
            self.config_manager.get_save_path()
        )
        self.tray_icon_module = TrayIconModule()
        self.settings_module = SettingsModule(config_manager, error_handler)
        self.user_feedback_module = UserFeedbackModule()
        
        # 窗口相关
        self.root: Optional[tk.Tk] = None
        self.is_running = False
        
        # 当前处理的图像和文本
        self.current_image = None
        self.current_text = ""
        
        # 单实例管理器
        self.single_instance_manager = SingleInstanceManager()
        
        # 设置回调函数
        self._setup_callbacks()
    
    def _is_autostart_mode(self) -> bool:
        """检查是否为自启动模式"""
        import sys
        import os
        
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
    
    def _auto_close_window(self) -> None:
        """自动关闭窗口（自启动模式）"""
        try:
            self.logger.info("自启动模式：自动关闭窗口，程序继续在后台运行")
            # 最小化到托盘而不是完全退出
            self._minimize_to_tray()
        except Exception as e:
            self.error_handler.handle_error(e, "自动关闭窗口失败")
    
    def _setup_callbacks(self) -> None:
        """设置回调函数"""
        # 截图模块回调
        self.screenshot_module.screenshot_callback = self._on_screenshot_completed
        
        # 文本操作模块回调
        self.text_operation_module.set_save_callback(self._on_save_text)
        
        # 托盘图标模块回调
        self.tray_icon_module.set_screenshot_callback(self._start_screenshot)
        self.tray_icon_module.set_settings_callback(self._show_settings)
        self.tray_icon_module.set_quit_callback(self._quit_application)
        self.tray_icon_module.set_show_window_callback(self._restore_from_tray)
        
        # 设置模块回调
        self.settings_module.set_hotkey_changed_callback(self._on_hotkey_changed)
        self.settings_module.set_save_path_changed_callback(self._on_save_path_changed)
    
    def run(self) -> None:
        """运行主窗口"""
        try:
            if self.is_autostart_mode:
                self.logger.info("自启动模式：启动主窗口")
            else:
                self.logger.info("正常模式：启动主窗口")
            
            # 创建主窗口
            self.root = tk.Tk()
            self.root.title("截图文字识别工具")
            self.root.geometry("400x300")
            self.root.resizable(False, False)
            
            # 设置窗口居中
            self._center_window()
            
            # 创建界面
            self._create_interface()
            
            # 设置全局快捷键
            self._setup_global_hotkey()
            
            # 启动托盘图标
            if self.config_manager.is_tray_icon_enabled():
                self._start_tray_icon()
            
            # 设置窗口关闭事件
            self.root.protocol("WM_DELETE_WINDOW", self._on_window_close)
            
            self.is_running = True
            
            # 如果是自启动模式，延迟1.5秒后自动关闭窗口
            if self.is_autostart_mode:
                self.logger.info("自启动模式：将在1.5秒后自动关闭窗口")
                self.root.after(1500, self._auto_close_window)
            
            # 启动激活信号检查定时器
            self._start_activation_checker()
            
            # 运行主循环
            self.root.mainloop()
            
        except Exception as e:
            self.error_handler.handle_error(e, "运行主窗口失败")
    
    def _create_interface(self) -> None:
        """创建界面"""
        try:
            # 创建主框架
            main_frame = ttk.Frame(self.root, padding="20")
            main_frame.pack(fill=tk.BOTH, expand=True)
            
            # 标题
            title_label = ttk.Label(main_frame, text="截图文字识别工具", 
                                   font=('Arial', 16, 'bold'))
            title_label.pack(pady=(0, 20))
            
            # 状态标签
            self.status_label = ttk.Label(main_frame, text="就绪", 
                                         font=('Arial', 10), foreground='green')
            self.status_label.pack(pady=(0, 20))
            
            # 快捷键信息
            hotkey_info = ttk.Label(main_frame, 
                                   text=f"快捷键: {self.config_manager.get_hotkey()}", 
                                   font=('Arial', 9), foreground='gray')
            hotkey_info.pack(pady=(0, 20))
            
            # 按钮框架
            button_frame = ttk.Frame(main_frame)
            button_frame.pack(fill=tk.X, pady=(0, 20))
            
            # 截图按钮
            self.screenshot_btn = ttk.Button(button_frame, text="开始截图", 
                                            command=self._start_screenshot)
            self.screenshot_btn.pack(side=tk.LEFT, padx=(0, 10))
            
            # 设置按钮
            settings_btn = ttk.Button(button_frame, text="设置", 
                                     command=self._show_settings)
            settings_btn.pack(side=tk.LEFT, padx=(0, 10))
            
            # 退出按钮
            quit_btn = ttk.Button(button_frame, text="退出", 
                                 command=self._quit_application)
            quit_btn.pack(side=tk.LEFT)
            
            # 使用说明
            help_text = """
使用说明：
1. 按快捷键或点击"开始截图"按钮
2. 拖拽鼠标选择截图区域
3. 系统会自动识别文字并显示结果
4. 可以复制文本或保存到文件
            """
            help_label = ttk.Label(main_frame, text=help_text.strip(), 
                                  font=('Arial', 9), foreground='gray', 
                                  justify=tk.LEFT)
            help_label.pack(fill=tk.X, pady=(20, 0))
            
        except Exception as e:
            self.error_handler.handle_error(e, "创建界面失败")
    
    def _center_window(self) -> None:
        """窗口居中显示"""
        try:
            self.root.update_idletasks()
            width = self.root.winfo_width()
            height = self.root.winfo_height()
            x = (self.root.winfo_screenwidth() - width) // 2
            y = (self.root.winfo_screenheight() - height) // 2
            self.root.geometry(f"{width}x{height}+{x}+{y}")
            
        except Exception as e:
            self.logger.error(f"窗口居中失败: {e}")
    
    def _setup_global_hotkey(self) -> None:
        """设置全局快捷键"""
        try:
            hotkey = self.config_manager.get_hotkey()
            keyboard.add_hotkey(hotkey, self._start_screenshot)
            self.logger.info(f"全局快捷键已设置: {hotkey}")
            
        except Exception as e:
            self.error_handler.handle_error(e, "设置全局快捷键失败")
    
    def _start_tray_icon(self) -> None:
        """启动托盘图标"""
        try:
            if self.tray_icon_module.is_available():
                self.tray_icon_module.start()
                self.logger.info("托盘图标已启动")
            else:
                self.logger.warning("托盘图标不可用")
                
        except Exception as e:
            self.error_handler.handle_error(e, "启动托盘图标失败")
    
    def _start_screenshot(self) -> None:
        """开始截图"""
        try:
            if not self.is_running:
                return
            
            # 更新状态
            self._update_status("准备截图...")
            self.user_feedback_module.update_button_state(
                self.screenshot_btn, False, "截图中..."
            )
            
            # 隐藏主窗口
            if self.root:
                self.root.withdraw()
            
            # 开始截图
            self.screenshot_module.start_screenshot(self._on_screenshot_completed)
            
        except Exception as e:
            self.error_handler.handle_error(e, "开始截图失败")
            self._update_status("截图失败")
            self.user_feedback_module.update_button_state(
                self.screenshot_btn, True, "开始截图"
            )
    
    def _on_screenshot_completed(self, image) -> None:
        """截图完成回调"""
        try:
            # 显示主窗口
            if self.root:
                self.root.deiconify()
            
            # 如果image为None，说明用户按ESC取消了截图
            if image is None:
                self._update_status("截图已取消")
                self.user_feedback_module.update_button_state(
                    self.screenshot_btn, True, "开始截图"
                )
                return
            
            self.current_image = image
            self._update_status("正在识别文字...")
            
            # 在单独线程中执行OCR识别
            ocr_thread = threading.Thread(target=self._perform_ocr, daemon=True)
            ocr_thread.start()
            
        except Exception as e:
            self.error_handler.handle_error(e, "截图完成处理失败")
            self._update_status("处理失败")
            self.user_feedback_module.update_button_state(
                self.screenshot_btn, True, "开始截图"
            )
    
    def _perform_ocr(self) -> None:
        """执行OCR识别"""
        try:
            if not self.current_image:
                return
            
            # 执行OCR识别
            text = self.ocr_module.recognize_text(
                self.current_image, 
                self.config_manager.get_ocr_language()
            )
            
            self.current_text = text
            
            # 在主线程中显示结果
            self.root.after(0, self._show_ocr_result)
            
        except Exception as e:
            self.error_handler.handle_error(e, "OCR识别失败")
            self.root.after(0, lambda: self._update_status("识别失败"))
            self.root.after(0, lambda: self.user_feedback_module.update_button_state(
                self.screenshot_btn, True, "开始截图"
            ))
    
    def _show_ocr_result(self) -> None:
        """显示OCR识别结果"""
        try:
            # 更新状态
            if self.current_text.strip():
                self._update_status("识别完成")
                self.user_feedback_module.show_success_message(
                    self.root, "文字识别完成"
                )
            else:
                self._update_status("未识别到文字")
                self.user_feedback_module.show_info_message(
                    self.root, "未识别到文字，请重试"
                )
            
            # 恢复按钮状态
            self.user_feedback_module.update_button_state(
                self.screenshot_btn, True, "开始截图"
            )
            
            # 显示结果窗口
            if self.current_text.strip():
                callbacks = {
                    'copy': self._copy_text,
                    'save_text': self._save_text,
                    'save_image': self._save_image,
                    'retry': self._start_screenshot
                }
                self.result_display_module.show_result(
                    self.current_text, 
                    self.current_image, 
                    callbacks
                )
            
        except Exception as e:
            self.error_handler.handle_error(e, "显示OCR结果失败")
    
    def _copy_text(self, text: str) -> None:
        """复制文本"""
        try:
            if self.text_operation_module.copy_to_clipboard(text):
                self.user_feedback_module.show_success_message(
                    self.root, "文本已复制到剪贴板"
                )
            else:
                self.user_feedback_module.show_error_message(
                    self.root, "复制失败"
                )
                
        except Exception as e:
            self.error_handler.handle_error(e, "复制文本失败")
    
    def _save_text(self, text: str) -> None:
        """保存文本"""
        try:
            if self.text_operation_module.save_text_to_file(
                text, 
                self.file_management_module.save_text_file(text)
            ):
                self.user_feedback_module.show_success_message(
                    self.root, "文本已保存"
                )
            else:
                self.user_feedback_module.show_error_message(
                    self.root, "保存文本失败"
                )
                
        except Exception as e:
            self.error_handler.handle_error(e, "保存文本失败")
    
    def _save_image(self, image) -> None:
        """保存图片"""
        try:
            image_path = self.file_management_module.save_image_file(image)
            if image_path:
                self.user_feedback_module.show_success_message(
                    self.root, f"图片已保存: {image_path}"
                )
            else:
                self.user_feedback_module.show_error_message(
                    self.root, "保存图片失败"
                )
                
        except Exception as e:
            self.error_handler.handle_error(e, "保存图片失败")
    
    def _on_save_text(self, text: str) -> None:
        """保存文本回调"""
        self._save_text(text)
    
    def _show_settings(self) -> None:
        """显示设置界面"""
        try:
            self.settings_module.show_settings()
            
        except Exception as e:
            self.error_handler.handle_error(e, "显示设置界面失败")
    
    def _on_hotkey_changed(self, hotkey: str) -> None:
        """快捷键变更回调"""
        try:
            # 清除旧的快捷键
            keyboard.unhook_all_hotkeys()
            
            # 设置新的快捷键
            keyboard.add_hotkey(hotkey, self._start_screenshot)
            
            self.logger.info(f"快捷键已更新: {hotkey}")
            
        except Exception as e:
            self.error_handler.handle_error(e, "更新快捷键失败")
    
    def _on_save_path_changed(self, path: str) -> None:
        """保存路径变更回调"""
        try:
            self.file_management_module.set_base_path(path)
            self.logger.info(f"保存路径已更新: {path}")
            
        except Exception as e:
            self.error_handler.handle_error(e, "更新保存路径失败")
    
    def _update_status(self, status: str) -> None:
        """更新状态"""
        try:
            if self.status_label:
                self.status_label.configure(text=status)
                
        except Exception as e:
            self.logger.error(f"更新状态失败: {e}")
    
    def _on_window_close(self) -> None:
        """窗口关闭事件"""
        self._minimize_to_tray()
    
    def _minimize_to_tray(self) -> None:
        """最小化到托盘"""
        try:
            if self.config_manager.is_tray_icon_enabled():
                # 隐藏主窗口
                if self.root:
                    self.root.withdraw()
                self.logger.info("程序已最小化到托盘")
            else:
                # 如果托盘图标被禁用，则完全退出
                self._quit_application()
                
        except Exception as e:
            self.error_handler.handle_error(e, "最小化到托盘失败")
    
    def _restore_from_tray(self) -> None:
        """从托盘恢复窗口"""
        try:
            if self.root:
                self.root.deiconify()
                self.root.lift()
                self.root.focus_force()
                self.logger.info("程序已从托盘恢复")
                
        except Exception as e:
            self.error_handler.handle_error(e, "从托盘恢复失败")
    
    def _quit_application(self) -> None:
        """退出应用程序"""
        try:
            self.is_running = False
            
            # 停止托盘图标
            self.tray_icon_module.stop()
            
            # 清除快捷键
            keyboard.unhook_all_hotkeys()
            
            # 关闭所有反馈窗口
            self.user_feedback_module.close_all_feedback()
            
            # 清理单实例锁
            self.single_instance_manager.remove_lock()
            
            # 关闭主窗口
            if self.root:
                self.root.quit()
                self.root.destroy()
            
            self.logger.info("应用程序已退出")
            
        except Exception as e:
            self.error_handler.handle_error(e, "退出应用程序失败")
    
    def _start_activation_checker(self) -> None:
        """启动激活信号检查器"""
        def check_activation():
            try:
                if self.single_instance_manager.check_activation_signal():
                    self.logger.info("收到激活信号，显示主窗口")
                    self._restore_from_tray()
            except Exception as e:
                self.logger.error(f"检查激活信号失败: {e}")
            
            # 每500ms检查一次
            if self.is_running and self.root:
                self.root.after(500, check_activation)
        
        # 启动检查
        if self.root:
            self.root.after(500, check_activation)
    
    def stop(self) -> None:
        """停止主窗口"""
        self._quit_application()
