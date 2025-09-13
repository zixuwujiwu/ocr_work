Set WshShell = CreateObject("WScript.Shell")

' 获取脚本所在目录
scriptDir = Left(WScript.ScriptFullName, InStrRev(WScript.ScriptFullName, "\"))

' 切换到脚本目录
WshShell.CurrentDirectory = scriptDir

' 检查虚拟环境是否存在
On Error Resume Next
Set fso = CreateObject("Scripting.FileSystemObject")
If Err.Number <> 0 Then
    ' 如果无法创建FileSystemObject，使用替代方法
    pythonPath = scriptDir & "venv\Scripts\python.exe"
    ' 直接尝试运行，如果失败会由Python处理
Else
    pythonPath = scriptDir & "venv\Scripts\python.exe"
    If Not fso.FileExists(pythonPath) Then
        MsgBox "错误：未找到虚拟环境，请先运行 setup.bat 安装依赖", vbCritical, "截图文字识别工具"
        WScript.Quit
    End If
End If
On Error GoTo 0

' 启动程序（完全隐藏窗口）
WshShell.Run """" & pythonPath & """ run.py --autostart", 0, False

