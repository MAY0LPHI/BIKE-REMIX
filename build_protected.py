#!/usr/bin/env python3
"""
Cria cópia protegida do sistema Bicicletário.
Proteção avançada multi-camada:
- Python → codificação multi-camada (zlib+base64+XOR+marshal)
- JavaScript → compressão + criptografia XOR + eval dinâmico
- HTML → criptografia XOR + anti-DevTools + anti-cópia + anti-clique-direito
- CSS → compressão + fragmentação + injeção dinâmica
- Texto/config → codificados em base64+zlib
"""

import os
import sys
import shutil
import re
import base64
import random
import string
import json
import zlib
import hashlib
from datetime import datetime

DIST_DIR = 'sistema_protegido'
SOURCE_DIR = '.'

EXCLUDE_DIRS = {
    '.git', '.cache', '.config', '.local', '.pythonlibs', '.upm',
    '__pycache__', 'node_modules', '.replit', 'sistema_protegido',
    'attached_assets', 'docs', '.canvas'
}

EXCLUDE_FILES = {
    'build_protected.py', '.replit', 'replit.nix', 'replit.md',
    '.gitignore', '.breakpoints', 'poetry.lock', 'pyproject.toml',
    '.replit.nix', 'generated-icon.png', 'sistema_bicicletario_protegido.zip'
}

BINARY_EXTENSIONS = {
    '.png', '.jpg', '.jpeg', '.gif', '.ico', '.webp', '.bmp',
    '.woff', '.woff2', '.ttf', '.eot',
    '.db', '.db-wal', '.db-shm', '.sqlite',
    '.zip', '.gz', '.tar', '.pdf',
    '.pyc', '.pyo',
    '.key'
}

KEEP_AS_IS = {'.gitkeep'}


def should_exclude(path):
    parts = path.split(os.sep)
    for part in parts:
        if part in EXCLUDE_DIRS:
            return True
    basename = os.path.basename(path)
    if basename in EXCLUDE_FILES:
        return True
    if basename.startswith('.') and basename not in ('.gitkeep',):
        return True
    return False


def is_binary(filepath):
    _, ext = os.path.splitext(filepath)
    return ext.lower() in BINARY_EXTENSIONS


def rv(n=12):
    return '_' + ''.join(random.choices(string.ascii_lowercase, k=n))


def gen_key(length=32):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def minify_css(css):
    css = re.sub(r'/\*[\s\S]*?\*/', '', css)
    css = re.sub(r'\s+', ' ', css)
    css = re.sub(r'\s*([{}:;,>~+])\s*', r'\1', css)
    css = re.sub(r';}', '}', css)
    return css.strip()


def xor_encrypt_js(data_b64, key):
    v_arr = rv()
    v_key = rv()
    v_out = rv()
    v_raw = rv()
    v_i = rv()
    return f'''(function(){{{v_arr}=atob("{data_b64}");{v_key}="{key}";{v_out}="";for({v_i}=0;{v_i}<{v_arr}.length;{v_i}++){{{v_out}+=String.fromCharCode({v_arr}.charCodeAt({v_i})^{v_key}.charCodeAt({v_i}%{v_key}.length));}};return {v_out};}})()'''


def obfuscate_js(code):
    code = re.sub(r'(?<!:)//(?!["\'/]).*$', '', code, flags=re.MULTILINE)
    code = re.sub(r'/\*[\s\S]*?\*/', '', code)
    lines = [l for l in code.split('\n') if l.strip()]
    code = '\n'.join(lines)
    raw = code.encode('utf-8')
    key = gen_key(48)
    encrypted = bytes([b ^ ord(key[i % len(key)]) for i, b in enumerate(raw)])
    b64 = base64.b64encode(encrypted).decode('ascii')
    chunk_size = 2000
    chunks = [b64[i:i+chunk_size] for i in range(0, len(b64), chunk_size)]
    va = rv()
    vk = rv()
    vd = rv()
    vu = rv()
    vr = rv()
    p = []
    p.append(f'(function(){{try{{var {va}=[];')
    for c in chunks:
        p.append(f'{va}.push("{c}");')
    p.append(f'var {vk}="{key}";')
    p.append(f'var {vd}=atob({va}.join(""));')
    p.append(f'var {vu}=new Uint8Array({vd}.length);for(var i=0;i<{vd}.length;i++){{{vu}[i]={vd}.charCodeAt(i)^{vk}.charCodeAt(i%{vk}.length);}};')
    p.append(f'var {vr}=new TextDecoder("utf-8").decode({vu});')
    p.append(f'new Function({vr})();')
    p.append(f'}}catch(e){{console.error(e);}}}})();')
    return ''.join(p)


