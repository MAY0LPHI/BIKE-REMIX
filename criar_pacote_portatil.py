#!/usr/bin/env python3
"""
Gera o pacote portátil do Bicicletário.
Cria um ZIP com todos os arquivos necessários.
Basta extrair o ZIP e clicar em INICIAR.bat — sem instalar nada.
"""
import os
import sys
import zipfile
from datetime import datetime

OUTPUT_ZIP = f'Bicicletario_Portatil.zip'

INCLUDE_DIRS = ['js', 'css', 'libs']

INCLUDE_FILES = [
    'index.html',
    'style.css',
    'login.html',
    'dashboard.html',
    'admin-qr.html',
    'admin-mobile.html',
    'mobile-access.html',
    'qrcode.html',
    'favicon.svg',
    'server.py',
    'db_manager.py',
    'auth_manager.py',
    'background_jobs.py',
    'storage_api.py',
    'offline_storage_api.py',
    'log_exporter.py',
    'qr_generator.py',
    'jwt_manager.py',
    'app.py',
    'main_desktop.py',
    'INICIAR.bat',
]

SKIP_DIRS = {
    '__pycache__', '.git', '.cache', '.local', '.pythonlibs', '.upm',
    'node_modules', 'sistema_protegido', 'dist_exe', 'build_exe_tmp',
    'attached_assets', 'runtime', 'dados',
}


def add_dir(zf, src_dir, zip_prefix):
    for root, dirs, files in os.walk(src_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fname in files:
            fpath = os.path.join(root, fname)
            arcname = os.path.join(zip_prefix, os.path.relpath(fpath, src_dir))
            zf.write(fpath, arcname)


def build():
    print("=" * 55)
    print("  BICICLETÁRIO - Gerador de Pacote Portátil")
    print("=" * 55)

    missing = [f for f in INCLUDE_FILES if not os.path.isfile(f) and f != 'app.py']
    if missing:
        print(f"\nAviso: arquivos não encontrados (serão ignorados): {missing}")

    with zipfile.ZipFile(OUTPUT_ZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=7) as zf:

        # Arquivos Python e HTML
        for fname in INCLUDE_FILES:
            if os.path.isfile(fname):
                zf.write(fname, fname)
                print(f"  + {fname}")

        # Pastas de assets
        for d in INCLUDE_DIRS:
            if os.path.isdir(d):
                add_dir(zf, d, d)
                print(f"  + {d}/")

        # Cria pasta dados/ vazia com subpastas (placeholder)
        for sub in ['dados/database/backups/', 'dados/imagens/', 'dados/navegador/', 'dados/auth/', 'dados/logs/']:
            zf.writestr(sub + '.gitkeep', '')

        # Cria README
        readme = """BICICLETÁRIO - Pacote Portátil
==============================

Como usar (Windows):
  1. Extraia este ZIP em qualquer pasta (ex: C:\\Bicicletario)
  2. Abra a pasta e clique duas vezes em "INICIAR.bat"
  3. Na PRIMEIRA vez, aguarde ~1 minuto enquanto o sistema
     baixa e configura o Python automaticamente
  4. O navegador abrirá com o sistema

Requisitos:
  - Windows 7 ou superior
  - Conexão com internet SOMENTE na primeira vez
  - Sem necessidade de instalar nada

Dados:
  - Tudo fica salvo na pasta "dados/" ao lado do INICIAR.bat
  - Faça backup desta pasta regularmente

Credenciais padrão:
  - Dono:        CELO123 / CELO123
  - Admin:       admin / admin123
  - Funcionario: Funcionario / 1234
"""
        zf.writestr('LEIA-ME.txt', readme)

    size_mb = os.path.getsize(OUTPUT_ZIP) / 1024 / 1024
    print(f"\n{'=' * 55}")
    print(f"  Pacote gerado: {OUTPUT_ZIP}")
    print(f"  Tamanho: {size_mb:.1f} MB")
    print(f"  Pronto para distribuir!")
    print(f"{'=' * 55}\n")


if __name__ == '__main__':
    build()
