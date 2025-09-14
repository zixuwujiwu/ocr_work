# 快速配置远程仓库指南

## 方法一：使用PowerShell脚本（推荐）

```powershell
# 运行配置脚本
.\scripts\setup_remote.ps1 -Platform github -Username 你的用户名

# 或者交互式运行
.\scripts\setup_remote.ps1
```

## 方法二：手动配置步骤

### 1. 生成SSH密钥

```powershell
# 生成SSH密钥
ssh-keygen -t ed25519 -C "your_email@example.com"

# 启动SSH代理并添加密钥
Start-Service ssh-agent
ssh-add ~/.ssh/id_ed25519
```

### 2. 添加SSH公钥到Git平台

```powershell
# 显示公钥内容
Get-Content ~/.ssh/id_ed25519.pub
```

将显示的公钥内容复制到：
- **GitHub**: https://github.com/settings/ssh/new
- **GitLab**: https://gitlab.com/-/profile/keys

### 3. 测试SSH连接

```powershell
# 测试GitHub连接
ssh -T git@github.com

# 测试GitLab连接
ssh -T git@gitlab.com
```

### 4. 添加远程仓库

```powershell
# GitHub示例
git remote add origin git@github.com:你的用户名/screenshot-ocr-tool.git

# GitLab示例
git remote add origin git@gitlab.com:你的用户名/screenshot-ocr-tool.git
```

### 5. 推送代码

```powershell
# 推送master分支
git push -u origin master

# 推送develop分支
git push -u origin develop

# 推送所有标签
git push origin --tags
```

## 方法三：使用HTTPS（无需SSH密钥）

如果不想配置SSH密钥，可以使用HTTPS：

```powershell
# GitHub HTTPS示例
git remote add origin https://github.com/你的用户名/screenshot-ocr-tool.git

# GitLab HTTPS示例
git remote add origin https://gitlab.com/你的用户名/screenshot-ocr-tool.git
```

## 验证配置

```powershell
# 查看远程仓库配置
git remote -v

# 查看所有分支
git branch -a

# 测试推送
git push origin master
```

## 常见问题解决

### SSH连接失败
```powershell
# 检查SSH密钥
ssh-add -l

# 重新添加SSH密钥
ssh-add ~/.ssh/id_ed25519
```

### 推送被拒绝
```powershell
# 先拉取远程更改
git pull origin master --rebase

# 然后再推送
git push origin master
```

### 认证失败
```powershell
# 检查远程URL
git remote -v

# 更新为SSH URL
git remote set-url origin git@github.com:用户名/仓库名.git
```

---

**选择最适合您的方法开始配置！**