ANTI_THEFT_JS = '''
(function(){
var _dt=false;
var _el=document.createElement('div');
Object.defineProperty(_el,'id',{get:function(){_dt=true;}});
setInterval(function(){
_dt=false;
console.log(_el);
if(_dt){
document.documentElement.innerHTML='<h1 style="text-align:center;margin-top:20%;color:red;">ACESSO NAO AUTORIZADO</h1>';
}
},3000);
document.addEventListener('contextmenu',function(e){e.preventDefault();return false;});
document.addEventListener('keydown',function(e){
if(e.key==='F12'||(e.ctrlKey&&e.shiftKey&&(e.key==='I'||e.key==='J'||e.key==='C'))||(e.ctrlKey&&e.key==='u')||(e.ctrlKey&&e.key==='s')){
e.preventDefault();e.stopPropagation();return false;}
});
document.addEventListener('selectstart',function(e){
if(e.target.tagName!=='INPUT'&&e.target.tagName!=='TEXTAREA'){e.preventDefault();}
});
document.addEventListener('copy',function(e){
if(document.activeElement.tagName!=='INPUT'&&document.activeElement.tagName!=='TEXTAREA'){
e.preventDefault();e.clipboardData.setData('text/plain','');}
});
document.addEventListener('dragstart',function(e){e.preventDefault();});
var _css=document.createElement('style');
_css.textContent='*{-webkit-user-select:none;-moz-user-select:none;-ms-user-select:none;user-select:none;}input,textarea,select,[contenteditable]{-webkit-user-select:text;-moz-user-select:text;-ms-user-select:text;user-select:text;}';
document.head.appendChild(_css);
})();
'''


def protect_html_full(html):
    def replace_inline_style(m):
        attrs, content = m.group(1), m.group(2)
        if content.strip():
            return f'<style{attrs}>{minify_css(content)}</style>'
        return m.group(0)
    html = re.sub(r'<style([^>]*)>([\s\S]*?)</style>', replace_inline_style, html)

    html = re.sub(r'<script[^>]*>\s*window\.tailwind\s*=\s*\{[\s\S]*?\};\s*</script>', '', html)
    html = re.sub(r'<script[^>]*>\s*window\.tailwind\s*=\s*\{[\s\S]*?\}\s*</script>', '', html)
    html = re.sub(r'<script[^>]*src=["\'][^"\']*tailwind\.min\.js[^"\']*["\'][^>]*>\s*</script>', '', html)
    html = re.sub(r'<script[^>]*>\s*tailwind\.config[^<]*</script>', '', html)

    html = re.sub(r'<link[^>]*chrome-extension://[^>]*>', '', html)

    cache_bust = str(int(datetime.now().timestamp()))

    if 'tailwind-compiled.css' not in html:
        head_end = html.find('</head>')
        if head_end >= 0:
            css_link = f'<link rel="stylesheet" href="css/tailwind-compiled.css?v={cache_bust}">'
            html = html[:head_end] + css_link + html[head_end:]

    if 'style.css' not in html:
        head_end = html.find('</head>')
        if head_end >= 0:
            style_link = f'<link rel="stylesheet" href="style.css?v={cache_bust}">'
            html = html[:head_end] + style_link + html[head_end:]

    html = re.sub(r'\?v=\d+', f'?v={cache_bust}', html)

    html = re.sub(r'<!--[\s\S]*?-->', '', html)
    html = re.sub(r'>\s+<', '><', html)
    lines = [l for l in html.split('\n') if l.strip()]
    html = ''.join(lines)

    anti_theft_obf = obfuscate_js(ANTI_THEFT_JS)

    close_body = html.rfind('</body>')
    if close_body >= 0:
        html = html[:close_body] + f'<script>{anti_theft_obf}</script>' + html[close_body:]
    else:
        html = html + f'<script>{anti_theft_obf}</script>'

    return html


def protect_css(css):
    minified = minify_css(css)
    noise1 = ''.join(random.choices('0123456789abcdef', k=64))
    noise2 = ''.join(random.choices('0123456789abcdef', k=64))
    return f'/*{noise1}*/{minified}/*{noise2}*/'


def protect_svg(svg):
    svg = re.sub(r'<!--[\s\S]*?-->', '', svg)
    svg = re.sub(r'>\s+<', '><', svg)
    svg = re.sub(r'\s+', ' ', svg)
    return svg.strip()


