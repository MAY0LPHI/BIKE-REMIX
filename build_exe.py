#!/usr/bin/env python3
"""
Script de build para gerar o Bicicletário.exe (Windows).

Execute no Windows com Python instalado:
    python build_exe.py

Pré-requisito:
    pip install pyinstaller
"""
import os
import sys
import shutil
import subprocess

# Diretórios/arquivos de dados estáticos a empacotar junto ao exe
DATA_DIRS = [
    ('js', 'js'),
    ('css', 'css'),
    ('libs', 'libs'),
]

DATA_FILES = [
    'index.html',
    'login.html',
    'dashboard.html',
    'admin-qr.html',
    'admin-mobile.html',
    'mobile-access.html',
    'qrcode.html',
    'favicon.svg',
]

PY_MODULES = [
    'server.py',
    'db_manager.py',
    'auth_manager.py',
    'background_jobs.py',
    'storage_api.py',
    'offline_storage_api.py',
    'log_exporter.py',
    'qr_generator.py',
    'jwt_manager.py',
]


def build():
    print("=" * 60)
    print("  BICICLETÁRIO - Gerador de EXE")
    print("=" * 60)

    # Verifica PyInstaller
    try:
        import PyInstaller
    except ImportError:
        print("ERRO: PyInstaller não encontrado.")
        print("Instale com:  pip install pyinstaller")
        sys.exit(1)

    # Monta lista --add-data para PyInstaller
    sep = ';' if sys.platform == 'win32' else ':'
    add_data_args = []

    base = os.path.dirname(os.path.abspath(__file__))

    for src_dir, dst_dir in DATA_DIRS:
        full = os.path.join(base, src_dir)
        if os.path.isdir(full):
            add_data_args += ['--add-data', f'{full}{sep}{dst_dir}']

    for fname in DATA_FILES:
        full = os.path.join(base, fname)
        if os.path.isfile(full):
            add_data_args += ['--add-data', f'{full}{sep}.']

    for pyfile in PY_MODULES:
        full = os.path.join(base, pyfile)
        if os.path.isfile(full):
            add_data_args += ['--add-data', f'{full}{sep}.']

    # Pasta de saída limpa
    dist_path = os.path.join('dist_exe')
    build_path = os.path.join('build_exe_tmp')

    cmd = [
        sys.executable, '-m', 'PyInstaller',
        '--onefile',
        '--name', 'Bicicletario',
        '--distpath', dist_path,
        '--workpath', build_path,
        '--specpath', build_path,
        '--console',
        '--clean',
    ] + add_data_args + ['main_desktop.py']

    print(f"\nExecutando PyInstaller...\n")
    result = subprocess.run(cmd, capture_output=False)

    if result.returncode != 0:
        print("\nERRO durante a geração do EXE.")
        sys.exit(1)

    # Cria pasta dados/ junto ao exe
    dados_dir = os.path.join(dist_path, 'dados')
    for sub in ['database/backups', 'imagens', 'navegador', 'auth', 'logs']:
        os.makedirs(os.path.join(dados_dir, sub), exist_ok=True)

    # Cria arquivo README junto
    readme = os.path.join(dist_path, 'LEIA-ME.txt')
    with open(readme, 'w', encoding='utf-8') as f:
        f.write("""BICICLETÁRIO - Sistema de Gerenciamento
========================================

Como usar:
  1. Abra a pasta e clique duas vezes em "Bicicletario.exe"
  2. O sistema irá abrir automaticamente no seu navegador
  3. Para encerrar, feche a janela preta que aparece no fundo

Dados:
  - Todos os dados ficam salvos na pasta "dados/" ao lado do .exe
  - Faça backup desta pasta regularmente

Credenciais padrão:
  - Dono:        CELO123 / CELO123
  - Admin:       admin / admin123
  - Funcionário: Funcionario / 1234
""")

    print("\n" + "=" * 60)
    print(f"  EXE gerado com sucesso!")
    print(f"  Pasta: {os.path.abspath(dist_path)}/")
    print(f"  Arquivo: Bicicletario.exe")
    print("=" * 60)

    # Limpa pasta temporária de build
    if os.path.isdir(build_path):
        shutil.rmtree(build_path, ignore_errors=True)


if __name__ == '__main__':
    build()
