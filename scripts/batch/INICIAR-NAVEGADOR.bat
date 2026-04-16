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
echo Liberando portas 5000 e 5001...

:: Encerra processos nas portas de forma mais rapida
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5000 " ^| findstr "LISTENING"') do taskkill /F /PID %%a >nul 2>&1
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5001 " ^| findstr "LISTENING"') do taskkill /F /PID %%a >nul 2>&1

echo Iniciando servidor...
echo.

start /B %START_CMD%

:: Aguarda servidor ficar pronto verificando a porta (mais rapido que espera fixa)
set TENTATIVAS=0
:AGUARDAR
set /a TENTATIVAS+=1
timeout /t 1 /nobreak >nul
netstat -ano | findstr ":5000 " | findstr "LISTENING" >nul 2>&1
if errorlevel 1 (
    if %TENTATIVAS% lss 30 (
        echo Aguardando servidor... [%TENTATIVAS%s]
        goto AGUARDAR
    ) else (
        echo [AVISO] Servidor demorou para responder, abrindo mesmo assim...
    )
)

echo [OK] Servidor pronto!
echo.
echo Abrindo navegador em http://localhost:5000
echo.
start http://localhost:5000

echo.
echo ==================================================
echo Sistema rodando!
echo Servidor: http://localhost:5000
echo.
echo Dados salvos em: dados\navegador\
echo.
echo Para parar o servidor, feche esta janela
echo ==================================================
echo.
pause
