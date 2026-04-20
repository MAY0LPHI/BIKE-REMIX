#!/usr/bin/env python3
"""
Ponto de entrada do Bicicletário para versão desktop.
Inicia o servidor HTTP na rede local e abre o navegador automaticamente.
"""
import sys
import os
import threading
import time
import webbrowser
import socket

# Ajusta o diretório de trabalho e o caminho de módulos
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(BASE_DIR)

# Garante que os módulos do sistema sejam encontrados
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

PORT = 5000


def find_free_port(start=5000):
    for p in range(start, start + 20):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('0.0.0.0', p))
                return p
        except OSError:
            continue
    return start


def get_local_ip():
    """Retorna o IP local do computador na rede."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return '127.0.0.1'


def open_browser(port, delay=1.0):
    time.sleep(delay)
    webbrowser.open(f'http://127.0.0.1:{port}/')


def main():
    global PORT
    PORT = find_free_port(5000)
    local_ip = get_local_ip()

    import logging
    logging.basicConfig(level=logging.WARNING, format='%(levelname)s - %(message)s')

    from server import (
        CombinedHTTPHandler,
        ThreadingHTTPServer,
        DB_AVAILABLE,
        check_automatic_backup,
        run_scheduler,
    )
    import threading as _t

    # Abre o navegador no computador local em background
    browser_thread = _t.Thread(target=open_browser, args=(PORT,), daemon=True)
    browser_thread.start()

    linha = "═" * 48
    print(f"")
    print(f"  ╔{linha}╗")
    print(f"  ║{'BICICLETÁRIO - Sistema Rodando':^48}║")
    print(f"  ╠{linha}╣")
    print(f"  ║  {'Este computador (Central):':<26}                ║")
    print(f"  ║  {'  http://127.0.0.1:' + str(PORT) + '/':<46}  ║")
    print(f"  ║                                                ║")
    print(f"  ║  {'Outros computadores na rede:':<26}               ║")
    print(f"  ║  {'  http://' + local_ip + ':' + str(PORT) + '/':<46}  ║")
    print(f"  ╠{linha}╣")
    print(f"  ║  Abra o endereço acima no navegador do       ║")
    print(f"  ║  bicicletário para acessar o sistema.        ║")
    print(f"  ║                                              ║")
    print(f"  ║  MANTENHA ESTA JANELA ABERTA.                ║")
    print(f"  ║  Feche-a para encerrar o sistema.            ║")
    print(f"  ╚{linha}╝")
    print(f"")

    try:
        with ThreadingHTTPServer(('0.0.0.0', PORT), CombinedHTTPHandler) as httpd:
            if DB_AVAILABLE:
                check_automatic_backup()
                sched = _t.Thread(target=run_scheduler, daemon=True)
                sched.start()
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  Sistema encerrado.")
    except Exception as e:
        print(f"\n  Erro ao iniciar: {e}")
        input("  Pressione Enter para fechar...")


if __name__ == '__main__':
    main()