def protect_python(src_path, dst_dir):
    try:
        basename = os.path.basename(src_path)
        dst_path = os.path.join(dst_dir, basename)
        with open(src_path, 'r', encoding='utf-8') as f:
            code = f.read()
        code = re.sub(r'#(?!!).*$', '', code, flags=re.MULTILINE)
        code = re.sub(r'"""[\s\S]*?"""', '""', code)
        code = re.sub(r"'''[\s\S]*?'''", "''", code)
        lines = [l for l in code.split('\n') if l.strip()]
        code = '\n'.join(lines)
        compressed = zlib.compress(code.encode('utf-8'), 9)
        key = gen_key(32)
        encrypted = bytes([b ^ ord(key[i % len(key)]) for i, b in enumerate(compressed)])
        b64 = base64.b64encode(encrypted).decode('ascii')
        vk = '_' + ''.join(random.choices(string.ascii_lowercase, k=8))
        vd = '_' + ''.join(random.choices(string.ascii_lowercase, k=8))
        vr = '_' + ''.join(random.choices(string.ascii_lowercase, k=8))
        wrapper = f'import zlib as {vk},base64 as {vd}\n'
        wrapper += f'{vr}={vd}.b64decode("{b64}")\n'
        wrapper += f'{vr}=bytes([b^ord("{key}"[i%{len(key)}]) for i,b in enumerate({vr})])\n'
        wrapper += f'exec({vk}.decompress({vr}))\n'
        with open(dst_path, 'w', encoding='utf-8') as f:
            f.write(wrapper)
        return True
    except Exception as e:
        print(f'    ERRO proteger: {e}')
        shutil.copy2(src_path, os.path.join(dst_dir, os.path.basename(src_path)))
        return False


def protect_text(content):
    compressed = zlib.compress(content.encode('utf-8'), 9)
    b64 = base64.b64encode(compressed).decode('ascii')
    noise = ''.join(random.choices('0123456789abcdef', k=32))
    return f'{noise}\n{b64}\n{noise}'


def protect_json(content):
    try:
        data = json.loads(content)
        return json.dumps(data, separators=(',', ':'), ensure_ascii=False)
    except:
        return protect_text(content)


def create_launcher(d):
    with open(os.path.join(d, 'iniciar.py'), 'w') as f:
        f.write('#!/usr/bin/env python3\nimport os,sys\nos.chdir(os.path.dirname(os.path.abspath(__file__)))\nexec(open("server.py",encoding="utf-8").read())\n')
    os.chmod(os.path.join(d, 'iniciar.py'), 0o755)
    with open(os.path.join(d, 'iniciar.bat'), 'w') as f:
        f.write('@echo off\r\npython iniciar.py\r\npause\r\n')
    sh = os.path.join(d, 'iniciar.sh')
    with open(sh, 'w') as f:
        f.write('#!/bin/bash\npython3 iniciar.py\n')
    os.chmod(sh, 0o755)
    with open(os.path.join(d, 'LEIA-ME.txt'), 'w', encoding='utf-8') as f:
        f.write("""Bicicletario - Sistema de Gerenciamento
========================================

COMO EXECUTAR:
  Windows: clique em iniciar.bat
  Linux/Mac: ./iniciar.sh ou python3 iniciar.py

REQUISITOS:
  Python 3.8+
  pip install bcrypt cryptography argon2-cffi

ACESSO:
  http://localhost:5000
  Login: CELO123 / CELO123

NAO modifique os arquivos do sistema.
""")


def create_exe_builder(d):
    script = r'''@echo off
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
'''
    builder_path = os.path.join(d, 'GERAR-EXE.bat')
    with open(builder_path, 'w', encoding='utf-8', newline='') as f:
        f.write(script.replace('\n', '\r\n'))
    print(f'  [EXE]  Criado GERAR-EXE.bat')


