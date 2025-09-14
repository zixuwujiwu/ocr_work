@echo off
chcp 65001 >nul
echo 🚀 远程仓库配置助手
echo ========================================

echo.
echo 请选择配置方式:
echo 1. 生成SSH密钥并显示公钥
echo 2. 测试SSH连接
echo 3. 配置远程仓库
echo 4. 推送代码到远程仓库
echo 5. 显示帮助信息
echo.

set /p choice=请输入选择 (1-5): 

if "%choice%"=="1" goto generate_key
if "%choice%"=="2" goto test_ssh
if "%choice%"=="3" goto setup_remote
if "%choice%"=="4" goto push_code
if "%choice%"=="5" goto show_help
goto end

:generate_key
echo.
echo 🔑 生成SSH密钥...
echo.
set /p email=请输入您的邮箱地址: 
if "%email%"=="" set email=your_email@example.com

ssh-keygen -t ed25519 -C "%email%" -f "%USERPROFILE%\.ssh\id_ed25519" -N ""

echo.
echo ✅ SSH密钥生成完成！
echo.
echo 📋 您的SSH公钥内容:
echo ========================================
type "%USERPROFILE%\.ssh\id_ed25519.pub"
echo ========================================
echo.
echo 请复制上述公钥内容，并添加到您的Git平台账户中:
echo GitHub: https://github.com/settings/ssh/new
echo GitLab: https://gitlab.com/-/profile/keys
echo.
pause
goto end

:test_ssh
echo.
echo 🔍 测试SSH连接...
echo.
set /p platform=选择平台 (github/gitlab): 

if /i "%platform%"=="github" (
    echo 测试GitHub连接...
    ssh -T git@github.com
) else if /i "%platform%"=="gitlab" (
    echo 测试GitLab连接...
    ssh -T git@gitlab.com
) else (
    echo ❌ 不支持的平台
)

echo.
pause
goto end

:setup_remote
echo.
echo 🔗 配置远程仓库...
echo.
set /p platform=选择平台 (github/gitlab): 
set /p username=请输入您的用户名: 
set /p repository=请输入仓库名称 (默认: screenshot-ocr-tool): 
if "%repository%"=="" set repository=screenshot-ocr-tool

if /i "%platform%"=="github" (
    set remote_url=git@github.com:%username%/%repository%.git
) else if /i "%platform%"=="gitlab" (
    set remote_url=git@gitlab.com:%username%/%repository%.git
) else (
    echo ❌ 不支持的平台
    pause
    goto end
)

echo.
echo 远程仓库URL: %remote_url%
set /p confirm=确认添加此远程仓库? (Y/n): 
if /i "%confirm%"=="n" goto end

git remote add origin %remote_url%
if %errorlevel% neq 0 (
    git remote set-url origin %remote_url%
    echo ✅ 远程仓库URL已更新
) else (
    echo ✅ 远程仓库添加成功
)

echo.
echo 验证配置:
git remote -v

echo.
pause
goto end

:push_code
echo.
echo 📤 推送代码到远程仓库...
echo.

echo 检查未提交的更改...
git status --porcelain >nul 2>&1
if %errorlevel% equ 0 (
    echo ⚠️  检测到未提交的更改
    set /p commit=是否要提交这些更改? (Y/n): 
    if /i not "%commit%"=="n" (
        set /p commit_msg=请输入提交信息: 
        if "%commit_msg%"=="" set commit_msg=feat: 初始化项目
        
        git add .
        git commit -m "%commit_msg%"
        echo ✅ 更改已提交
    )
)

echo.
echo 推送master分支...
git push -u origin master
if %errorlevel% equ 0 (
    echo ✅ master分支推送成功
) else (
    echo ❌ master分支推送失败
    pause
    goto end
)

echo.
echo 推送develop分支...
git push -u origin develop
if %errorlevel% equ 0 (
    echo ✅ develop分支推送成功
) else (
    echo ❌ develop分支推送失败
    pause
    goto end
)

echo.
echo 推送标签...
git push origin --tags
if %errorlevel% equ 0 (
    echo ✅ 标签推送成功
) else (
    echo ⚠️  标签推送失败或没有标签
)

echo.
echo 🎉 代码推送完成！
echo.
pause
goto end

:show_help
echo.
echo 📖 配置帮助信息
echo ========================================
echo.
echo 1. 首先在Git平台创建仓库:
echo    GitHub: https://github.com/new
echo    GitLab: https://gitlab.com/projects/new
echo.
echo 2. 生成SSH密钥并添加到Git平台
echo.
echo 3. 配置本地远程仓库
echo.
echo 4. 推送代码到远程仓库
echo.
echo 详细步骤请参考: scripts\manual_setup.md
echo.
pause
goto end

:end
echo.
echo 配置完成！如需帮助，请参考文档。
echo.
pause
