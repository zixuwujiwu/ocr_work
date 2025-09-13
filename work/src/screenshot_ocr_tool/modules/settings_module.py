"""
设置界面模块

负责设置界面的显示和配置管理。
"""

import logging
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from typing import Optional, Callable, Dict, Any
import keyboard
from .startup_manager import StartupManager


class SettingsModule:
    """设置界面模块"""
    
    def __init__(self, config_manager, error_handler):
        """
        初始化设置界面模块
        
        Args:
            config_manager: 配置管理器
            error_handler: 错误处理器
        """
        self.logger = logging.getLogger(__name__)
        self.config_manager = config_manager
        self.error_handler = error_handler
        self.startup_manager = StartupManager()
        
        self.settings_window: Optional[tk.Toplevel] = None
        self.hotkey_var: Optional[tk.StringVar] = None
        self.save_path_var: Optional[tk.StringVar] = None
        self.auto_start_var: Optional[tk.BooleanVar] = None
        self.tray_icon_var: Optional[tk.BooleanVar] = None
        self.ocr_language_var: Optional[tk.StringVar] = None
        
        # 回调函数
        self.hotkey_changed_callback: Optional[Callable] = None
        self.save_path_changed_callback: Optional[Callable] = None
    
    def show_settings(self) -> None:
        """显示设置界面"""
        try:
            if self.settings_window and self.settings_window.winfo_exists():
                # 如果窗口已存在，则激活它
                self.settings_window.lift()
                self.settings_window.focus_force()
                return
            
            self._create_settings_window()
            self._load_current_settings()
            self.logger.info("设置界面已显示")
            
        except Exception as e:
            self.error_handler.handle_error(e, "显示设置界面失败")
    
    def _create_settings_window(self) -> None:
        """创建设置窗口"""
        self.settings_window = tk.Toplevel()
        self.settings_window.title("设置 - 截图文字识别工具")
        self.settings_window.resizable(False, False)
        self.settings_window.geometry("500x500")
        
        # 设置窗口居中
        self._center_window()
        
        # 创建滚动框架
        canvas = tk.Canvas(self.settings_window)
        scrollbar = ttk.Scrollbar(self.settings_window, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # 创建主框架
        main_frame = ttk.Frame(scrollable_frame, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 布局滚动组件
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # 创建设置项
        self._create_hotkey_settings(main_frame)
        self._create_path_settings(main_frame)
        self._create_general_settings(main_frame)
        self._create_ocr_settings(main_frame)
        self._create_buttons(main_frame)
        
        # 绑定窗口关闭事件
        self.settings_window.protocol("WM_DELETE_WINDOW", self._on_window_close)
    
    def _center_window(self) -> None:
        """窗口居中显示"""
        self.settings_window.update_idletasks()
        width = self.settings_window.winfo_width()
        height = self.settings_window.winfo_height()
        x = (self.settings_window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.settings_window.winfo_screenheight() // 2) - (height // 2)
        self.settings_window.geometry(f"{width}x{height}+{x}+{y}")
    
    def _create_hotkey_settings(self, parent: ttk.Frame) -> None:
        """创建快捷键设置"""
        # 快捷键设置框架
        hotkey_frame = ttk.LabelFrame(parent, text="快捷键设置", padding="10")
        hotkey_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 快捷键输入
        ttk.Label(hotkey_frame, text="截图快捷键:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        
        self.hotkey_var = tk.StringVar()
        hotkey_entry = ttk.Entry(hotkey_frame, textvariable=self.hotkey_var, width=20)
        hotkey_entry.grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        
        # 测试按钮
        test_btn = ttk.Button(hotkey_frame, text="测试", command=self._test_hotkey)
        test_btn.grid(row=0, column=2)
        
        # 提示标签
        ttk.Label(hotkey_frame, text="格式: ctrl+shift+s (支持: ctrl, alt, shift, win + 字母/数字)", 
                 font=('Arial', 8), foreground='gray').grid(row=1, column=0, columnspan=3, sticky=tk.W, pady=(5, 0))
    
    def _create_path_settings(self, parent: ttk.Frame) -> None:
        """创建路径设置"""
        # 路径设置框架
        path_frame = ttk.LabelFrame(parent, text="保存路径设置", padding="10")
        path_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 保存路径
        ttk.Label(path_frame, text="保存路径:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        
        self.save_path_var = tk.StringVar()
        path_entry = ttk.Entry(path_frame, textvariable=self.save_path_var, width=30)
        path_entry.grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        
        # 浏览按钮
        browse_btn = ttk.Button(path_frame, text="浏览", command=self._browse_save_path)
        browse_btn.grid(row=0, column=2)
    
    def _create_general_settings(self, parent: ttk.Frame) -> None:
        """创建常规设置"""
        # 常规设置框架
        general_frame = ttk.LabelFrame(parent, text="常规设置", padding="10")
        general_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 自启动
        self.auto_start_var = tk.BooleanVar()
        auto_start_check = ttk.Checkbutton(general_frame, text="开机自启动", 
                                          variable=self.auto_start_var)
        auto_start_check.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # 托盘图标
        self.tray_icon_var = tk.BooleanVar()
        tray_icon_check = ttk.Checkbutton(general_frame, text="显示托盘图标", 
                                         variable=self.tray_icon_var)
        tray_icon_check.grid(row=1, column=0, sticky=tk.W)
    
    def _create_ocr_settings(self, parent: ttk.Frame) -> None:
        """创建OCR设置"""
        # OCR设置框架
        ocr_frame = ttk.LabelFrame(parent, text="OCR设置", padding="10")
        ocr_frame.pack(fill=tk.X, pady=(0, 10))
        
        # OCR语言
        ttk.Label(ocr_frame, text="识别语言:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        
        self.ocr_language_var = tk.StringVar()
        ocr_combo = ttk.Combobox(ocr_frame, textvariable=self.ocr_language_var, 
                                values=["chi_sim+eng", "eng", "chi_sim"], 
                                state="readonly", width=15)
        ocr_combo.grid(row=0, column=1, sticky=tk.W)
        
        # 提示标签
        ttk.Label(ocr_frame, text="chi_sim+eng: 中英文, eng: 英文, chi_sim: 中文", 
                 font=('Arial', 8), foreground='gray').grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(5, 0))
    
    def _create_buttons(self, parent: ttk.Frame) -> None:
        """创建按钮"""
        # 按钮框架
        button_frame = ttk.Frame(parent)
        button_frame.pack(fill=tk.X, pady=(20, 10))
        
        # 添加分隔线
        separator = ttk.Separator(button_frame, orient='horizontal')
        separator.pack(fill=tk.X, pady=(0, 10))
        
        # 按钮容器
        btn_container = ttk.Frame(button_frame)
        btn_container.pack(fill=tk.X)
        
        # 保存并关闭按钮（主要按钮）
        save_btn = ttk.Button(btn_container, text="保存设置", command=self._on_ok_clicked)
        save_btn.pack(side=tk.RIGHT, padx=(5, 0))
        
        # 取消按钮
        cancel_btn = ttk.Button(btn_container, text="取消", command=self._on_cancel_clicked)
        cancel_btn.pack(side=tk.RIGHT, padx=(0, 5))
        
        # 应用按钮（不关闭窗口）
        apply_btn = ttk.Button(btn_container, text="应用", command=self._on_apply_clicked)
        apply_btn.pack(side=tk.RIGHT, padx=(0, 5))
    
    def _load_current_settings(self) -> None:
        """加载当前设置"""
        try:
            # 加载快捷键
            self.hotkey_var.set(self.config_manager.get_hotkey())
            
            # 加载保存路径
            self.save_path_var.set(self.config_manager.get("save_path", ""))
            
            # 加载自启动设置（从注册表获取实际状态）
            actual_auto_start = self.startup_manager.is_auto_start_enabled()
            self.auto_start_var.set(actual_auto_start)
            
            # 同步配置文件中的自启动设置
            self.config_manager.set("auto_start", actual_auto_start)
            
            # 加载托盘图标设置
            self.tray_icon_var.set(self.config_manager.is_tray_icon_enabled())
            
            # 加载OCR语言设置
            self.ocr_language_var.set(self.config_manager.get_ocr_language())
            
        except Exception as e:
            self.error_handler.handle_error(e, "加载当前设置失败")
    
    def _test_hotkey(self) -> None:
        """测试快捷键"""
        try:
            hotkey = self.hotkey_var.get().strip()
            if not hotkey:
                messagebox.showwarning("警告", "请输入快捷键")
                return
            
            # 验证快捷键格式
            from ..gui.hotkey_manager import HotkeyManager
            hotkey_manager = HotkeyManager()
            
            is_valid, error_msg = hotkey_manager.validate_hotkey(hotkey)
            if is_valid:
                messagebox.showinfo("提示", f"快捷键 '{hotkey}' 格式正确")
            else:
                messagebox.showerror("错误", f"快捷键格式错误: {error_msg}")
            
        except Exception as e:
            self.error_handler.handle_error(e, "测试快捷键失败")
    
    def _browse_save_path(self) -> None:
        """浏览保存路径"""
        try:
            path = filedialog.askdirectory(title="选择保存路径")
            if path:
                self.save_path_var.set(path)
                
        except Exception as e:
            self.error_handler.handle_error(e, "浏览保存路径失败")
    
    def _on_ok_clicked(self) -> None:
        """确定按钮点击事件"""
        self._apply_settings()
        self._close_window()
    
    def _on_cancel_clicked(self) -> None:
        """取消按钮点击事件"""
        self._close_window()
    
    def _on_apply_clicked(self) -> None:
        """应用按钮点击事件"""
        self._apply_settings()
    
    def _apply_settings(self) -> None:
        """应用设置"""
        try:
            # 保存快捷键
            hotkey = self.hotkey_var.get().strip()
            if hotkey:
                # 验证快捷键格式
                from ..gui.hotkey_manager import HotkeyManager
                hotkey_manager = HotkeyManager()
                
                is_valid, error_msg = hotkey_manager.validate_hotkey(hotkey)
                if not is_valid:
                    messagebox.showerror("错误", f"快捷键格式错误: {error_msg}")
                    return
                
                # 检查快捷键是否可用
                if not hotkey_manager.is_hotkey_available(hotkey):
                    messagebox.showwarning("警告", f"快捷键 '{hotkey}' 可能与其他程序冲突")
                
                self.config_manager.set("hotkey", hotkey)
                if self.hotkey_changed_callback:
                    self.hotkey_changed_callback(hotkey)
            
            # 保存保存路径
            save_path = self.save_path_var.get().strip()
            if save_path:
                self.config_manager.set("save_path", save_path)
                if self.save_path_changed_callback:
                    self.save_path_changed_callback(save_path)
            
            # 保存自启动设置
            auto_start_enabled = self.auto_start_var.get()
            self.config_manager.set("auto_start", auto_start_enabled)
            
            # 应用自启动设置
            if auto_start_enabled:
                if not self.startup_manager.enable_auto_start():
                    messagebox.showwarning("警告", "启用自启动失败，请检查权限")
            else:
                if not self.startup_manager.disable_auto_start():
                    messagebox.showwarning("警告", "禁用自启动失败")
            
            # 保存托盘图标设置
            self.config_manager.set("tray_icon", self.tray_icon_var.get())
            
            # 保存OCR语言设置
            self.config_manager.set("ocr_language", self.ocr_language_var.get())
            
            # 保存配置
            if self.config_manager.save_config():
                messagebox.showinfo("提示", "设置已保存")
            else:
                messagebox.showerror("错误", "保存设置失败")
                
        except Exception as e:
            self.error_handler.handle_error(e, "应用设置失败")
    
    def _on_window_close(self) -> None:
        """窗口关闭事件"""
        self._close_window()
    
    def _close_window(self) -> None:
        """关闭窗口"""
        if self.settings_window:
            self.settings_window.destroy()
            self.settings_window = None
    
    def set_hotkey_changed_callback(self, callback: Callable) -> None:
        """
        设置快捷键变更回调函数
        
        Args:
            callback: 回调函数
        """
        self.hotkey_changed_callback = callback
    
    def set_save_path_changed_callback(self, callback: Callable) -> None:
        """
        设置保存路径变更回调函数
        
        Args:
            callback: 回调函数
        """
        self.save_path_changed_callback = callback
