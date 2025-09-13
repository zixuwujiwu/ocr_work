"""
截图文字识别工具

一个基于Python的桌面截图文字识别工具，通过快捷键快速截取屏幕区域并自动识别文字内容。

主要功能：
- 快捷键触发截图
- OCR文字识别
- 结果展示和操作
- 文件管理
- 系统集成
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# 导入主要类和函数
from .main import ScreenshotOCRTool

__all__ = [
    "__version__",
    "__author__", 
    "__email__",
    "ScreenshotOCRTool",
]








