# 截图文字识别工具

一个基于Python的桌面截图文字识别工具，通过快捷键快速截取屏幕区域并自动识别文字内容。

## 功能特性

- 🖼️ **快速截图**: 支持快捷键触发区域截图
- 🔍 **文字识别**: 基于Tesseract OCR引擎，支持中英文识别
- 📋 **结果展示**: 弹窗显示识别结果，支持复制和保存
- 💾 **文件管理**: 自动按月份分类保存文本和截图
- 🎯 **系统集成**: 系统托盘图标，支持自启动
- ⚙️ **配置管理**: 可自定义快捷键、保存路径等设置

## 项目结构

```
screenshot-ocr-tool/
├── src/                           # 源代码目录
│   └── screenshot_ocr_tool/       # 主包
│       ├── modules/               # 功能模块
│       ├── gui/                   # GUI界面
│       └── utils/                 # 工具函数
├── tests/                         # 测试代码
├── docs/                          # 文档
├── scripts/                       # 脚本文件
├── config/                        # 配置文件
├── data/                          # 数据文件
├── requirements.txt               # 生产依赖
├── requirements-dev.txt           # 开发依赖
├── setup.py                      # 安装配置
├── pyproject.toml                # 现代Python项目配置
├── .gitignore                    # Git忽略文件
├── .pre-commit-config.yaml       # 代码质量检查配置
└── README.md                     # 项目说明
```

## 安装要求

### 系统要求
- Windows 10/11
- Python 3.7+
- Tesseract OCR引擎

### 安装Tesseract OCR
1. 下载Tesseract安装包：https://github.com/UB-Mannheim/tesseract/wiki
2. 安装到默认路径（通常是 `C:\Program Files\Tesseract-OCR\`）
3. 将Tesseract添加到系统PATH环境变量

## 快速开始

### 1. 克隆项目
```bash
git clone <repository-url>
cd screenshot-ocr-tool
```

### 2. 创建虚拟环境
```bash
python -m venv venv
# Windows
venv\Scripts\activate
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 4. 运行程序
```bash
python -m screenshot_ocr_tool
```

### 5. 使用说明
- 默认快捷键：`Ctrl+Shift+S`
- 按快捷键后选择截图区域
- 识别结果会在弹窗中显示
- 支持复制文本和保存文件

## 开发指南

### 代码规范
- 使用Black进行代码格式化
- 使用Flake8进行代码检查
- 使用Pylint进行代码质量分析
- 遵循PEP 8编码规范

### 测试
- 使用pytest进行单元测试
- 测试覆盖率目标：>80%
- 编写文档字符串和类型注解

### 提交规范
- 使用conventional commits规范
- 每次提交前运行pre-commit hooks

## 许可证

MIT License
