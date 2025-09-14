# 远程仓库配置脚本 (PowerShell版本)
# 自动化配置Git远程仓库

param(
    [string]$Platform = "",
    [string]$Username = "",
    [string]$Repository = "screenshot-ocr-tool",
    [switch]$Help
)

if ($Help) {
    Write-Host "远程仓库配置脚本" -ForegroundColor Green
    Write-Host "用法: .\setup_remote.ps1 -Platform github -Username yourname" -ForegroundColor Yellow
    Write-Host "参数:" -ForegroundColor Yellow
    Write-Host "  -Platform: github 或 gitlab" -ForegroundColor Gray
    Write-Host "  -Username: 您的用户名" -ForegroundColor Gray
    Write-Host "  -Repository: 仓库名称 (默认: screenshot-ocr-tool)" -ForegroundColor Gray
    exit 0
}

function Write-Step {
    param([string]$Message)
    Write-Host "`n🔧 $Message" -ForegroundColor Cyan
}

function Write-Success {
    param([string]$Message)
    Write-Host "✅ $Message" -ForegroundColor Green
}

function Write-Error {
    param([string]$Message)
    Write-Host "❌ $Message" -ForegroundColor Red
}

function Write-Warning {
    param([string]$Message)
    Write-Host "⚠️  $Message" -ForegroundColor Yellow
}

# 检查Git状态
Write-Step "检查Git状态"
try {
    $gitStatus = git status 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Error "当前目录不是Git仓库"
        exit 1
    }
    
    $remoteInfo = git remote -v 2>&1
    if ($remoteInfo -and $remoteInfo -notmatch "fatal") {
        Write-Warning "已配置远程仓库:"
        Write-Host $remoteInfo -ForegroundColor Gray
        $response = Read-Host "是否要重新配置? (y/N)"
        if ($response -ne "y") {
            exit 0
        }
    }
    
    Write-Success "Git状态正常"
} catch {
    Write-Error "检查Git状态失败: $_"
    exit 1
}

# 生成SSH密钥
Write-Step "生成SSH密钥"
$sshDir = "$env:USERPROFILE\.ssh"
if (-not (Test-Path $sshDir)) {
    New-Item -ItemType Directory -Path $sshDir -Force | Out-Null
}

$keyFile = "$sshDir\id_ed25519"
if (Test-Path $keyFile) {
    Write-Warning "SSH密钥已存在"
    $response = Read-Host "是否要生成新的密钥? (y/N)"
    if ($response -ne "y") {
        $generateNewKey = $false
    } else {
        $generateNewKey = $true
    }
} else {
    $generateNewKey = $true
}

if ($generateNewKey) {
    $email = Read-Host "请输入您的邮箱地址"
    if (-not $email) {
        $email = "your_email@example.com"
    }
    
    try {
        ssh-keygen -t ed25519 -C $email -f $keyFile -N '""'
        Write-Success "SSH密钥生成成功"
    } catch {
        Write-Error "生成SSH密钥失败: $_"
        exit 1
    }
}

# 显示SSH公钥
Write-Step "SSH公钥内容"
$publicKeyFile = "$keyFile.pub"
if (Test-Path $publicKeyFile) {
    Write-Host "`n" + ("=" * 50) -ForegroundColor Gray
    $publicKey = Get-Content $publicKeyFile
    Write-Host $publicKey -ForegroundColor White
    Write-Host ("=" * 50) -ForegroundColor Gray
    Write-Host "`n请复制上述公钥内容，并添加到您的Git平台账户中:" -ForegroundColor Yellow
    Write-Host "GitHub: https://github.com/settings/ssh/new" -ForegroundColor Blue
    Write-Host "GitLab: https://gitlab.com/-/profile/keys" -ForegroundColor Blue
    
    Read-Host "`n添加SSH公钥后，按回车继续"
} else {
    Write-Error "找不到SSH公钥文件"
    exit 1
}

# 获取平台信息
if (-not $Platform) {
    $Platform = Read-Host "选择平台 (github/gitlab)"
}
if ($Platform -notin @("github", "gitlab")) {
    Write-Error "不支持的平台: $Platform"
    exit 1
}

if (-not $Username) {
    $Username = Read-Host "请输入您的用户名"
}
if (-not $Username) {
    Write-Error "用户名不能为空"
    exit 1
}

