# 手动配置远程仓库指南

由于PowerShell执行策略限制，这里提供手动配置的详细步骤。

## 步骤1：生成SSH密钥

```powershell
# 生成SSH密钥（替换为您的邮箱）
ssh-keygen -t ed25519 -C "your_email@example.com"

# 按回车使用默认路径
# 可以设置密码或直接按回车跳过
```

## 步骤2：启动SSH代理并添加密钥

```powershell
# 启动SSH代理
Start-Service ssh-agent

# 添加SSH密钥
ssh-add ~/.ssh/id_ed25519
```

## 步骤3：显示SSH公钥

```powershell
# 显示公钥内容（复制这个内容）
Get-Content ~/.ssh/id_ed25519.pub
```

## 步骤4：添加公钥到Git平台

### GitHub
1. 访问：https://github.com/settings/ssh/new
2. 粘贴步骤3中的公钥内容
3. 点击"Add SSH key"

### GitLab
1. 访问：https://gitlab.com/-/profile/keys
2. 粘贴步骤3中的公钥内容
3. 点击"Add key"

## 步骤5：测试SSH连接

```powershell
# 测试GitHub连接
ssh -T git@github.com

# 测试GitLab连接
ssh -T git@gitlab.com
```

## 步骤6：在Git平台创建仓库

### GitHub
1. 访问：https://github.com/new
2. 仓库名：screenshot-ocr-tool
3. 描述：基于Python的桌面截图文字识别工具
4. 选择Public或Private
5. **不要**勾选"Initialize this repository with a README"
6. 点击"Create repository"

### GitLab
1. 访问：https://gitlab.com/projects/new
2. 项目名：screenshot-ocr-tool
3. 描述：基于Python的桌面截图文字识别工具
4. 选择可见性级别
5. **不要**勾选"Initialize repository with a README"
6. 点击"Create project"

## 步骤7：配置本地Git仓库

```powershell
# 添加远程仓库（替换为您的实际信息）
# GitHub示例：
git remote add origin git@github.com:你的用户名/screenshot-ocr-tool.git

# GitLab示例：
git remote add origin git@gitlab.com:你的用户名/screenshot-ocr-tool.git

# 验证配置
git remote -v
```

## 步骤8：推送代码

```powershell
# 推送master分支
git push -u origin master

# 推送develop分支
git push -u origin develop

# 推送所有标签
git push origin --tags
```

## 步骤9：设置分支保护规则

### GitHub
1. 进入仓库页面
2. 点击"Settings" → "Branches"
3. 点击"Add rule"
4. 分支名模式：master
5. 勾选：
   - ✅ Require pull request reviews before merging
   - ✅ Require status checks to pass before merging
   - ✅ Require branches to be up to date before merging
   - ✅ Include administrators
6. 点击"Create"

### GitLab
1. 进入项目页面
2. 点击"Settings" → "Repository"
3. 展开"Protected branches"
4. 分支：master
5. Allowed to merge：Maintainers
6. Allowed to push：No one
7. 点击"Protect"

## 验证配置

```powershell
# 查看远程仓库
git remote -v

# 查看所有分支
git branch -a

# 测试拉取
git fetch origin

# 查看远程分支
git branch -r
```

## 故障排除

### SSH连接失败
```powershell
# 检查SSH密钥
ssh-add -l

# 重新添加密钥
ssh-add ~/.ssh/id_ed25519
```

### 推送被拒绝
```powershell
# 先拉取远程更改
git pull origin master --rebase

# 然后再推送
git push origin master
```

### 使用HTTPS替代SSH
如果SSH有问题，可以使用HTTPS：
```powershell
# 移除SSH远程仓库
git remote remove origin

# 添加HTTPS远程仓库
git remote add origin https://github.com/你的用户名/screenshot-ocr-tool.git

# 推送（需要输入用户名和密码/令牌）
git push -u origin master
```

---

**按照这些步骤，您就可以成功配置远程仓库了！**
