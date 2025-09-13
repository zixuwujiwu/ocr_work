Set WshShell = CreateObject("WScript.Shell")

' 获取脚本所在目录
scriptDir = Left(WScript.ScriptFullName, InStrRev(WScript.ScriptFullName, "\"))

' 切换到脚本目录
WshShell.CurrentDirectory = scriptDir

' 直接启动程序（不检查文件是否存在，由Python处理错误）
pythonPath = scriptDir & "venv\Scripts\python.exe"

' 启动程序（完全隐藏窗口）
WshShell.Run """" & pythonPath & """ run.py --autostart", 0, False
