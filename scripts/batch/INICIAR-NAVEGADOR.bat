@echo off
cd /d "%~dp0..\.."
cls
echo ==================================================
echo  Sistema de Bicicletario - VERSAO NAVEGADOR
echo  BICICLETARIO SHOP. BOULEVARD V.V.
echo ==================================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo.
    echo Instale o Python em: https://www.python.org/downloads/
    echo Marque a opcao "Add Python to PATH" na instalacao
    echo.
    pause
    exit /b 1
)

if exist "iniciar.py" (
    set START_CMD=python iniciar.py
    echo [OK] Versao protegida detectada
) else if exist "server.py" (
    set START_CMD=python server.py
    echo [OK] Versao original detectada
) else (
    echo [ERRO] Arquivos do sistema nao encontrados!
    echo Execute este script dentro da pasta do projeto.
    echo.
    pause
    exit /b 1
)

echo [OK] Python encontrado
echo [OK] Pasta do projeto correta
echo.
:: Encerra processos nas portas e tambem o lançador de bandeja anterior
echo Limpando instancias anteriores...
powershell -Command "Get-CimInstance Win32_Process | Where-Object { `$_.CommandLine -like '*tray_launcher.ps1*' -and `$_.CommandLine -notlike '*Get-CimInstance*' } | ForEach-Object { Stop-Process -Id `$_.ProcessId -Force -ErrorAction SilentlyContinue }"
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5000 " ^| findstr "LISTENING"') do taskkill /F /PID %%a >nul 2>&1
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5001 " ^| findstr "LISTENING"') do taskkill /F /PID %%a >nul 2>&1

echo Iniciando servidor em segundo plano...
echo.

:: Chama o lançador silencioso (que ativa o ícone na bandeja e o servidor)
if exist "scripts\INICIAR-SILENCIOSO.vbs" (
    start wscript.exe "scripts\INICIAR-SILENCIOSO.vbs"
) else (
    echo [ERRO] Arquivo de inicializacao silenciosa nao encontrado!
    pause
    exit /b 1
)

echo [OK] Servidor iniciado na bandeja do sistema!
echo [OK] O navegador abrira automaticamente em instantes.
echo.
echo ==================================================
echo  Voce ja pode fechar esta janela.
echo  O sistema continuara rodando no icone perto do relogio.
echo ==================================================
timeout /t 5
exit
