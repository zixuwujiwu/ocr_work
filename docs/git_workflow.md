# Git 工作流程指南

## 概述

本文档描述了截图OCR工具项目的Git版本控制工作流程，包括分支管理、提交规范、代码审查等最佳实践。

## 分支策略

### 主要分支

1. **master** - 主分支
   - 包含生产就绪的代码
   - 受保护，只能通过Pull Request合并
   - 每个提交都应该对应一个版本标签

2. **develop** - 开发分支
   - 包含最新的开发功能
   - 用于集成新功能
   - 定期合并到master分支

### 辅助分支

1. **feature/** - 功能分支
   - 命名格式：`feature/功能名称`
   - 从develop分支创建
   - 开发完成后合并回develop

2. **hotfix/** - 热修复分支
   - 命名格式：`hotfix/问题描述`
   - 从master分支创建
   - 修复完成后同时合并到master和develop

3. **release/** - 发布分支
   - 命名格式：`release/版本号`
   - 从develop分支创建
   - 用于准备新版本发布

## 工作流程

### 日常开发流程

1. **创建功能分支**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b feature/新功能名称
   ```

2. **开发功能**
   ```bash
   # 进行代码修改
   git add .
   git commit -m "feat: 添加新功能描述"
   ```

3. **推送分支**
   ```bash
   git push origin feature/新功能名称
   ```

4. **创建Pull Request**
   - 在GitHub/GitLab等平台创建PR
   - 请求合并到develop分支
   - 等待代码审查

### 提交规范

使用Conventional Commits规范：

```
<类型>[可选范围]: <描述>

[可选正文]

[可选脚注]
```

#### 提交类型

- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `style`: 代码格式调整（不影响功能）
- `refactor`: 代码重构
- `perf`: 性能优化
- `test`: 测试相关
- `chore`: 构建过程或辅助工具的变动

#### 示例

```bash
git commit -m "feat(ocr): 添加中英文混合识别功能"
git commit -m "fix(gui): 修复截图窗口无法关闭的问题"
git commit -m "docs: 更新API文档"
git commit -m "refactor(modules): 重构OCR模块架构"
```

### 代码审查流程

1. **自检清单**
   - [ ] 代码符合项目规范
   - [ ] 添加了必要的测试
   - [ ] 更新了相关文档
   - [ ] 提交信息清晰明确

2. **审查要点**
   - 代码质量和可读性
   - 功能实现的正确性
   - 性能影响评估
   - 安全性考虑

## 版本管理

### 版本号规范

使用语义化版本控制（Semantic Versioning）：

```
主版本号.次版本号.修订号
```

- **主版本号**：不兼容的API修改
- **次版本号**：向下兼容的功能性新增
- **修订号**：向下兼容的问题修正

### 发布流程

1. **创建发布分支**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b release/1.2.0
   ```

2. **更新版本信息**
   - 更新版本号
   - 更新CHANGELOG.md
   - 更新README.md

3. **合并到master**
   ```bash
   git checkout master
   git merge release/1.2.0
   git tag -a v1.2.0 -m "Release version 1.2.0"
   ```

4. **合并回develop**
   ```bash
   git checkout develop
   git merge release/1.2.0
   ```

5. **推送标签**
   ```bash
   git push origin v1.2.0
   ```

## 常用Git命令

### 基础操作

```bash
# 查看状态
git status

# 查看提交历史
git log --oneline

# 查看分支
git branch -a

# 切换分支
git checkout <分支名>

# 创建并切换分支
git checkout -b <新分支名>
```

### 提交操作

```bash
# 添加文件到暂存区
git add <文件名>
git add .  # 添加所有文件

# 提交更改
git commit -m "提交信息"

# 修改最后一次提交
git commit --amend -m "新的提交信息"
```

### 分支操作

```bash
# 合并分支
git merge <分支名>

# 删除分支
git branch -d <分支名>  # 本地删除
git push origin --delete <分支名>  # 远程删除

# 重命名分支
git branch -m <旧名称> <新名称>
```

### 远程操作

```bash
# 拉取远程更新
git pull origin <分支名>

# 推送本地更改
git push origin <分支名>

# 查看远程仓库
git remote -v

# 添加远程仓库
git remote add origin <仓库URL>
```

## 最佳实践

### 1. 提交频率
- 小而频繁的提交
- 每个提交应该是一个逻辑单元
- 避免大而复杂的提交

### 2. 提交信息
- 使用清晰、描述性的提交信息
- 遵循项目提交规范
- 包含必要的上下文信息

### 3. 分支管理
- 及时删除不需要的分支
- 保持分支历史清晰
- 避免在master分支直接开发

### 4. 冲突解决
- 定期同步远程分支
- 遇到冲突时仔细分析
- 测试解决后的代码

### 5. 代码质量
- 提交前运行测试
- 使用代码检查工具
- 保持代码风格一致

## 故障排除

### 常见问题

1. **提交到错误的分支**
   ```bash
   # 创建新分支保存更改
   git branch <新分支名>
   # 重置当前分支
   git reset --hard HEAD~1
   # 切换到新分支
   git checkout <新分支名>
   ```

2. **撤销未提交的更改**
   ```bash
   # 撤销工作区的更改
   git checkout -- <文件名>
   # 撤销所有未提交的更改
   git reset --hard HEAD
   ```

3. **修改最后一次提交**
   ```bash
   # 修改提交信息
   git commit --amend -m "新的提交信息"
   # 添加文件到上次提交
   git add <文件名>
   git commit --amend --no-edit
   ```

## 团队协作

### 权限管理
- 设置分支保护规则
- 限制直接推送到主分支
- 要求Pull Request审查

### 沟通规范
- 使用Issues跟踪问题
- 在PR中详细描述更改
- 及时响应审查意见

### 冲突预防
- 定期同步远程分支
- 小批量提交更改
- 及时沟通协调

---

*最后更新：2024年*
