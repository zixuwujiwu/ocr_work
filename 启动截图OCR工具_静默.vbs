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
        ' 静默退出，不显示错误信息
        WScript.Quit
    End If
End If
On Error GoTo 0

' 启动静默启动器（完全隐藏窗口，无控制台）
WshShell.Run """" & pythonPath & """ """ & scriptDir & "silent_launcher.py""", 0, False
