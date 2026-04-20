@echo off
chcp 65001 > nul
title Bicicletario - Iniciando...
cd /d "%~dp0"

echo.
echo  ==========================================
echo   BICICLETARIO - Sistema
echo  ==========================================
echo.

:: Verifica se Python portatil ja existe
if exist "runtime\python.exe" goto :run

:: Primeira execucao - configura Python portatil
echo  [1/4] Baixando Python portatil (so na primeira vez)...
echo        Aguarde, pode demorar 1-2 minutos...
echo.

if not exist "runtime" mkdir runtime

powershell -NoProfile -ExecutionPolicy Bypass -Command "Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip' -OutFile 'runtime\python-embed.zip' -UseBasicParsing"

if not exist "runtime\python-embed.zip" (
    echo.
    echo  ERRO: Nao foi possivel baixar o Python.
    echo  Verifique a conexao com a internet e tente novamente.
    echo.
    pause
    exit /b 1
)

echo  [2/4] Extraindo Python...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Expand-Archive -Path 'runtime\python-embed.zip' -DestinationPath 'runtime' -Force"
del "runtime\python-embed.zip"

powershell -NoProfile -ExecutionPolicy Bypass -Command "(Get-Content 'runtime\python311._pth') -replace '#import site','import site' | Set-Content 'runtime\python311._pth'"

echo  [3/4] Instalando pip...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Invoke-WebRequest -Uri 'https://bootstrap.pypa.io/get-pip.py' -OutFile 'runtime\get-pip.py' -UseBasicParsing"
"runtime\python.exe" runtime\get-pip.py --no-warn-script-location > nul 2>&1
del "runtime\get-pip.py"

echo  [4/4] Instalando dependencias...
"runtime\python.exe" -m pip install cryptography --quiet --no-warn-script-location 2> nul

echo  [5/5] Pre-compilando arquivos para inicio rapido...
"runtime\python.exe" -m compileall -q . 2> nul

echo.
echo  Configuracao concluida!
echo.

:run
title Bicicletario - Rodando (mantenha esta janela aberta)

:: Compila arquivos novos/modificados (rapido se nada mudou)
"runtime\python.exe" -m compileall -q . 2> nul

echo  --------------------------------------------------
echo   IMPORTANTE: Se o Windows perguntar sobre
echo   Firewall, clique em "Permitir acesso"
echo   para liberar acesso pela rede local.
echo  --------------------------------------------------
echo.
echo  Iniciando o sistema...
echo  O navegador abrira automaticamente em instantes.
echo.

"runtime\python.exe" main_desktop.py

echo.
echo  Sistema encerrado.
pause
