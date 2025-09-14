# 最简单的远程仓库配置方法

## 方法一：使用HTTPS（推荐新手）

### 1. 在Git平台创建仓库
- **GitHub**: https://github.com/new
- **GitLab**: https://gitlab.com/projects/new

### 2. 配置本地仓库
```powershell
# 添加远程仓库（替换为您的实际信息）
git remote add origin https://github.com/你的用户名/screenshot-ocr-tool.git

# 推送代码
git push -u origin master
git push -u origin develop
```

### 3. 验证配置
```powershell
git remote -v
git branch -a
```

---

## 方法二：使用SSH密钥（推荐有经验用户）

### 1. 生成SSH密钥
```powershell
# 生成密钥
ssh-keygen -t ed25519 -C "your_email@example.com"

# 按回车使用默认路径，可以设置密码或直接按回车
```

### 2. 显示公钥
```powershell
# 显示公钥内容
Get-Content "$env:USERPROFILE\.ssh\id_ed25519.pub"
```

### 3. 添加公钥到Git平台
- **GitHub**: https://github.com/settings/ssh/new
- **GitLab**: https://gitlab.com/-/profile/keys

### 4. 测试连接
```powershell
ssh -T git@github.com
```

### 5. 配置远程仓库
```powershell
git remote add origin git@github.com:你的用户名/screenshot-ocr-tool.git
git push -u origin master
git push -u origin develop
```

---

## 快速开始

**如果您是第一次配置，建议使用HTTPS方法：**

1. 在GitHub创建仓库：https://github.com/new
2. 仓库名：`screenshot-ocr-tool`
3. 不要勾选"Initialize this repository with a README"
4. 点击"Create repository"

然后运行：
```powershell
git remote add origin https://github.com/你的用户名/screenshot-ocr-tool.git
git push -u origin master
git push -u origin develop
```

就这么简单！

---

## 需要帮助？

如果您遇到任何问题，请告诉我：
1. 您选择的Git平台（GitHub/GitLab）
2. 您想使用HTTPS还是SSH
3. 遇到的具体错误信息
