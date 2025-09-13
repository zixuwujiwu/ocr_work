"""
功能模块包

包含截图文字识别工具的所有核心功能模块。
"""

from .screenshot_module import ScreenshotModule
from .ocr_module import OCRModule
from .result_display_module import ResultDisplayModule
from .text_operation_module import TextOperationModule
from .file_management_module import FileManagementModule
from .tray_icon_module import TrayIconModule
from .settings_module import SettingsModule
from .config_manager import ConfigManager
from .error_handler import ErrorHandler
from .user_feedback_module import UserFeedbackModule
from .auto_start_module import AutoStartModule

__all__ = [
    "ScreenshotModule",
    "OCRModule", 
    "ResultDisplayModule",
    "TextOperationModule",
    "FileManagementModule",
    "TrayIconModule",
    "SettingsModule",
    "ConfigManager",
    "ErrorHandler",
    "UserFeedbackModule",
    "AutoStartModule",
]
