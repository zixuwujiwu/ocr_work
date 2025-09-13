# 开发指南

本文档描述了如何设置开发环境、运行测试、贡献代码等开发相关的信息。

## 环境要求

- Python 3.8+
- Git
- 推荐使用虚拟环境

## 快速开始

### 1. 克隆项目
```bash
git clone <repository-url>
cd project_name
```

### 2. 设置开发环境
```bash
# 使用自动化脚本（推荐）
python scripts/setup_dev.py

# 或手动设置
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements-dev.txt
pip install -e .
```

### 3. 运行测试
```bash
pytest
```

## 开发工作流程

### 代码规范
项目使用以下工具来保证代码质量：

- **Black**: 代码格式化
- **Flake8**: 代码风格检查
- **Pylint**: 代码质量分析
- **MyPy**: 类型检查

运行所有检查：
```bash
black src/ tests/
flake8 src/ tests/
pylint src/ tests/
mypy src/
```

### 测试
- 使用pytest作为测试框架
- 测试文件命名：`test_*.py` 或 `*_test.py`
- 测试覆盖率目标：>80%

运行测试：
```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_main.py

# 运行测试并生成覆盖率报告
pytest --cov=src --cov-report=html
```

### 提交代码
1. 确保所有测试通过
2. 确保代码格式化正确
3. 编写清晰的提交信息
4. 使用conventional commits规范

### Pre-commit Hooks
项目配置了pre-commit hooks，在提交前自动运行代码检查：

```bash
# 安装pre-commit hooks
pre-commit install

# 手动运行所有hooks
pre-commit run --all-files
```

## 项目结构

```
project_name/
├── src/                    # 源代码
│   └── project_name/       # 主包
├── tests/                  # 测试代码
├── docs/                   # 文档
├── scripts/                # 脚本文件
├── requirements.txt        # 生产依赖
├── requirements-dev.txt    # 开发依赖
├── pyproject.toml         # 项目配置
├── setup.py               # 安装脚本
└── README.md              # 项目说明
```

## 发布流程

### 1. 更新版本号
在 `pyproject.toml` 和 `src/project_name/__init__.py` 中更新版本号。

### 2. 更新CHANGELOG
记录新版本的变更。

### 3. 构建包
```bash
python -m build
```

### 4. 发布到PyPI
```bash
python -m twine upload dist/*
```

## 故障排除

### 常见问题

1. **虚拟环境激活失败**
   - 确保Python版本正确
   - 检查虚拟环境路径

2. **依赖安装失败**
   - 更新pip: `pip install --upgrade pip`
   - 检查网络连接
   - 尝试使用国内镜像源

3. **测试失败**
   - 检查Python路径
   - 确保所有依赖已安装
   - 查看详细错误信息

### 获取帮助
- 查看项目文档
- 提交Issue
- 联系维护者








