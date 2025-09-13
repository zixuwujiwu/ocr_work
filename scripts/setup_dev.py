#!/usr/bin/env python3
"""
开发环境设置脚本

自动设置开发环境，包括虚拟环境创建、依赖安装等。
"""

import os
import subprocess
import sys
from pathlib import Path


def run_command(command: str, cwd: Path = None) -> bool:
    """
    运行命令并返回是否成功
    
    Args:
        command: 要执行的命令
        cwd: 工作目录
        
    Returns:
        命令是否成功执行
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True
        )
        print(f"✓ {command}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {command}")
        print(f"  错误: {e.stderr}")
        return False


def main():
    """主函数"""
    project_root = Path(__file__).parent.parent
    
    print("🚀 开始设置开发环境...")
    
    # 检查Python版本
    python_version = sys.version_info
    if python_version < (3, 8):
        print(f"❌ Python版本过低: {python_version.major}.{python_version.minor}")
        print("   需要Python 3.8或更高版本")
        sys.exit(1)
    
    print(f"✓ Python版本: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # 创建虚拟环境
    venv_path = project_root / "venv"
    if not venv_path.exists():
        print("📦 创建虚拟环境...")
        if not run_command("python -m venv venv", cwd=project_root):
            sys.exit(1)
    else:
        print("✓ 虚拟环境已存在")
    
    # 激活虚拟环境并安装依赖
    if os.name == 'nt':  # Windows
        pip_path = venv_path / "Scripts" / "pip.exe"
        python_path = venv_path / "Scripts" / "python.exe"
    else:  # Unix/Linux/macOS
        pip_path = venv_path / "bin" / "pip"
        python_path = venv_path / "bin" / "python"
    
    print("📥 安装依赖...")
    
    # 升级pip
    if not run_command(f'"{pip_path}" install --upgrade pip'):
        sys.exit(1)
    
    # 安装开发依赖
    if not run_command(f'"{pip_path}" install -r requirements-dev.txt', cwd=project_root):
        sys.exit(1)
    
    # 安装项目本身
    if not run_command(f'"{pip_path}" install -e .', cwd=project_root):
        sys.exit(1)
    
    # 设置pre-commit hooks
    print("🔧 设置pre-commit hooks...")
    if not run_command(f'"{python_path}" -m pre_commit install'):
        print("⚠️  pre-commit设置失败，但可以继续")
    
    print("\n🎉 开发环境设置完成！")
    print("\n下一步:")
    print("1. 激活虚拟环境:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. 运行测试:")
    print("   pytest")
    print("3. 格式化代码:")
    print("   black src/ tests/")
    print("4. 检查代码质量:")
    print("   flake8 src/ tests/")


if __name__ == "__main__":
    main()






