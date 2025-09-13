Set WshShell = CreateObject("WScript.Shell")

' 获取脚本所在目录
scriptDir = Left(WScript.ScriptFullName, InStrRev(WScript.ScriptFullName, "\"))

' 切换到脚本目录
WshShell.CurrentDirectory = scriptDir

' 检查虚拟环境是否存在
Set fso = CreateObject("Scripting.FileSystemObject")
pythonPath = scriptDir & "venv\Scripts\python.exe"

If Not fso.FileExists(pythonPath) Then
    ' 静默模式：不显示错误对话框，直接退出
    WScript.Quit
End If

' 启动程序（完全隐藏窗口，包括控制台）
' 参数说明：0=隐藏窗口，False=不等待程序结束
WshShell.Run """" & pythonPath & """ run.py --autostart", 0, False