# 测试SSH连接
Write-Step "测试SSH连接"
$host = if ($Platform -eq "github") { "git@github.com" } else { "git@gitlab.com" }
try {
    $sshTest = ssh -T $host 2>&1
    if ($LASTEXITCODE -eq 0 -or $sshTest -match "successfully authenticated") {
        Write-Success "SSH连接测试成功"
    } else {
        Write-Warning "SSH连接测试失败，但可能仍然可以正常工作"
        Write-Host $sshTest -ForegroundColor Gray
    }
} catch {
    Write-Warning "SSH连接测试异常: $_"
}

# 配置远程仓库
Write-Step "配置远程仓库"
$remoteUrl = if ($Platform -eq "github") {
    "git@github.com:$Username/$Repository.git"
} else {
    "git@gitlab.com:$Username/$Repository.git"
}

Write-Host "远程仓库URL: $remoteUrl" -ForegroundColor Yellow
$confirm = Read-Host "确认添加此远程仓库? (Y/n)"
if ($confirm -eq "n") {
    exit 0
}

try {
    # 尝试添加远程仓库
    git remote add origin $remoteUrl 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        # 如果添加失败，尝试更新现有远程仓库
        git remote set-url origin $remoteUrl 2>&1 | Out-Null
        if ($LASTEXITCODE -eq 0) {
            Write-Success "远程仓库URL已更新"
        } else {
            Write-Error "配置远程仓库失败"
            exit 1
        }
    } else {
        Write-Success "远程仓库添加成功"
    }
} catch {
    Write-Error "配置远程仓库时出现异常: $_"
    exit 1
}

# 推送代码
Write-Step "推送代码到远程仓库"
try {
    # 检查是否有未提交的更改
    $gitStatus = git status --porcelain 2>&1
    if ($gitStatus) {
        Write-Warning "检测到未提交的更改"
        $commit = Read-Host "是否要提交这些更改? (Y/n)"
        if ($commit -ne "n") {
            $commitMsg = Read-Host "请输入提交信息"
            if (-not $commitMsg) {
                $commitMsg = "feat: 初始化项目"
            }
            
            git add . 2>&1 | Out-Null
            git commit -m $commitMsg 2>&1 | Out-Null
            if ($LASTEXITCODE -eq 0) {
                Write-Success "更改已提交"
            } else {
                Write-Error "提交失败"
                exit 1
            }
        }
    }
    
    # 推送master分支
    Write-Host "推送master分支..." -ForegroundColor Yellow
    git push -u origin master 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Success "master分支推送成功"
    } else {
        Write-Error "推送master分支失败"
        exit 1
    }
    
    # 推送develop分支
    Write-Host "推送develop分支..." -ForegroundColor Yellow
    git push -u origin develop 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Success "develop分支推送成功"
    } else {
        Write-Error "推送develop分支失败"
        exit 1
    }
    
    # 推送标签
    $tags = git tag 2>&1
    if ($tags) {
        Write-Host "推送标签..." -ForegroundColor Yellow
        git push origin --tags 2>&1 | Out-Null
        if ($LASTEXITCODE -eq 0) {
            Write-Success "标签推送成功"
        } else {
            Write-Warning "标签推送失败"
        }
    }
    
} catch {
    Write-Error "推送代码时出现异常: $_"
    exit 1
}

# 分支保护设置指南
Write-Step "分支保护规则设置指南"
Write-Host ("`n" + ("=" * 50)) -ForegroundColor Gray
Write-Host "请手动在您的Git平台中设置以下分支保护规则:" -ForegroundColor Yellow
Write-Host "`n保护分支: master" -ForegroundColor White
Write-Host "规则设置:" -ForegroundColor White
Write-Host "  ✓ 要求Pull Request审查" -ForegroundColor Green
Write-Host "  ✓ 要求状态检查通过" -ForegroundColor Green
Write-Host "  ✓ 要求分支保持最新" -ForegroundColor Green
Write-Host "  ✓ 包括管理员" -ForegroundColor Green
Write-Host "`nGitHub: 仓库设置 → Branches → Add rule" -ForegroundColor Blue
Write-Host "GitLab: 项目设置 → Repository → Protected branches" -ForegroundColor Blue
Write-Host ("=" * 50) -ForegroundColor Gray

Write-Host "`n🎉 远程仓库配置完成!" -ForegroundColor Green
Write-Host ("=" * 50) -ForegroundColor Gray
Write-Host "下一步:" -ForegroundColor Yellow
Write-Host "1. 在Git平台设置分支保护规则" -ForegroundColor White
Write-Host "2. 邀请团队成员协作" -ForegroundColor White
Write-Host "3. 配置CI/CD流程" -ForegroundColor White
Write-Host "4. 开始正常的开发工作流程" -ForegroundColor White
