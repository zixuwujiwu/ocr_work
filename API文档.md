# 截图文字识别工具 - API文档

## 概述

本文档详细描述了截图文字识别工具各个模块的API接口，包括类、方法、参数和返回值。开发者可以通过本文档了解如何调用各个模块的功能。

## 核心模块API

### 1. 主程序入口 (main.py)

#### `main()`
应用程序的主入口点。

**参数**: 无

**返回值**: 无

**异常**: 
- `ImportError`: 模块导入失败
- `Exception`: 其他启动错误

**示例**:
```python
from screenshot_ocr_tool.main import main
main()
```

### 2. 主窗口 (main_window.py)

#### `MainWindow(config)`
主窗口类，负责协调各个模块。

**参数**:
- `config` (dict): 配置字典

**方法**:

##### `run()`
启动主窗口并进入事件循环。

**参数**: 无

**返回值**: 无

##### `_on_screenshot_completed(image)`
截图完成回调。

**参数**:
- `image` (PIL.Image or None): 截取的图像，None表示取消

**返回值**: 无

##### `_on_ocr_completed(text)`
OCR识别完成回调。

**参数**:
- `text` (str): 识别的文字内容

**返回值**: 无

##### `_on_save_text(text)`
保存文本回调。

**参数**:
- `text` (str): 要保存的文本

**返回值**: 无

##### `_on_save_image(image)`
保存图片回调。

**参数**:
- `image` (PIL.Image): 要保存的图片

**返回值**: 无

**示例**:
```python
from screenshot_ocr_tool.gui.main_window import MainWindow

config = {"hotkey": "ctrl+shift+q", "save_path": "./data"}
app = MainWindow(config)
app.run()
```

### 3. 截图模块 (screenshot_module.py)

#### `ScreenshotModule(callback)`
截图模块类。

**参数**:
- `callback` (callable): 截图完成回调函数

**方法**:

##### `start_screenshot()`
开始截图流程。

**参数**: 无

**返回值**: 无

**异常**:
- `Exception`: 截图失败

##### `_create_screenshot_window()`
创建截图选择窗口。

**参数**: 无

**返回值**: 无

##### `_capture_screenshot(x1, y1, x2, y2)`
捕获指定区域的截图。

**参数**:
- `x1` (int): 左上角X坐标
- `y1` (int): 左上角Y坐标
- `x2` (int): 右下角X坐标
- `y2` (int): 右下角Y坐标

**返回值**: `PIL.Image` - 截取的图像

**异常**:
- `Exception`: 截图失败

**示例**:
```python
from screenshot_ocr_tool.modules.screenshot_module import ScreenshotModule

def on_screenshot_done(image):
    if image:
        print("截图完成")
    else:
        print("截图取消")

screenshot_module = ScreenshotModule(on_screenshot_done)
screenshot_module.start_screenshot()
```

### 4. OCR识别模块 (ocr_module.py)

#### `OCRModule()`
OCR识别模块类。

**方法**:

##### `recognize_text(image, language='chi_sim+eng')`
识别图像中的文字。

**参数**:
- `image` (PIL.Image): 要识别的图像
- `language` (str): OCR语言，默认为'chi_sim+eng'

**返回值**: `str` - 识别的文字内容

**异常**:
- `Exception`: OCR识别失败

##### `get_supported_languages()`
获取支持的OCR语言列表。

**参数**: 无

**返回值**: `list` - 支持的语言列表

**示例**:
```python
from screenshot_ocr_tool.modules.ocr_module import OCRModule
from PIL import Image

ocr_module = OCRModule()
image = Image.open("screenshot.png")
text = ocr_module.recognize_text(image)
print(f"识别结果: {text}")
```

### 5. 文件管理模块 (file_management_module.py)

#### `FileManagementModule(base_path)`
文件管理模块类。

**参数**:
- `base_path` (str): 文件保存的基础路径

**方法**:

##### `save_text_file(text)`
保存文本到文件。

**参数**:
- `text` (str): 要保存的文本内容

**返回值**: `str` - 保存的文件路径

**异常**:
- `Exception`: 文件保存失败

##### `save_image_file(image)`
保存图片到文件。

**参数**:
- `image` (PIL.Image): 要保存的图片

**返回值**: `str` - 保存的文件路径

**异常**:
- `Exception`: 文件保存失败

##### `save_text_and_image(text, image)`
同时保存文本和图片。

**参数**:
- `text` (str): 要保存的文本内容
- `image` (PIL.Image): 要保存的图片

**返回值**: `tuple` - (文本文件路径, 图片文件路径)

**异常**:
- `Exception`: 文件保存失败

