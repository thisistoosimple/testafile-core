' Créer un objet Shell
Set objShell = CreateObject("WScript.Shell")

' Définir la commande PowerShell à exécuter
strCommand = "Start-Process python.exe -ArgumentList 'solfinale.py' -WindowStyle hidden"

' Exécuter la commande PowerShell

objShell.Run "powershell.exe -Command cd J:\cache\c", 0, True
objShell.Run "powershell.exe -Command """ & strCommand & """", 0, True
