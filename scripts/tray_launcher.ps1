Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

# Previne múltiplas instâncias usando um Mutex
$mutex = New-Object System.Threading.Mutex($false, "BicicletarioTrayMutex")
if (!$mutex.WaitOne(0, $false)) {
    # Já existe uma instância rodando. Abre o navegador e encerra esta.
    Start-Process "http://localhost:5000"
    exit
}

# Configurações de caminhos
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$rootDir = (Get-Item $scriptDir).Parent.FullName
$pythonPath = Join-Path $scriptDir "runtime\python.exe"
$mainScript = Join-Path $scriptDir "main_desktop.py"
$iconPath = Join-Path $rootDir "favicon.png"

$logFile = Join-Path $scriptDir "server_console.log"

# Função para encerrar o processo Python
function Stop-Bicicletario {
    if ($global:PythonProcess) {
        Stop-Process -Id $global:PythonProcess.Id -Force -ErrorAction SilentlyContinue
        $global:PythonProcess = $null
    }
    # Força encerramento de qualquer outro processo na porta 5000 por segurança
    $portProcess = Get-NetTCPConnection -LocalPort 5000 -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess
    if ($portProcess) { Stop-Process -Id $portProcess -Force -ErrorAction SilentlyContinue }
}

# Função para iniciar o servidor
function Start-Bicicletario {
    Stop-Bicicletario
    # Limpa o log anterior
    Set-Content -Path $logFile -Value "--- Iniciando Servidor ---`n"
    
    # Define variável de ambiente para desativar o buffer do Python (importante para o log aparecer na hora)
    $env:PYTHONUNBUFFERED = "1"
    
    # Inicia o processo delegando o redirecionamento para o CMD (evita buffer do PowerShell)
    $args = "/c `"`"$pythonPath`" -u `"$mainScript`" > `"$logFile`" 2>&1`""
    $global:PythonProcess = Start-Process -FilePath "cmd.exe" -ArgumentList $args -WorkingDirectory $scriptDir -WindowStyle Hidden -PassThru
}

# Configuração do Ícone na Bandeja
$notifyIcon = New-Object System.Windows.Forms.NotifyIcon
$contextMenu = New-Object System.Windows.Forms.ContextMenuStrip
$notifyIcon.ContextMenuStrip = $contextMenu
$notifyIcon.Text = "Bicicletario - Servidor Ativo"
$notifyIcon.Visible = $true

# Tenta carregar o favicon como ícone, se falhar usa um ícone de sistema
try {
    if (Test-Path $iconPath) {
        $bmp = [System.Drawing.Bitmap]::FromFile($iconPath)
        $hIcon = $bmp.GetHicon()
        $notifyIcon.Icon = [System.Drawing.Icon]::FromHandle($hIcon)
    } else {
        $notifyIcon.Icon = [System.Drawing.Icon]::ExtractAssociatedIcon($pythonPath)
    }
} catch {
    $notifyIcon.Icon = [System.Drawing.SystemIcons]::Application
}
$menuAbrir = $contextMenu.Items.Add("Abrir no Navegador")
$menuPastaDados = $contextMenu.Items.Add("Abrir Pasta de Dados")
$menuLogs = $contextMenu.Items.Add("Ver Logs de Auditoria")
$menuReiniciar = $contextMenu.Items.Add("Reiniciar Servidor")
$contextMenu.Items.Add("-")
$menuSair = $contextMenu.Items.Add("Sair e Encerrar")

# Ações do Menu
$menuAbrir.Add_Click({
    Start-Process "http://localhost:5000"
})

$menuPastaDados.Add_Click({
    Start-Process (Join-Path $rootDir "dados")
})

$menuLogs.Add_Click({
    # Abre um CMD que mostra o log em tempo real (estilo tail -f)
    Start-Process "cmd.exe" -ArgumentList "/c title Bicicletario - Logs em Tempo Real && powershell -Command `"Get-Content -Path '$logFile' -Wait -Tail 50`""
})

$menuReiniciar.Add_Click({
    $notifyIcon.ShowBalloonTip(3000, "Bicicletário", "Reiniciando servidor...", [System.Windows.Forms.ToolTipIcon]::Info)
    Start-Bicicletario
})

$menuSair.Add_Click({
    $notifyIcon.Visible = $false
    Stop-Bicicletario
    [System.Windows.Forms.Application]::Exit()
    exit
})

# Clique duplo no ícone abre o sistema
$notifyIcon.Add_DoubleClick({
    Start-Process "http://localhost:5000"
})

# Inicia o servidor e mostra notificação
Start-Bicicletario
$notifyIcon.ShowBalloonTip(5000, "Bicicletário", "O sistema está rodando em segundo plano.", [System.Windows.Forms.ToolTipIcon]::Info)

# Mantém o script rodando
[System.Windows.Forms.Application]::Run()
