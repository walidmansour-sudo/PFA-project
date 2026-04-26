Set objShell = CreateObject("WScript.Shell")
scriptDir = Left(WScript.ScriptFullName, InStrRev(WScript.ScriptFullName, "\"))
objShell.Run "cmd /c cd /d """ & scriptDir & """ && python analyse_ventes.py", 0, False