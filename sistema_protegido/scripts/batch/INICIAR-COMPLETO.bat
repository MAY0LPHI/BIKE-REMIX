@echo off
cd /d "%~dp0..\.."
chcp 65001 > nul
setlocal enabledelayedexpansion

cls
echo.
echo ============================================================
echo   GESTOR DE BICICLETARIO - INICIALIZADOR
echo ============================================================
echo.

REM --- VERIFICAR PYTHON ---
echo [1/4] Verificando Python...
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ERRO: Python nao esta instalado!
    echo.
    echo Baixe em: https://www.python.org/downloads/
    echo Marque "Add Python to PATH" durante a instalacao.
    echo.
    pause
    exit /b 1
)
for /f "tokens=*" %%v in ('python --version 2^>^&1') do echo %%v
echo [OK] Python encontrado
echo.

REM --- VERIFICAR NODE.JS ---
echo [2/4] Verificando Node.js...
where node >nul 2>nul
if %errorlevel% neq 0 (
    echo [AVISO] Node.js nao esta instalado.
    echo         Modo Desktop nao estara disponivel.
    echo         Apenas o modo Navegador podera ser usado.
    echo.
    echo  Para instalar o Node.js: https://nodejs.org/ ^(versao LTS^)
    echo.
    set NODE_OK=0
) else (
    for /f "tokens=*" %%v in ('node --version 2^>^&1') do echo %%v
    echo [OK] Node.js encontrado
    set NODE_OK=1
)
echo.

REM --- VERIFICAR / INSTALAR DEPENDENCIAS NPM ---
if "!NODE_OK!"=="1" (
    echo [3/4] Verificando dependencias do Node.js...
    if exist node_modules (
        echo [OK] Dependencias ja instaladas
    ) else (
        echo Instalando dependencias pela primeira vez...
        echo Isso pode levar alguns minutos, aguarde...
        echo.
        call npm install --prefer-offline --no-audit --no-fund
        if !errorlevel! neq 0 (
            echo ERRO ao instalar dependencias!
            pause
            exit /b 1
        )
        echo [OK] Dependencias instaladas com sucesso
    )
    echo.
) else (
    echo [3/4] Dependencias puladas ^(Node.js ausente^)
    echo.
)

REM --- VERIFICAR ARQUIVOS DO SISTEMA ---
echo [4/4] Verificando arquivos do sistema...
if exist "iniciar.py" (
    set START_CMD=python iniciar.py
    echo [OK] Versao protegida detectada
) else if exist "server.py" (
    set START_CMD=python server.py
    echo [OK] Versao original detectada
) else (
    echo ERRO: Arquivos do sistema nao encontrados!
    echo       Execute este arquivo dentro da pasta do projeto.
    pause
    exit /b 1
)
echo [OK] Arquivos do sistema encontrados
echo.

REM --- MENU DE ESCOLHA ---
echo ============================================================
echo   Tudo pronto! Como deseja iniciar o sistema?
echo ============================================================
echo.

if "!NODE_OK!"=="1" (
    echo   [1] Desktop  - Aplicacao janela no computador ^(precisa Node.js^)
    echo   [2] Navegador - Abre no navegador web ^(recomendado^)
    echo   [0] Sair
) else (
    echo   [2] Navegador - Abre no navegador web
    echo   [0] Sair
    echo.
    echo   [!] Opcao Desktop indisponivel: Node.js nao instalado
)

echo.
set /p ESCOLHA="Digite sua opcao: "
echo.

if "!ESCOLHA!"=="0" (
    echo Saindo...
    exit /b 0
)

if "!ESCOLHA!"=="1" (
    if "!NODE_OK!"=="0" (
        echo ERRO: Node.js nao instalado. Use o modo Navegador ^(opcao 2^).
        pause
        exit /b 1
    )
    goto :INICIAR_DESKTOP
)

if "!ESCOLHA!"=="2" (
    goto :INICIAR_NAVEGADOR
)

echo Opcao invalida. Reinicie e tente novamente.
pause
exit /b 1

REM --- MODO DESKTOP (ELECTRON) ---
:INICIAR_DESKTOP
echo ============================================================
echo   Iniciando em modo Desktop...
echo   Aguarde a janela abrir...
echo ============================================================
echo.
call npm start
pause
exit /b 0

REM --- MODO NAVEGADOR ---
:INICIAR_NAVEGADOR
echo ============================================================
echo   Iniciando em modo Navegador...
echo ============================================================
echo.

REM Encerrar instancias anteriores na porta 5000
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5000 " ^| findstr "LISTENING"') do (
    taskkill /F /PID %%a >nul 2>&1
)

echo Iniciando servidor...
start /B !START_CMD!

REM Aguarda servidor ficar pronto verificando a porta
set TENTATIVAS=0
:AGUARDAR
set /a TENTATIVAS+=1
timeout /t 1 /nobreak >nul
netstat -ano | findstr ":5000 " | findstr "LISTENING" >nul 2>&1
if errorlevel 1 (
    if !TENTATIVAS! lss 30 (
        echo Aguardando servidor... [!TENTATIVAS!s]
        goto AGUARDAR
    ) else (
        echo [AVISO] Servidor demorou para responder, abrindo mesmo assim...
    )
)

echo [OK] Servidor pronto!
echo.
echo Abrindo navegador em http://localhost:5000
echo.

REM Abrir no navegador disponivel
if exist "C:\Program Files\Google\Chrome\Application\chrome.exe" (
    start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" http://localhost:5000
) else if exist "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" (
    start "" "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" http://localhost:5000
) else if exist "C:\Program Files\Mozilla Firefox\firefox.exe" (
    start "" "C:\Program Files\Mozilla Firefox\firefox.exe" http://localhost:5000
) else (
    start http://localhost:5000
)

echo.
echo ============================================================
echo   Sistema rodando em: http://localhost:5000
echo   Feche esta janela para encerrar o servidor.
echo ============================================================
echo.
pause

REM Encerrar o servidor ao fechar
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5000 " ^| findstr "LISTENING"') do (
    taskkill /F /PID %%a >nul 2>&1
)
exit /b 0
