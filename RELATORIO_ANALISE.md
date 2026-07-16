# Relatório de Análise Geral do Sistema Bicicletário

Este relatório apresenta os resultados da análise completa do código-fonte do projeto **Bicicletário**, com o objetivo de identificar bugs existentes e recomendar melhorias para facilitar a operação diária dos funcionários e definir as melhores práticas para rodar o sistema de forma local no ambiente de produção (Shopping Boulevard V.V.).

---

## 1. Bugs e Problemas Identificados

### 1.1 Bug Crítico no Launcher Local (`INICIAR.bat`)
- **Problema:** O script de inicialização do Windows (`scripts/INICIAR.bat`), responsável por rodar a aplicação localmente sem depender de instalação global do Python, tenta executar o arquivo `main_desktop.py` na linha 70.
- **Causa:** O arquivo `main_desktop.py` **não existe** no repositório. O servidor principal que deve ser chamado é o `server.py`.
- **Impacto:** O sistema falhará imediatamente ao tentar ser executado pelo atalho `.bat` do Windows.

### 1.2 Arquivo JS Reportando Falha de Sintaxe e Outros Erros Menores
- **Problema:** O script `scripts/check-system.js` relata falhas de sintaxe e dependências mal mapeadas no modo estrito se executado, com menções ao `jogos.js` e outros. Embora ele tente aplicar auto-correções, isso indica instabilidade em como o código do cliente interage com a compilação local (ES modules).

### 1.3 Dependências Opcionais Faltantes
- O backend (`auth_manager.py` e `db_manager.py`) tenta carregar os módulos `bcrypt` e `cryptography`. Quando o sistema é executado sem eles, a criptografia AES é desabilitada e os hashes caem para um fallback SHA-256 padrão (menos seguro).
- Para rodar de forma robusta e segura, essas bibliotecas deveriam ser dependências requeridas no ambiente local.

---

## 2. Sugestões de Melhoria de Usabilidade (Para os Funcionários)

O sistema atual é bastante completo, mas para o ritmo acelerado de um estacionamento (check-ins e check-outs rápidos), algumas otimizações podem poupar muito tempo:

### 2.1 Cadastro de Clientes e Bicicletas
- **Redução de Cliques:** Atualmente, o funcionário precisa cadastrar o cliente, abrir os detalhes e então cadastrar a bicicleta em fluxos separados.
- **Implementação Sugerida:** Criar um formulário unificado "Check-in Rápido para Novos Clientes", onde em uma única tela o funcionário insira o CPF, Nome e a descrição da Bicicleta de uma vez só, criando o cliente, a bicicleta e já registrando a entrada imediata.

### 2.2 Registro de Entradas/Saídas (Dashboard Principal)
- **Leitor de Código de Barras / QR Scanner Físico:** Como se trata de operação local, a melhoria que mais acelera o tempo do funcionário é integrar o uso de um leitor de código de barras USB/Bluetooth conectado diretamente ao PC. Cada cliente/bicicleta recebe um cartão. O funcionário simplesmente "bipa" o cartão e o sistema (escutando as entradas globais do teclado no frontend) automaticamente faz a Saída ou Entrada.
- **Atalhos de Teclado Universais:** Aumentar o uso do `hotkeys.js` para focar diretamente no campo de busca de CPF ou Nome (`F2` ou `Ctrl + F`), evitando que o funcionário tenha que usar o mouse.

### 2.3 Totem / Mobile Access (Autoatendimento)
- **Feedback Visual Claro:** No modal de seleção de bicicletas (`mobile-access.html`), a interface atual requer que o usuário interaja com menus suspensos customizados. Pode ser confuso para pessoas não habituadas.
- **Implementação Sugerida:** Trocar a seleção (Dropdown) por botões grandes e visuais com a foto da bicicleta (Cards), onde um único toque seleciona a bike e habilita os botões de "Pedir Entrada" ou "Pedir Saída".
- **Atualização ao Vivo de Status:** Se um usuário pedir para entrar e o atendente aprovar, o totem deveria tocar um som de "Acesso Liberado" e exibir a tela de sucesso automaticamente (usando os eventos SSE do servidor).

---

## 3. Recomendação para Rodar o Sistema Localmente

Como a intenção é rodar o sistema localmente no shopping, aqui estão as melhores práticas de implantação:

### 3.1 Execução Segura via Server Nativo Python (`server.py`)
- Em vez de usar Gunicorn/Flask, o ambiente Windows local rodará o `server.py` que já possui toda a lógica SQLite e threads.
- O arquivo `INICIAR.bat` deve ser corrigido:
  1. Alterar a linha 70 de `main_desktop.py` para `server.py`.
  2. Garantir que o instalador do PIP no `.bat` puxe `cryptography`, `bcrypt` e `sqlite3`.

### 3.2 Rede Local (Acesso pelo Totem / Celular do Funcionário)
Para que o totem (que pode ser um tablet) comunique-se com o computador onde o sistema está rodando:
1. O servidor local deve rodar o `server.py` em IP `0.0.0.0` (o que ele já faz se `HOST="0.0.0.0"` for setado).
2. O endereço do PC servidor deve ser fixado (IP Fixo no Windows), ex: `192.168.1.100`.
3. O tablet no totem acessará o sistema pelo navegador na URL: `http://192.168.1.100:5000/mobile-access.html`.

### 3.3 Rotina de Backups (Garantia de Dados)
Como o uso será local e não na nuvem, o sistema SQLite (`db_manager.py`) precisa de segurança extra.
- Sugere-se agendar uma tarefa no Windows Task Scheduler para copiar automaticamente a pasta `dados/database/backups` para um pendrive ou serviço como Google Drive de forma diária.

---
**Fim do Relatório.**
