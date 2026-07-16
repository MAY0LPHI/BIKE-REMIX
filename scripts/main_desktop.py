import sys
import os

# Define a raiz do projeto (um nível acima da pasta scripts)
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# Adiciona a raiz ao path para importar o server.py
sys.path.append(ROOT_DIR)

# MUITO IMPORTANTE: Muda o diretório de trabalho para a raiz do projeto
# para que o servidor sirva os arquivos corretos (index.html, etc)
os.chdir(ROOT_DIR)

import server
import threading
import webbrowser
import time

def start_browser():
    # Aguarda o servidor estar pronto
    time.sleep(2.5)
    url = "http://localhost:5000"
    print(f"Abrindo sistema em: {url}")
    
    # Abre no navegador PADRÃO do Windows (Edge, Chrome, Firefox, etc)
    try:
        webbrowser.open(url)
    except Exception as e:
        print(f"Erro ao abrir navegador: {e}")

if __name__ == "__main__":
    # Inicia thread para abrir o navegador
    threading.Thread(target=start_browser, daemon=True).start()
    
    # Inicia o servidor (bloqueante)
    try:
        from server import (
            ThreadingHTTPServer, CombinedHTTPHandler, PORT, DIRECTORY, 
            DB_AVAILABLE, logger, check_automatic_backup, run_scheduler
        )
        
        with ThreadingHTTPServer(("0.0.0.0", PORT), CombinedHTTPHandler) as httpd:
            logger.info(f"Servidor Desktop iniciado na porta {PORT}")
            logger.info(f"Diretorio servido: {os.path.abspath(DIRECTORY)}")
            
            if DB_AVAILABLE:
                logger.info("Usando banco de dados SQLite para armazenamento")
                # Verificar backup automatico ao iniciar
                try:
                    check_automatic_backup()
                except Exception as e:
                    logger.error(f"Erro ao verificar backup: {e}")
                
                # Iniciar agendador de tarefas em segundo plano (backup automatico, etc)
                scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
                scheduler_thread.start()
                logger.info("Agendador de tarefas iniciado")
            else:
                logger.info("Usando sistema de arquivos para armazenamento")
            
            logger.info("Sistema pronto para uso!")
            logger.info("Para fechar, use o icone na bandeja (perto do relogio)")
            
            httpd.serve_forever()
            
    except Exception as e:
        import logging
        logging.error(f"Erro critico ao iniciar servidor: {e}", exc_info=True)
        input("Pressione Enter para sair...")
