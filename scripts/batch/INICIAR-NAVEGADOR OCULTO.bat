@echo off
setlocal
cd /d "%~dp0..\.."

echo ==================================================
echo    Sistema de Bicicletario - INICIO OCULTO
echo ==================================================
echo.

:: Verifica se o runtime existe, se nao existir, chama o inicializador principal
if not exist "runtime\python.exe" (
    echo [!] Ambiente Python nao encontrado.
    echo [!] Executando configuracao inicial...
    echo.
    call "scripts\INICIAR.bat"
    exit /b
)

echo [OK] Iniciando sistema em segundo plano...
echo [OK] O navegador abrira automaticamente em instantes.
echo.

:: Usa o VBS para rodar sem mostrar a janela preta do console
if exist "scripts\INICIAR-SILENCIOSO.vbs" (
    start wscript.exe "scripts\INICIAR-SILENCIOSO.vbs"
) else (
    echo [!] Script de inicializacao silenciosa ausente.
    echo [!] Iniciando em modo visivel...
    echo.
    "runtime\python.exe" main_desktop.py
)

echo.
echo ==================================================
echo  Comando enviado! Voce pode fechar esta janela.
echo ==================================================
timeout /t 5
exit