##### `get_save_directory()`
获取当前保存目录。

**参数**: 无

**返回值**: `str` - 当前保存目录路径

**示例**:
```python
from screenshot_ocr_tool.modules.file_management_module import FileManagementModule

file_manager = FileManagementModule("./data")
text_path = file_manager.save_text_file("识别的文字内容")
image_path = file_manager.save_image_file(image)
```

### 6. 快捷键管理 (hotkey_manager.py)

#### `HotkeyManager()`
快捷键管理类。

**方法**:

##### `register_hotkey(hotkey, callback)`
注册全局快捷键。

**参数**:
- `hotkey` (str): 快捷键组合，如'ctrl+shift+q'
- `callback` (callable): 快捷键回调函数

**返回值**: `bool` - 注册是否成功

**异常**:
- `Exception`: 快捷键注册失败

##### `unregister_hotkey(hotkey)`
注销全局快捷键。

**参数**:
- `hotkey` (str): 要注销的快捷键

**返回值**: `bool` - 注销是否成功

##### `validate_hotkey(hotkey)`
验证快捷键格式。

**参数**:
- `hotkey` (str): 要验证的快捷键

**返回值**: `bool` - 快捷键格式是否有效

##### `is_hotkey_available(hotkey)`
检查快捷键是否可用。

**参数**:
- `hotkey` (str): 要检查的快捷键

**返回值**: `bool` - 快捷键是否可用

**示例**:
```python
from screenshot_ocr_tool.modules.hotkey_manager import HotkeyManager

def on_hotkey_pressed():
    print("快捷键被按下")

hotkey_manager = HotkeyManager()
success = hotkey_manager.register_hotkey("ctrl+shift+q", on_hotkey_pressed)
if success:
    print("快捷键注册成功")
```

### 7. 自启动管理 (startup_manager.py)

#### `StartupManager(app_name='ScreenshotOCR')`
自启动管理类。

**参数**:
- `app_name` (str): 应用程序名称

**方法**:

##### `is_auto_start_enabled()`
检查是否已启用自启动。

**参数**: 无

**返回值**: `bool` - 是否已启用自启动

##### `enable_auto_start()`
启用自启动。

**参数**: 无

**返回值**: `bool` - 启用是否成功

**异常**:
- `Exception`: 自启动启用失败

##### `disable_auto_start()`
禁用自启动。

**参数**: 无

**返回值**: `bool` - 禁用是否成功

**异常**:
- `Exception`: 自启动禁用失败

##### `get_auto_start_path()`
获取当前自启动路径。

**参数**: 无

**返回值**: `str or None` - 自启动路径，未设置则返回None

##### `get_auto_start_type()`
获取自启动类型。

**参数**: 无

**返回值**: `str` - 自启动类型：'shortcut', 'registry', 'none'

**示例**:
```python
from screenshot_ocr_tool.modules.startup_manager import StartupManager

startup_manager = StartupManager()
if not startup_manager.is_auto_start_enabled():
    success = startup_manager.enable_auto_start()
    if success:
        print("自启动已启用")
```

### 8. 系统托盘 (tray_icon_module.py)

#### `TrayIconModule(show_callback, quit_callback)`
系统托盘类。

**参数**:
- `show_callback` (callable): 显示窗口回调函数
- `quit_callback` (callable): 退出程序回调函数

**方法**:

##### `start()`
启动托盘图标。

**参数**: 无

**返回值**: 无

##### `stop()`
停止托盘图标。

**参数**: 无

**返回值**: 无

##### `update_icon(icon_path)`
更新托盘图标。

**参数**:
- `icon_path` (str): 新图标路径

**返回值**: 无

##### `show_notification(title, message)`
显示系统通知。

**参数**:
- `title` (str): 通知标题
- `message` (str): 通知内容

**返回值**: 无

**示例**:
```python
from screenshot_ocr_tool.modules.tray_icon_module import TrayIconModule

def show_window():
    print("显示主窗口")

def quit_app():
    print("退出程序")

tray_icon = TrayIconModule(show_window, quit_app)
tray_icon.start()
```

### 9. 配置管理 (config_manager.py)

#### `ConfigManager(config_file='config.json')`
配置管理类。

**参数**:
- `config_file` (str): 配置文件路径

**方法**:

##### `load_config()`
加载配置文件。

**参数**: 无

**返回值**: `dict` - 配置字典

**异常**:
- `Exception`: 配置文件加载失败

##### `save_config(config)`
保存配置文件。

**参数**:
- `config` (dict): 要保存的配置字典

**返回值**: `bool` - 保存是否成功

**异常**:
- `Exception`: 配置文件保存失败

##### `get_default_config()`
获取默认配置。

