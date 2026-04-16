@echo off
cd /d "%~dp0..\.."
chcp 65001 > nul
setlocal enabledelayedexpansion

REM Forcar adicao dos diretorios padroes do Node ao PATH caso estajam faltando
set "PATH=%PATH%;C:\Program Files\nodejs;C:\Program Files (x86)\nodejs"

cls
echo.
echo ============================================================
echo    GESTOR DE BICICLETARIO - VERSAO DESKTOP
echo    Inicializador Automatico
echo ============================================================
echo.

REM Determinar caminhos do Node e NPM
set "NODE_CMD=node"
set "NPM_CMD=npm"

if exist "C:\Program Files\nodejs\node.exe" (
    set "NODE_CMD=C:\Program Files\nodejs\node.exe"
    set "NPM_CMD=C:\Program Files\nodejs\npm.cmd"
) else if exist "C:\Program Files (x86)\nodejs\node.exe" (
    set "NODE_CMD=C:\Program Files (x86)\nodejs\node.exe"
    set "NPM_CMD=C:\Program Files (x86)\nodejs\npm.cmd"
) else (
    where node >nul 2>nul
    if !errorlevel! neq 0 (
        echo.
        echo ============================================================
        echo  ERRO: Node.js nao esta instalado neste computador!
        echo ============================================================
        echo.
        echo  Para usar a VERSAO DESKTOP, voce precisa instalar o Node.js.
        echo.
        echo  COMO INSTALAR:
        echo  1. Acesse: https://nodejs.org/
        echo  2. Clique em "LTS" (versao recomendada)
        echo  3. Baixe e instale normalmente
        echo  4. Reinicie o computador apos instalar
        echo  5. Execute este arquivo novamente
        echo.
        echo  ALTERNATIVA MAIS FACIL:
        echo  Se nao quiser instalar o Node.js, use a versao navegador:
        echo  Execute o arquivo INICIAR-NAVEGADOR.bat
        echo  Precisa apenas do Python, que e mais simples.
        echo.
        echo ============================================================
        pause
        exit /b 1
    )
)

"%NODE_CMD%" --version > nul 2>&1
for /f "usebackq" %%v in (`"%NODE_CMD%" --version`) do set NODE_VER=%%v
echo [OK] Node.js encontrado - %NODE_VER%
echo.

REM Verificar se npm esta instalado
echo [2/3] Verificando npm...
call "%NPM_CMD%" --version >nul 2>nul
if %errorlevel% neq 0 (
    echo.
    echo [ERRO] npm nao encontrado. Reinstale o Node.js em: https://nodejs.org/
    echo.
    pause
    exit /b 1
)

for /f "usebackq" %%v in (`call "%NPM_CMD%" --version`) do set NPM_VER=%%v
echo [OK] npm encontrado - v%NPM_VER%
echo.

REM Instalar dependencias
echo [3/3] Verificando dependencias...
echo.

if exist node_modules (
    echo [OK] Dependencias ja instaladas
) else (
    echo Instalando pacotes pela primeira vez, pode demorar alguns minutos...
    echo Aguarde...
    call "%NPM_CMD%" install --prefer-offline --no-audit --no-fund
    if %errorlevel% neq 0 (
        echo.
        echo [ERRO] Falha ao instalar dependencias!
        echo Verifique sua conexao com a internet e tente novamente.
        echo.
        pause
        exit /b 1
    )
    echo [OK] Dependencias instaladas com sucesso
)

echo.
echo ============================================================
echo  Tudo pronto! Iniciando aplicacao desktop...
echo  Aguarde a janela abrir...
echo ============================================================
echo.

REM Iniciar Electron
call "%NPM_CMD%" start

pause
