Set WshShell = CreateObject("WScript.Shell")
' Comando para rodar o PowerShell de forma oculta com o gerenciador da bandeja
' O parametro 0 no final oculta a janela do console
' O Bypass garante que o script rode mesmo se as politicas de execucao forem restritivas
cmd = "powershell -ExecutionPolicy Bypass -WindowStyle Hidden -File " & chr(34) & "scripts\tray_launcher.ps1" & chr(34)
WshShell.Run cmd, 0, False
Set WshShell = Nothing
