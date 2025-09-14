#!/usr/bin/env python3
"""
版本发布脚本
用于自动化版本发布流程
"""

import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

class ReleaseManager:
    def __init__(self):
        self.project_root = Path(__file__).parent.parent
        self.changelog_file = self.project_root / "CHANGELOG.md"
        
    def get_current_version(self):
        """获取当前版本号"""
        try:
            result = subprocess.run(
                ["git", "describe", "--tags", "--abbrev=0"],
                capture_output=True,
                text=True,
                cwd=self.project_root
            )
            if result.returncode == 0:
                return result.stdout.strip()
        except Exception:
            pass
        return "0.0.0"
    
    def get_next_version(self, version_type="patch"):
        """获取下一个版本号"""
        current = self.get_current_version()
        if current == "0.0.0":
            return "1.0.0"
        
        # 移除v前缀
        if current.startswith("v"):
            current = current[1:]
        
        major, minor, patch = map(int, current.split("."))
        
        if version_type == "major":
            major += 1
            minor = 0
            patch = 0
        elif version_type == "minor":
            minor += 1
            patch = 0
        else:  # patch
            patch += 1
        
        return f"{major}.{minor}.{patch}"
    
    def update_changelog(self, version, release_notes):
        """更新CHANGELOG.md"""
        if not self.changelog_file.exists():
            return
        
        with open(self.changelog_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 替换[未发布]为版本号和日期
        today = datetime.now().strftime("%Y-%m-%d")
        new_section = f"## [{version}] - {today}\n\n{release_notes}\n\n"
        
        # 在## [未发布]之前插入新版本
        pattern = r"## \[未发布\]"
        replacement = f"{new_section}## [未发布]"
        content = re.sub(pattern, replacement, content)
        
        with open(self.changelog_file, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def create_release_branch(self, version):
        """创建发布分支"""
        branch_name = f"release/{version}"
        
        # 切换到develop分支
        subprocess.run(["git", "checkout", "develop"], cwd=self.project_root)
        subprocess.run(["git", "pull", "origin", "develop"], cwd=self.project_root)
        
        # 创建发布分支
        subprocess.run(["git", "checkout", "-b", branch_name], cwd=self.project_root)
        
        return branch_name
    
    def run_tests(self):
        """运行测试"""
        print("运行测试...")
        try:
            result = subprocess.run(
                ["python", "-m", "pytest", "tests/"],
                cwd=self.project_root,
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                print("测试失败!")
                print(result.stdout)
                print(result.stderr)
                return False
            print("所有测试通过!")
            return True
        except Exception as e:
            print(f"运行测试时出错: {e}")
            return False
    
    def commit_changes(self, version):
        """提交更改"""
        subprocess.run([
            "git", "add", "CHANGELOG.md"
        ], cwd=self.project_root)
        
        subprocess.run([
            "git", "commit", "-m", f"chore: 准备发布版本 {version}"
        ], cwd=self.project_root)
    
    def create_tag(self, version):
        """创建版本标签"""
        tag_name = f"v{version}"
        subprocess.run([
            "git", "tag", "-a", tag_name, "-m", f"Release version {version}"
        ], cwd=self.project_root)
        
        return tag_name
    
    def merge_to_master(self, branch_name, tag_name):
        """合并到master分支"""
        # 切换到master分支
        subprocess.run(["git", "checkout", "master"], cwd=self.project_root)
        subprocess.run(["git", "pull", "origin", "master"], cwd=self.project_root)
        
        # 合并发布分支
        subprocess.run(["git", "merge", branch_name], cwd=self.project_root)
        
        # 推送master分支和标签
        subprocess.run(["git", "push", "origin", "master"], cwd=self.project_root)
        subprocess.run(["git", "push", "origin", tag_name], cwd=self.project_root)
    
    def merge_back_to_develop(self, branch_name):
        """合并回develop分支"""
        subprocess.run(["git", "checkout", "develop"], cwd=self.project_root)
        subprocess.run(["git", "merge", branch_name], cwd=self.project_root)
        subprocess.run(["git", "push", "origin", "develop"], cwd=self.project_root)
    
    def cleanup(self, branch_name):
        """清理发布分支"""
        subprocess.run(["git", "branch", "-d", branch_name], cwd=self.project_root)
        subprocess.run(["git", "push", "origin", "--delete", branch_name], cwd=self.project_root)
    
    def release(self, version_type="patch", release_notes=""):
        """执行发布流程"""
        try:
            # 获取版本号
            version = self.get_next_version(version_type)
            print(f"准备发布版本: {version}")
            
            # 更新CHANGELOG
            self.update_changelog(version, release_notes)
            
            # 运行测试
            if not self.run_tests():
                print("测试失败，取消发布")
                return False
            
            # 创建发布分支
            branch_name = self.create_release_branch(version)
            print(f"创建发布分支: {branch_name}")
            
            # 提交更改
            self.commit_changes(version)
            
            # 创建标签
            tag_name = self.create_tag(version)
            print(f"创建标签: {tag_name}")
            
            # 合并到master
            self.merge_to_master(branch_name, tag_name)
            print("已合并到master分支")
            
            # 合并回develop
            self.merge_back_to_develop(branch_name)
            print("已合并回develop分支")
            
            # 清理发布分支
            self.cleanup(branch_name)
            print("已清理发布分支")
            
            print(f"版本 {version} 发布成功!")
            return True
            
        except Exception as e:
            print(f"发布过程中出错: {e}")
            return False

def main():
    if len(sys.argv) < 2:
        print("用法: python release.py <版本类型> [发布说明]")
        print("版本类型: major, minor, patch")
        sys.exit(1)
    
    version_type = sys.argv[1]
    release_notes = sys.argv[2] if len(sys.argv) > 2 else ""
    
    if version_type not in ["major", "minor", "patch"]:
        print("版本类型必须是: major, minor, patch")
        sys.exit(1)
    
    manager = ReleaseManager()
    success = manager.release(version_type, release_notes)
    
    if success:
        print("发布成功!")
        sys.exit(0)
    else:
        print("发布失败!")
        sys.exit(1)

if __name__ == "__main__":
    main()
