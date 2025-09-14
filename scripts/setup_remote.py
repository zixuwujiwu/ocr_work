#!/usr/bin/env python3
"""
远程仓库配置脚本
自动化配置Git远程仓库
"""

import os
import subprocess
import sys
from pathlib import Path

class RemoteSetup:
    def __init__(self):
        self.project_root = Path(__file__).parent.parent
        
    def run_command(self, command, cwd=None):
        """运行命令并返回结果"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                cwd=cwd or self.project_root
            )
            return result.returncode == 0, result.stdout, result.stderr
        except Exception as e:
            return False, "", str(e)
    
    def check_git_status(self):
        """检查Git状态"""
        print("检查Git状态...")
        
        # 检查是否在Git仓库中
        success, stdout, stderr = self.run_command("git status")
        if not success:
            print("❌ 当前目录不是Git仓库")
            return False
        
        # 检查远程仓库
        success, stdout, stderr = self.run_command("git remote -v")
        if success and stdout.strip():
            print("⚠️  已配置远程仓库:")
            print(stdout)
            response = input("是否要重新配置? (y/N): ")
            if response.lower() != 'y':
                return False
        
        print("✅ Git状态正常")
        return True
    
    def generate_ssh_key(self):
        """生成SSH密钥"""
        print("\n生成SSH密钥...")
        
        ssh_dir = Path.home() / ".ssh"
        ssh_dir.mkdir(exist_ok=True)
        
        key_file = ssh_dir / "id_ed25519"
        if key_file.exists():
            print("⚠️  SSH密钥已存在")
            response = input("是否要生成新的密钥? (y/N): ")
            if response.lower() != 'y':
                return True
        
        email = input("请输入您的邮箱地址: ")
        if not email:
            email = "your_email@example.com"
        
        # 生成SSH密钥
        success, stdout, stderr = self.run_command(
            f'ssh-keygen -t ed25519 -C "{email}" -f "{key_file}" -N ""'
        )
        
        if not success:
            print(f"❌ 生成SSH密钥失败: {stderr}")
            return False
        
        print("✅ SSH密钥生成成功")
        return True
    
    def display_ssh_public_key(self):
        """显示SSH公钥"""
        print("\nSSH公钥内容:")
        print("-" * 50)
        
        key_file = Path.home() / ".ssh" / "id_ed25519.pub"
        if not key_file.exists():
            print("❌ 找不到SSH公钥文件")
            return
        
        try:
            with open(key_file, 'r') as f:
                public_key = f.read().strip()
                print(public_key)
                print("-" * 50)
                print("\n请复制上述公钥内容，并添加到您的Git平台账户中:")
                print("GitHub: https://github.com/settings/ssh/new")
                print("GitLab: https://gitlab.com/-/profile/keys")
        except Exception as e:
            print(f"❌ 读取公钥文件失败: {e}")
    
    def test_ssh_connection(self, platform="github"):
        """测试SSH连接"""
        print(f"\n测试SSH连接到{platform}...")
        
        if platform == "github":
            host = "git@github.com"
        elif platform == "gitlab":
            host = "git@gitlab.com"
        else:
            print("❌ 不支持的平台")
            return False
        
        success, stdout, stderr = self.run_command(f"ssh -T {host}")
        
        if success:
            print("✅ SSH连接测试成功")
            return True
        else:
            print(f"❌ SSH连接测试失败: {stderr}")
            return False
    
    def add_remote_repository(self):
        """添加远程仓库"""
        print("\n配置远程仓库...")
        
        platform = input("选择平台 (github/gitlab): ").lower()
        if platform not in ["github", "gitlab"]:
            print("❌ 不支持的平台")
            return False
        
        username = input("请输入您的用户名: ")
        repository_name = input("请输入仓库名称 (默认: screenshot-ocr-tool): ")
        if not repository_name:
            repository_name = "screenshot-ocr-tool"
        
        # 构建远程URL
        if platform == "github":
            remote_url = f"git@github.com:{username}/{repository_name}.git"
        else:  # gitlab
            remote_url = f"git@gitlab.com:{username}/{repository_name}.git"
        
        print(f"远程仓库URL: {remote_url}")
        confirm = input("确认添加此远程仓库? (Y/n): ")
        if confirm.lower() == 'n':
            return False
        
        # 添加远程仓库
        success, stdout, stderr = self.run_command(f"git remote add origin {remote_url}")
        if not success:
            if "already exists" in stderr:
                # 更新现有远程仓库
                success, stdout, stderr = self.run_command(f"git remote set-url origin {remote_url}")
                if not success:
                    print(f"❌ 更新远程仓库失败: {stderr}")
                    return False
                print("✅ 远程仓库URL已更新")
            else:
                print(f"❌ 添加远程仓库失败: {stderr}")
                return False
        else:
            print("✅ 远程仓库添加成功")
        
        return True
    
    def push_to_remote(self):
        """推送代码到远程仓库"""
        print("\n推送代码到远程仓库...")
        
        # 检查是否有未提交的更改
        success, stdout, stderr = self.run_command("git status --porcelain")
        if success and stdout.strip():
            print("⚠️  检测到未提交的更改")
            response = input("是否要提交这些更改? (Y/n): ")
            if response.lower() != 'n':
                commit_msg = input("请输入提交信息: ")
                if not commit_msg:
                    commit_msg = "feat: 初始化项目"
                
                self.run_command("git add .")
                success, stdout, stderr = self.run_command(f'git commit -m "{commit_msg}"')
                if not success:
                    print(f"❌ 提交失败: {stderr}")
                    return False
                print("✅ 更改已提交")
        
        # 推送master分支
        print("推送master分支...")
        success, stdout, stderr = self.run_command("git push -u origin master")
        if not success:
            print(f"❌ 推送master分支失败: {stderr}")
            return False
        print("✅ master分支推送成功")
        
        # 推送develop分支
        print("推送develop分支...")
        success, stdout, stderr = self.run_command("git push -u origin develop")
        if not success:
            print(f"❌ 推送develop分支失败: {stderr}")
            return False
        print("✅ develop分支推送成功")
        
        # 推送所有标签
        success, stdout, stderr = self.run_command("git tag")
        if success and stdout.strip():
            print("推送标签...")
            success, stdout, stderr = self.run_command("git push origin --tags")
            if success:
                print("✅ 标签推送成功")
            else:
                print(f"⚠️  标签推送失败: {stderr}")
        
        return True
    
    def setup_branch_protection(self):
        """设置分支保护规则"""
        print("\n分支保护规则设置指南:")
        print("=" * 50)
        print("请手动在您的Git平台中设置以下分支保护规则:")
        print()
        print("保护分支: master")
        print("规则设置:")
        print("  ✓ 要求Pull Request审查")
        print("  ✓ 要求状态检查通过")
        print("  ✓ 要求分支保持最新")
        print("  ✓ 包括管理员")
        print()
        print("GitHub: 仓库设置 → Branches → Add rule")
        print("GitLab: 项目设置 → Repository → Protected branches")
        print("=" * 50)
    
    def run_setup(self):
        """运行完整配置流程"""
        print("🚀 开始配置远程仓库...")
        print("=" * 50)
        
        # 1. 检查Git状态
        if not self.check_git_status():
            return False
        
        # 2. 生成SSH密钥
        if not self.generate_ssh_key():
            return False
        
        # 3. 显示SSH公钥
        self.display_ssh_public_key()
        
        # 4. 等待用户添加公钥
        input("\n请添加SSH公钥到您的Git平台账户，然后按回车继续...")
        
        # 5. 测试SSH连接
        platform = input("测试哪个平台的SSH连接? (github/gitlab): ").lower()
        if platform in ["github", "gitlab"]:
            self.test_ssh_connection(platform)
        
        # 6. 添加远程仓库
        if not self.add_remote_repository():
            return False
        
        # 7. 推送代码
        if not self.push_to_remote():
            return False
        
        # 8. 分支保护设置指南
        self.setup_branch_protection()
        
        print("\n🎉 远程仓库配置完成!")
        print("=" * 50)
        print("下一步:")
        print("1. 在Git平台设置分支保护规则")
        print("2. 邀请团队成员协作")
        print("3. 配置CI/CD流程")
        print("4. 开始正常的开发工作流程")
        
        return True

def main():
    setup = RemoteSetup()
    
    if len(sys.argv) > 1 and sys.argv[1] == "--help":
        print("远程仓库配置脚本")
        print("用法: python setup_remote.py")
        print("功能: 自动化配置Git远程仓库")
        return
    
    try:
        success = setup.run_setup()
        if success:
            print("\n✅ 配置成功完成!")
            sys.exit(0)
        else:
            print("\n❌ 配置过程中出现错误")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️  用户取消操作")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 配置过程中出现异常: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
