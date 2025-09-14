# 远程仓库配置指南

## 概述

本指南将帮助您为截图OCR工具项目配置远程Git仓库，包括GitHub、GitLab等平台的设置流程。

## 平台选择

### 推荐平台

1. **GitHub** - 最流行的Git托管平台
   - 免费公开仓库
   - 强大的协作功能
   - 丰富的第三方集成

2. **GitLab** - 功能完整的DevOps平台
   - 免费私有仓库
   - 内置CI/CD功能
   - 企业级功能

3. **Gitee** - 国内Git托管平台
   - 访问速度快
   - 支持中文界面
   - 免费私有仓库

## 配置流程

### 第一步：创建远程仓库

#### GitHub配置

1. **登录GitHub**
   - 访问 https://github.com
   - 登录您的账户

2. **创建新仓库**
   - 点击右上角的 "+" 按钮
   - 选择 "New repository"
   - 填写仓库信息：
     ```
     Repository name: screenshot-ocr-tool
     Description: 基于Python的桌面截图文字识别工具
     Visibility: Public (或 Private)
     Initialize: 不要勾选任何选项（因为本地已有代码）
     ```

3. **获取仓库URL**
   - HTTPS: `https://github.com/用户名/screenshot-ocr-tool.git`
   - SSH: `git@github.com:用户名/screenshot-ocr-tool.git`

#### GitLab配置

1. **登录GitLab**
   - 访问 https://gitlab.com 或您的私有GitLab实例

2. **创建新项目**
   - 点击 "New project"
   - 选择 "Create blank project"
   - 填写项目信息：
     ```
     Project name: screenshot-ocr-tool
     Project description: 基于Python的桌面截图文字识别工具
     Visibility Level: Public (或 Private)
     Initialize: 不要勾选任何选项
     ```

3. **获取仓库URL**
   - HTTPS: `https://gitlab.com/用户名/screenshot-ocr-tool.git`
   - SSH: `git@gitlab.com:用户名/screenshot-ocr-tool.git`

### 第二步：配置SSH密钥（推荐）

#### 生成SSH密钥

```bash
# 生成新的SSH密钥
ssh-keygen -t ed25519 -C "your_email@example.com"

# 如果系统不支持ed25519，使用RSA
ssh-keygen -t rsa -b 4096 -C "your_email@example.com"
```

#### 添加到SSH代理

```bash
# 启动ssh-agent
eval "$(ssh-agent -s)"

# 添加SSH密钥
ssh-add ~/.ssh/id_ed25519
# 或
ssh-add ~/.ssh/id_rsa
```

#### 添加公钥到Git平台

1. **复制公钥内容**
   ```bash
   # Windows
   cat ~/.ssh/id_ed25519.pub | clip
   
   # Linux/Mac
   cat ~/.ssh/id_ed25519.pub
   ```

2. **添加到GitHub**
   - 进入 Settings → SSH and GPG keys
   - 点击 "New SSH key"
   - 粘贴公钥内容

3. **添加到GitLab**
   - 进入 User Settings → SSH Keys
   - 粘贴公钥内容

### 第三步：配置本地Git仓库

#### 添加远程仓库

```bash
# 添加远程仓库（替换为您的实际URL）
git remote add origin git@github.com:用户名/screenshot-ocr-tool.git

# 验证远程仓库配置
git remote -v
```

#### 推送代码

```bash
# 推送master分支
git checkout master
git push -u origin master

# 推送develop分支
git checkout develop
git push -u origin develop

# 推送所有分支和标签
git push origin --all
git push origin --tags
```

### 第四步：配置分支保护规则

#### GitHub分支保护设置

1. **进入仓库设置**
   - 进入仓库页面
   - 点击 "Settings" 标签

2. **配置分支保护**
   - 选择 "Branches"
   - 点击 "Add rule"
   - 配置保护规则：
     ```
     Branch name pattern: master
     ✓ Require pull request reviews before merging
     ✓ Require status checks to pass before merging
     ✓ Require branches to be up to date before merging
     ✓ Include administrators
     ```

#### GitLab分支保护设置

1. **进入项目设置**
   - 进入项目页面
   - 选择 "Settings" → "Repository"

2. **配置分支保护**
   - 展开 "Protected branches"
   - 添加保护规则：
     ```
     Branch: master
     Allowed to merge: Maintainers
     Allowed to push: No one
     ```

## 自动化配置脚本

我们提供了自动化配置脚本，可以简化配置过程：

```bash
# 运行配置脚本
python scripts/setup_remote.py
```

## 常用远程操作

### 日常开发流程

```bash
# 获取远程更新
git fetch origin
git pull origin develop

# 推送本地更改
git push origin feature/新功能名称

# 同步所有分支
git fetch --all
git pull --all
```

### 分支管理

```bash
# 查看远程分支
git branch -r

# 创建跟踪远程分支的本地分支
git checkout -b feature/新功能 origin/feature/新功能

# 删除远程分支
git push origin --delete feature/已合并功能
```

### 标签管理

```bash
# 推送标签
git push origin v1.0.0

# 推送所有标签
git push origin --tags

# 删除远程标签
git push origin --delete v1.0.0
```

## 故障排除

### 常见问题

1. **SSH连接失败**
   ```bash
   # 测试SSH连接
   ssh -T git@github.com
   ssh -T git@gitlab.com
   
   # 检查SSH密钥
   ssh-add -l
   ```

2. **推送被拒绝**
   ```bash
   # 强制推送（谨慎使用）
   git push origin master --force
   
   # 拉取并合并
   git pull origin master --rebase
   ```

3. **认证失败**
   ```bash
   # 检查远程URL
   git remote -v
   
   # 更新远程URL
   git remote set-url origin git@github.com:用户名/仓库名.git
   ```

### 网络问题解决

1. **使用代理**
   ```bash
   # 设置HTTP代理
   git config --global http.proxy http://代理地址:端口
   git config --global https.proxy https://代理地址:端口
   
   # 取消代理
   git config --global --unset http.proxy
   git config --global --unset https.proxy
   ```

2. **使用HTTPS替代SSH**
   ```bash
   # 修改远程URL为HTTPS
   git remote set-url origin https://github.com/用户名/仓库名.git
   ```

## 最佳实践

### 1. 安全性
- 使用SSH密钥认证
- 定期轮换SSH密钥
- 启用双因素认证
- 使用强密码

### 2. 协作规范
- 设置分支保护规则
- 使用Pull Request/Merge Request
- 配置代码审查流程
- 建立提交规范

### 3. 备份策略
- 定期推送到远程仓库
- 使用多个远程仓库备份
- 导出仓库备份文件

### 4. 性能优化
- 使用SSH而非HTTPS
- 配置Git缓存
- 使用浅克隆减少下载量

---

*最后更新：2024年*