**参数**: 无

**返回值**: `dict` - 默认配置字典

##### `validate_config(config)`
验证配置有效性。

**参数**:
- `config` (dict): 要验证的配置字典

**返回值**: `bool` - 配置是否有效

**示例**:
```python
from screenshot_ocr_tool.utils.config_manager import ConfigManager

config_manager = ConfigManager()
config = config_manager.load_config()
config['hotkey'] = 'ctrl+shift+q'
config_manager.save_config(config)
```

### 10. 错误处理 (error_handler.py)

#### `ErrorHandler()`
错误处理类。

**方法**:

##### `handle_exception(exception, context='')`
处理异常。

**参数**:
- `exception` (Exception): 异常对象
- `context` (str): 异常上下文信息

**返回值**: 无

##### `log_error(message, exception=None)`
记录错误日志。

**参数**:
- `message` (str): 错误消息
- `exception` (Exception, optional): 异常对象

**返回值**: 无

##### `show_error_dialog(title, message)`
显示错误对话框。

**参数**:
- `title` (str): 对话框标题
- `message` (str): 错误消息

**返回值**: 无

**示例**:
```python
from screenshot_ocr_tool.utils.error_handler import ErrorHandler

error_handler = ErrorHandler()
try:
    # 可能出错的代码
    pass
except Exception as e:
    error_handler.handle_exception(e, "截图操作")
```

### 11. 单实例管理 (single_instance.py)

#### `SingleInstanceManager(lock_file='.lock', pid_file='.pid')`
单实例管理类。

**参数**:
- `lock_file` (str): 锁文件路径
- `pid_file` (str): PID文件路径

**方法**:

##### `is_already_running()`
检查是否已有实例在运行。

**参数**: 无

**返回值**: `bool` - 是否已有实例运行

##### `create_lock()`
创建锁文件。

**参数**: 无

**返回值**: `bool` - 创建是否成功

##### `remove_lock()`
移除锁文件。

**参数**: 无

**返回值**: 无

##### `send_activation_signal(pid)`
发送激活信号。

**参数**:
- `pid` (int): 目标进程PID

**返回值**: `bool` - 发送是否成功

##### `check_activation_signal()`
检查激活信号。

**参数**: 无

**返回值**: `bool` - 是否收到激活信号

**示例**:
```python
from screenshot_ocr_tool.utils.single_instance import SingleInstanceManager

single_instance = SingleInstanceManager()
if single_instance.is_already_running():
    print("程序已在运行")
else:
    single_instance.create_lock()
    # 运行程序
```

## 工具函数API

### 1. 启动脚本 (run.py)

#### `is_autostart_mode()`
检查是否为自启动模式。

**参数**: 无

**返回值**: `bool` - 是否为自启动模式

**检查方式**:
1. 命令行参数 `--autostart`
2. 环境变量 `SCREENSHOT_OCR_AUTOSTART='1'`
3. 父进程检查

### 2. 静默启动器 (silent_launcher.py)

#### `hide_console()`
隐藏控制台窗口。

**参数**: 无

**返回值**: 无

**功能**:
- 使用ctypes隐藏控制台
- 重定向标准输入输出到空设备

#### `main()`
静默启动器主函数。

**参数**: 无

**返回值**: 无

## 配置API

### 配置文件格式

配置文件采用JSON格式，包含以下字段：

```json
{
    "hotkey": "ctrl+shift+q",           // 全局快捷键
    "save_path": "./data",              // 文件保存路径
    "auto_start": false,                // 是否开机自启动
    "ocr_language": "chi_sim+eng",      // OCR识别语言
    "window_geometry": "800x600",       // 窗口大小
    "theme": "default",                 // 界面主题
    "tray_enabled": true,               // 是否启用托盘图标
    "minimize_to_tray": true,           // 是否最小化到托盘
    "auto_close_delay": 1.5,            // 自启动自动关闭延迟（秒）
    "log_level": "INFO",                // 日志级别
    "log_file": "app.log"               // 日志文件路径
}
```

### 配置字段说明

| 字段 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| hotkey | string | "ctrl+shift+q" | 全局快捷键组合 |
| save_path | string | "./data" | 文件保存的基础路径 |
| auto_start | boolean | false | 是否开机自启动 |
| ocr_language | string | "chi_sim+eng" | OCR识别语言 |
| window_geometry | string | "800x600" | 主窗口大小 |
| theme | string | "default" | 界面主题 |
| tray_enabled | boolean | true | 是否启用托盘图标 |
| minimize_to_tray | boolean | true | 关闭窗口时是否最小化到托盘 |
| auto_close_delay | number | 1.5 | 自启动模式下的自动关闭延迟 |
| log_level | string | "INFO" | 日志记录级别 |
| log_file | string | "app.log" | 日志文件路径 |

