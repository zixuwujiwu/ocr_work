"""
配置管理模块

负责配置文件的读写和管理。
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional
import logging


class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_dir: Optional[str] = None):
        """
        初始化配置管理器
        
        Args:
            config_dir: 配置文件目录，默认为项目根目录下的config文件夹
        """
        self.logger = logging.getLogger(__name__)
        
        # 设置配置目录
        if config_dir is None:
            # 获取项目根目录
            current_dir = Path(__file__).parent
            project_root = current_dir.parent.parent.parent
            self.config_dir = project_root / "config"
        else:
            self.config_dir = Path(config_dir)
        
        # 确保配置目录存在
        self.config_dir.mkdir(exist_ok=True)
        
        # 配置文件路径
        self.config_file = self.config_dir / "config.json"
        
        # 默认配置
        self.default_config = {
            "hotkey": "ctrl+shift+s",
            "save_path": str(Path.home() / "Documents" / "ScreenshotOCR"),
            "auto_start": False,
            "tray_icon": True,
            "ocr_language": "chi_sim+eng",
            "window_position": {
                "x": 100,
                "y": 100
            },
            "window_size": {
                "width": 400,
                "height": 300
            },
            "file_naming": "YYYYMMDD_HHMMSS",
            "auto_save": True,
            "show_notifications": True
        }
        
        self.config: Dict[str, Any] = {}
    
    def load_config(self) -> Dict[str, Any]:
        """
        加载配置文件
        
        Returns:
            配置字典
        """
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
                self.logger.info("配置文件加载成功")
            else:
                self.config = self.default_config.copy()
                self.save_config()
                self.logger.info("使用默认配置并创建配置文件")
            
            return self.config
            
        except Exception as e:
            self.logger.error(f"配置文件加载失败: {e}")
            self.config = self.default_config.copy()
            return self.config
    
    def save_config(self) -> bool:
        """
        保存配置文件
        
        Returns:
            是否保存成功
        """
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
            self.logger.info("配置文件保存成功")
            return True
            
        except Exception as e:
            self.logger.error(f"配置文件保存失败: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值
        
        Args:
            key: 配置键名
            default: 默认值
            
        Returns:
            配置值
        """
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """
        设置配置值
        
        Args:
            key: 配置键名
            value: 配置值
        """
        self.config[key] = value
    
    def update(self, config_dict: Dict[str, Any]) -> None:
        """
        批量更新配置
        
        Args:
            config_dict: 配置字典
        """
        self.config.update(config_dict)
    
    def reset_to_default(self) -> None:
        """重置为默认配置"""
        self.config = self.default_config.copy()
        self.save_config()
        self.logger.info("配置已重置为默认值")
    
    def get_save_path(self) -> Path:
        """
        获取保存路径
        
        Returns:
            保存路径对象
        """
        save_path = Path(self.get("save_path", self.default_config["save_path"]))
        save_path.mkdir(parents=True, exist_ok=True)
        return save_path
    
    def get_hotkey(self) -> str:
        """
        获取快捷键
        
        Returns:
            快捷键字符串
        """
        return self.get("hotkey", self.default_config["hotkey"])
    
    def is_auto_start(self) -> bool:
        """
        是否自启动
        
        Returns:
            是否自启动
        """
        return self.get("auto_start", self.default_config["auto_start"])
    
    def is_tray_icon_enabled(self) -> bool:
        """
        是否启用托盘图标
        
        Returns:
            是否启用托盘图标
        """
        return self.get("tray_icon", self.default_config["tray_icon"])
    
    def get_ocr_language(self) -> str:
        """
        获取OCR语言设置
        
        Returns:
            OCR语言代码
        """
        return self.get("ocr_language", self.default_config["ocr_language"])








