@echo off
chcp 65001 > nul
title Bicicletário - Gerador de EXE

echo.
echo  ╔══════════════════════════════════════════╗
echo  ║     BICICLETÁRIO - Gerador de EXE        ║
echo  ╚══════════════════════════════════════════╝
echo.

:: Verifica se Python está instalado
python --version > nul 2>&1
if errorlevel 1 (
    echo  ERRO: Python não encontrado!
    echo.
    echo  Instale o Python em: https://www.python.org/downloads/
    echo  Marque a opção "Add Python to PATH" durante a instalação.
    echo.
    pause
    exit /b 1
)

echo  [1/3] Instalando dependências...
pip install pyinstaller cryptography > nul 2>&1
if errorlevel 1 (
    echo  ERRO ao instalar dependências.
    pause
    exit /b 1
)

echo  [2/3] Gerando o EXE (aguarde, pode demorar 1-2 minutos)...
python build_exe.py
if errorlevel 1 (
    echo.
    echo  ERRO ao gerar o EXE.
    pause
    exit /b 1
)

echo.
echo  [3/3] Concluído!
echo.
echo  O arquivo "Bicicletario.exe" está na pasta "dist_exe\"
echo  Copie toda a pasta "dist_exe\" para onde quiser usar o sistema.
echo.
pause
