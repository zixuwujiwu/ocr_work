Set WshShell = CreateObject("WScript.Shell")

' 获取脚本所在目录
scriptDir = Left(WScript.ScriptFullName, InStrRev(WScript.ScriptFullName, "\"))

' 切换到脚本目录
WshShell.CurrentDirectory = scriptDir

' 直接启动静默启动器（不检查文件是否存在，由Python处理错误）
pythonPath = scriptDir & "venv\Scripts\python.exe"

' 启动静默启动器（完全隐藏窗口，无控制台）
WshShell.Run """" & pythonPath & """ """ & scriptDir & "silent_launcher.py""", 0, False