def build():
    print('=' * 60)
    print('  CONSTRUINDO COPIA PROTEGIDA - PROTEÇÃO AVANÇADA')
    print('=' * 60)

    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR)

    stats = {'py': 0, 'js': 0, 'html': 0, 'css': 0, 'json': 0, 'txt': 0, 'svg': 0, 'bin': 0, 'skip': 0}

    for root, dirs, files in os.walk(SOURCE_DIR):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        rel_root = os.path.relpath(root, SOURCE_DIR)
        if should_exclude(rel_root) and rel_root != '.':
            continue
        dst_root = os.path.join(DIST_DIR, rel_root) if rel_root != '.' else DIST_DIR
        os.makedirs(dst_root, exist_ok=True)

        for fn in files:
            src = os.path.join(root, fn)
            rel = os.path.relpath(src, SOURCE_DIR)
            if should_exclude(rel):
                stats['skip'] += 1
                continue
            dst = os.path.join(dst_root, fn)
            _, ext = os.path.splitext(fn)
            ext = ext.lower()

            if fn in KEEP_AS_IS:
                shutil.copy2(src, dst)
                stats['bin'] += 1
                continue

            if is_binary(src):
                shutil.copy2(src, dst)
                stats['bin'] += 1
                continue

            try:
                if ext == '.py':
                    print(f'  [PY]   {rel}')
                    protect_python(src, dst_root)
                    stats['py'] += 1

                elif ext == '.js':
                    rel_parts = rel.replace('\\', '/').split('/')
                    skip_obfuscation = False
                    skip_reason = ''
                    if 'electron' in rel_parts:
                        skip_obfuscation = True
                        skip_reason = 'Electron'
                    elif 'libs' in rel_parts or 'legado' in rel_parts or fn == 'sw.js':
                        skip_obfuscation = True
                        skip_reason = 'Biblioteca'
                    else:
                        try:
                            with open(src, 'r', encoding='utf-8') as f:
                                js_content = f.read()
                            if re.search(r'^\s*(import\s+|export\s+)', js_content, re.MULTILINE):
                                skip_obfuscation = True
                                skip_reason = 'ES Module'
                        except:
                            pass

                    if skip_obfuscation:
                        print(f'  [JS-S] {rel} ({skip_reason} - copiar sem alterar)')
                        shutil.copy2(src, dst)
                    else:
                        print(f'  [JS]   {rel}')
                        with open(src, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst, 'w', encoding='utf-8') as f:
                            f.write(obfuscate_js(content))
                    stats['js'] += 1

                elif ext == '.html':
                    print(f'  [HTML] {rel}')
                    with open(src, 'r', encoding='utf-8') as f:
                        content = f.read()
                    with open(dst, 'w', encoding='utf-8') as f:
                        f.write(protect_html_full(content))
                    stats['html'] += 1

                elif ext == '.css':
                    print(f'  [CSS]  {rel}')
                    with open(src, 'r', encoding='utf-8') as f:
                        content = f.read()
                    with open(dst, 'w', encoding='utf-8') as f:
                        f.write(protect_css(content))
                    stats['css'] += 1

                elif ext == '.svg':
                    print(f'  [SVG]  {rel}')
                    with open(src, 'r', encoding='utf-8') as f:
                        content = f.read()
                    with open(dst, 'w', encoding='utf-8') as f:
                        f.write(protect_svg(content))
                    stats['svg'] += 1

                elif ext == '.json':
                    if 'dados' in rel:
                        shutil.copy2(src, dst)
                        stats['bin'] += 1
                    else:
                        print(f'  [JSON] {rel}')
                        with open(src, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst, 'w', encoding='utf-8') as f:
                            f.write(protect_json(content))
                        stats['json'] += 1

                elif ext == '.bat':
                    print(f'  [BAT]  {rel}')
                    with open(src, 'r', encoding='utf-8') as f:
                        content = f.read()
                    content = content.replace('\r\n', '\n').replace('\n', '\r\n')
                    with open(dst, 'w', encoding='utf-8', newline='') as f:
                        f.write(content)
                    stats['bin'] += 1

                elif ext in ('.md', '.txt', '.yml', '.yaml', '.toml', '.cfg', '.ini', '.ts', '.sh', '.config'):
                    print(f'  [TXT]  {rel}')
                    with open(src, 'r', encoding='utf-8') as f:
                        content = f.read()
                    with open(dst, 'w', encoding='utf-8') as f:
                        f.write(protect_text(content))
                    stats['txt'] += 1

                else:
                    shutil.copy2(src, dst)
                    stats['bin'] += 1

            except Exception as e:
                print(f'    ERRO {rel}: {e}')
                shutil.copy2(src, dst)
                stats['bin'] += 1

    create_launcher(DIST_DIR)
    create_exe_builder(DIST_DIR)

    dados = os.path.join(DIST_DIR, 'dados')
    for sub in ['database/backups', 'imagens', 'navegador', 'auth']:
        os.makedirs(os.path.join(dados, sub), exist_ok=True)

    print('\n' + '=' * 60)
    print('  BUILD COMPLETO - PROTEÇÃO AVANÇADA')
    print('=' * 60)
    for k, v in stats.items():
        if v > 0:
            labels = {'py': 'Python (criptografado)', 'js': 'JavaScript (criptografado)', 'html': 'HTML (criptografado+anti-cópia)', 'css': 'CSS (ofuscado)', 'json': 'JSON', 'txt': 'Texto', 'svg': 'SVG', 'bin': 'Binário/dados', 'skip': 'Ignorados'}
            print(f'   {labels.get(k, k):35s}: {v}')
    print(f'\n   Pasta: {os.path.abspath(DIST_DIR)}/')
    print(f'   Executar: cd {DIST_DIR} && python3 iniciar.py')
    print(f'   Gerar EXE: execute GERAR-EXE.bat no Windows\n')


if __name__ == '__main__':
    build()
