"""
主程序入口

截图文字识别工具的主程序，负责初始化和启动应用程序。
"""

import sys
import os
import logging
from typing import Optional

from .modules.config_manager import ConfigManager
from .modules.error_handler import ErrorHandler
from .gui.main_window import MainWindow


class ScreenshotOCRTool:
    """截图文字识别工具主类"""
    
    def __init__(self):
        """初始化应用程序"""
        self.config_manager = ConfigManager()
        self.error_handler = ErrorHandler()
        self.main_window: Optional[MainWindow] = None
        
        # 设置日志
        self._setup_logging()
        
        # 初始化配置
        self._initialize_config()
    
    def _setup_logging(self) -> None:
        """设置日志配置"""
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        
        self.logger = logging.getLogger(__name__)
    
    def _initialize_config(self) -> None:
        """初始化配置"""
        try:
            self.config_manager.load_config()
            self.logger.info("配置加载成功")
        except Exception as e:
            self.error_handler.handle_error(e, "配置初始化失败")
    
    def _is_autostart_mode(self) -> bool:
        """检查是否为自启动模式"""
        # 检查命令行参数
        if '--autostart' in sys.argv:
            return True
        
        # 检查环境变量
        if os.environ.get('SCREENSHOT_OCR_AUTOSTART') == '1':
            return True
        
        return False
    
    def run(self) -> None:
        """运行应用程序"""
        try:
            self.logger.info("启动截图文字识别工具")
            
            # 创建主窗口
            self.main_window = MainWindow(self.config_manager, self.error_handler)
            
            # 启动GUI
            self.main_window.run()
            
        except Exception as e:
            self.error_handler.handle_error(e, "应用程序启动失败")
            sys.exit(1)
    
    def stop(self) -> None:
        """停止应用程序"""
        try:
            if self.main_window:
                self.main_window.stop()
            self.logger.info("应用程序已停止")
        except Exception as e:
            self.error_handler.handle_error(e, "应用程序停止失败")


def main():
    """主函数入口"""
    app = ScreenshotOCRTool()
    try:
        app.run()
    except KeyboardInterrupt:
        app.stop()
    except Exception as e:
        logging.error(f"应用程序异常退出: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()


