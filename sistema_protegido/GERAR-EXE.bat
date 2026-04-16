@echo off
chcp 65001 > nul
cls
echo ============================================================
echo   GERADOR DE EXECUTAVEL - Bicicletario
echo   Este script cria o arquivo .exe do sistema
echo ============================================================
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo Instale em: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo [OK] Python encontrado

REM Instalar PyInstaller
echo.
echo [1/3] Instalando PyInstaller...
pip install pyinstaller >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Falha ao instalar PyInstaller
    pause
    exit /b 1
)
echo [OK] PyInstaller instalado

REM Criar spec
echo.
echo [2/3] Preparando build...

set "PROJ_DIR=%~dp0"
cd /d "%PROJ_DIR%"

REM Coletar todos os dados necessarios
echo [3/3] Gerando executavel... (pode levar alguns minutos)
echo.

pyinstaller --noconfirm --onefile --console ^
    --name "Bicicletario" ^
    --add-data "index.html;." ^
    --add-data "login.html;." ^
    --add-data "dashboard.html;." ^
    --add-data "admin-mobile.html;." ^
    --add-data "admin-qr.html;." ^
    --add-data "mobile-access.html;." ^
    --add-data "qrcode.html;." ^
    --add-data "style.css;." ^
    --add-data "sw.js;." ^
    --add-data "manifest.json;." ^
    --add-data "favicon.svg;." ^
    --add-data "favicon.png;." ^
    --add-data "js;js" ^
    --add-data "css;css" ^
    --add-data "libs;libs" ^
    --add-data "icons;icons" ^
    --add-data "dados;dados" ^
    --add-data "app.py;." ^
    --add-data "auth_manager.py;." ^
    --add-data "background_jobs.py;." ^
    --add-data "db_manager.py;." ^
    --add-data "jwt_manager.py;." ^
    --add-data "log_exporter.py;." ^
    --add-data "offline_storage_api.py;." ^
    --add-data "qr_generator.py;." ^
    --add-data "storage_api.py;." ^
    iniciar.py

if errorlevel 1 (
    echo.
    echo [ERRO] Falha ao gerar executavel!
    echo Verifique os erros acima.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo   EXECUTAVEL GERADO COM SUCESSO!
echo ============================================================
echo.
echo   Arquivo: dist\Bicicletario.exe
echo.
echo   Para enviar ao cliente, envie APENAS:
echo     - Bicicletario.exe
echo     - pasta dados\ (para dados iniciais)
echo.
echo   O cliente so precisa executar o .exe
echo   Nenhum Python ou dependencia necessaria!
echo ============================================================
echo.
pause
