"""
主模块测试

测试main模块中的功能。
"""

import pytest
from screenshot_ocr_tool.main import ScreenshotOCRTool


class TestScreenshotOCRTool:
    """测试ScreenshotOCRTool类"""
    
    def test_initialization(self):
        """测试初始化"""
        app = ScreenshotOCRTool()
        assert app.config_manager is not None
        assert app.error_handler is not None
        assert app.main_window is None
    
    def test_setup_logging(self):
        """测试日志设置"""
        app = ScreenshotOCRTool()
        assert app.logger is not None
    
    def test_initialize_config(self):
        """测试配置初始化"""
        app = ScreenshotOCRTool()
        # 配置应该被加载
        assert app.config_manager.config is not None