## 事件系统API

### 事件类型

应用程序使用回调函数进行模块间通信，主要事件类型包括：

1. **截图事件**
   - `on_screenshot_completed(image)`: 截图完成
   - `on_screenshot_cancelled()`: 截图取消

2. **OCR事件**
   - `on_ocr_completed(text)`: OCR识别完成
   - `on_ocr_failed(error)`: OCR识别失败

3. **文件操作事件**
   - `on_save_text(text)`: 保存文本
   - `on_save_image(image)`: 保存图片
   - `on_save_completed(path)`: 保存完成

4. **系统事件**
   - `on_hotkey_pressed()`: 快捷键按下
   - `on_window_closed()`: 窗口关闭
   - `on_tray_clicked()`: 托盘图标点击

### 事件处理示例

```python
# 截图完成事件处理
def on_screenshot_completed(image):
    if image:
        # 开始OCR识别
        ocr_module.recognize_text_async(image, on_ocr_completed)
    else:
        print("截图被取消")

# OCR完成事件处理
def on_ocr_completed(text):
    if text:
        # 显示识别结果
        result_display.show_result(text, image)
    else:
        print("OCR识别失败")

# 保存文本事件处理
def on_save_text(text):
    try:
        path = file_manager.save_text_file(text)
        print(f"文本已保存到: {path}")
    except Exception as e:
        print(f"保存失败: {e}")
```

## 异常处理API

### 异常类型

应用程序定义了以下自定义异常类型：

1. **配置异常**
   - `ConfigError`: 配置相关错误
   - `ConfigValidationError`: 配置验证错误

2. **文件异常**
   - `FileError`: 文件操作错误
   - `FilePermissionError`: 文件权限错误

3. **系统异常**
   - `SystemError`: 系统相关错误
   - `PermissionError`: 权限不足错误

4. **OCR异常**
   - `OCRError`: OCR识别错误
   - `TesseractNotFoundError`: Tesseract未找到错误

### 异常处理示例

```python
from screenshot_ocr_tool.utils.error_handler import ErrorHandler
from screenshot_ocr_tool.utils.exceptions import ConfigError, OCRError

error_handler = ErrorHandler()

try:
    config = config_manager.load_config()
except ConfigError as e:
    error_handler.handle_exception(e, "配置加载")
    config = config_manager.get_default_config()

try:
    text = ocr_module.recognize_text(image)
except OCRError as e:
    error_handler.handle_exception(e, "OCR识别")
    text = "识别失败"
```

## 日志API

### 日志配置

应用程序使用Python标准logging模块，支持以下日志级别：

- `DEBUG`: 调试信息
- `INFO`: 一般信息
- `WARNING`: 警告信息
- `ERROR`: 错误信息
- `CRITICAL`: 严重错误

### 日志使用示例

```python
import logging

# 获取模块日志器
logger = logging.getLogger(__name__)

# 记录不同级别的日志
logger.debug("调试信息")
logger.info("一般信息")
logger.warning("警告信息")
logger.error("错误信息")
logger.critical("严重错误")

# 记录异常
try:
    # 可能出错的代码
    pass
except Exception as e:
    logger.exception("异常详情")
```

## 性能监控API

### 性能指标

应用程序提供以下性能监控功能：

1. **启动时间监控**
   - 应用启动耗时
   - 模块加载耗时

2. **操作性能监控**
   - 截图操作耗时
   - OCR识别耗时
   - 文件保存耗时

3. **资源使用监控**
   - 内存使用情况
   - CPU使用情况

### 性能监控示例

```python
import time
import psutil
from screenshot_ocr_tool.utils.performance_monitor import PerformanceMonitor

# 创建性能监控器
monitor = PerformanceMonitor()

# 监控操作耗时
@monitor.timer("screenshot")
def take_screenshot():
    # 截图操作
    pass

# 监控资源使用
@monitor.resource_monitor
def heavy_operation():
    # 耗时操作
    pass

# 获取性能报告
report = monitor.get_report()
print(f"平均启动时间: {report['startup_time']}ms")
print(f"内存使用: {report['memory_usage']}MB")
```

---

## 总结

本文档详细描述了截图文字识别工具的所有API接口，包括类、方法、参数、返回值和异常处理。开发者可以通过本文档了解如何正确使用各个模块的功能，进行二次开发或功能扩展。

所有API都遵循Python的命名规范和最佳实践，提供了完整的类型提示和异常处理。建议开发者在调用API时仔细阅读相关文档，确保正确使用各个功能。
