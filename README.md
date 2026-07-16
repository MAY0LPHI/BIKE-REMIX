# Bicicletário — Shopping Boulevard V.V.

**Sistema completo de gerenciamento de estacionamento de bicicletas** | Versão 6.2.0

[![Versão](https://img.shields.io/badge/versão-6.2.0-blue)](https://github.com/MAY0LPHI/BICICLET)
[![Python](https://img.shields.io/badge/Python-3.11%2B-yellow)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

---

## Sobre o Projeto

Sistema web profissional desenvolvido para o **Bicicletário do Shopping Boulevard V.V.**

Roda como servidor Python local na porta 5000 e é acessado pelo navegador — sem instalação de app, funciona em qualquer computador da rede. Suporta também modo Electron (desktop), app mobile via Capacitor e modo cloud (Flask/Gunicorn).

---

## Funcionalidades Principais

### Cadastro de Clientes
- Cadastro com CPF (validado), nome, telefone e categoria
- Sistema de comentários por cliente
- Busca e listagem com paginação progressiva (carregamento incremental)
- Controle de clientes ativos/inativos
- Permissões por papel: admin pode excluir, funcionário só visualiza

### Gerenciamento de Bicicletas
- Múltiplas bicicletas por cliente
- Campos: marca, modelo, cor, aro, descrição
- Foto via câmera (câmera traseira preferida) ou upload de arquivo
- Compressão automática de imagens (máx. 800px, JPEG 70%)
- Edição e exclusão com confirmação

### Registros Diários (Entradas e Saídas)
- Registro de entrada e saída de bicicletas
- Saída por duplo clique na linha da tabela
- Entrada rápida pelo botão na lista de clientes
- Reversão de saída ou remoção de acesso
- Sistema de filtros: status (em aberto, saída, pernoite, removido) e categoria
- Pernoite automático: registros sem saída há mais de 24h recebem badge "Pernoite"
- Histórico organizado por data (ano > mês > dia)
- Dashboard com gráfico de atividade semanal e horários de pico

### Exportação de Dados
- Exportação dos registros do dia em **CSV** e **PDF**
- Exportação de clientes e sistema inteiro em **Excel (.xlsx)**, **CSV** e **JSON**
- Importação de clientes e registros com detecção automática de colunas

### Totem de Autoatendimento (QR Code)
- Clientes escaneiam QR Code no totem ou pelo celular
- Solicitam entrada ou saída sem intervenção do funcionário
- Fila de solicitações pendentes atualizada a cada 10 segundos
- Administrador aprova ou rejeita com motivo no modal de solicitações
- Rota de cadastro mobile: `POST /api/mobile/register-client`
- Rota de identificação: `POST /api/mobile/identify`
- Rota de adição de bicicleta: `POST /api/mobile/bike/add`

### Gerenciamento de Usuários
- Três tipos de usuário: **Dono**, **Admin** e **Funcionário**
- Permissões granulares por módulo e ação:

| Módulo | Ações disponíveis |
|--------|-------------------|
| clientes | ver, adicionar, editar, excluir |
| registros | ver, adicionar, editar, excluir, solicitacoes |
| dados | ver, exportar, importar, exportarDados, importarDados, exportarSistema, importarSistema, limparDados |
| configuracao | ver, gerenciarUsuarios, buscaAvancada, backupVer, backupGerenciar, storageVer, storageGerenciar |
| jogos | ver |

- Ativar/desativar usuário sem excluir
- Troca de senha por qualquer admin

### Auditoria
- Log de todas as ações críticas (criação, edição, exclusão, login)
- Filtros por data início/fim e por usuário
- Exportável em Excel, CSV e PDF

### Dashboard do Dono
- Total de clientes e bicicletas cadastradas
- Ocupação atual do pátio (bicicletas dentro)
- Alertas de permanência superior a 24 horas
- Gráfico de atividade semanal (entradas por dia)
- Gráfico de horários de pico (entradas por hora, 0–23)
- Capacidade máxima configurável com edição inline

### Configurações
- Categorias customizadas com emoji (criação, edição, exclusão)
- Tema claro / escuro / sistema com persistência
- Temas personalizados (cor primária e secundária)
- Busca global por clientes, registros e bicicletas
- Configurações de performance (debounce, limite de listas)
- Configurações de notificações push automáticas
- Histórico organizado por ano/mês
- Monitor de jobs em background com barra de progresso

### Notificações Automáticas
- **Inatividade**: alerta quando nenhum cliente entrou/saiu por um período configurado
- **Ronda por acesso**: solicita verificação após X movimentações
- **Ronda periódica**: alerta de segurança em intervalos fixos

### Backup
- Backup automático e manual em arquivo ZIP
- Restauração completa com um clique
- Download direto do backup pelo navegador
- Configurações de backup com agendamento

### Mini-jogos (15 jogos)
Sistema de entretenimento para clientes aguardando, com ranking e conquistas:

| Categoria | Jogos |
|-----------|-------|
| Ação | Snake, Doom, Space Invaders, Breakout, Flappy Bird, Dinossauro |
| Palavras | Typing, Termo, Termo Dueto, Termo Quarteto |
| Diversos | Jogo da Memória, Caça Palavras, Cruzadinha, 2048, Brain Test |

- Rankings por jogo salvos localmente (top 100 pontuações)
- Conquistas com notificação toast ao desbloquear
- Controle de acesso: permissão `jogos.ver` necessária

### Outros Recursos
- **PWA / Service Worker**: funciona offline após primeiro carregamento
- **Compressão gzip**: arquivos estáticos (.js, .css, .html) servidos comprimidos
- **SSE (Server-Sent Events)**: atualizações em tempo real de jobs e dados
- **Proteção contra força bruta**: bloqueio após 5 tentativas de login por 15 min
- **Atalhos de teclado**: hotkeys configuráveis para operações frequentes
- **Modo multi-plataforma**: Web, Electron (desktop), Capacitor (mobile Android/iOS), PWA

---

## Credenciais Padrão

| Usuário | Senha | Papel |
|---------|-------|-------|
| `CELO123` | `CELO123` | Dono do Sistema |
| `admin` | `admin123` | Administrador |
| `Funcionario` | `1234` | Funcionário |

> Criadas automaticamente no primeiro boot se não existirem.

---

## Como Executar

### No Replit
O workflow **"Start application"** já está configurado. Clique em **Run** e acesse pelo preview na porta 5000.

### Via terminal (qualquer sistema)
```bash
python server.py
# Acesse: http://localhost:5000
```

### Windows sem instalação
Execute `scripts/INICIAR.bat` com duplo clique. Na primeira execução, baixa Python automaticamente.

### Cloud (Flask/Gunicorn)
```bash
pip install flask flask-cors gunicorn
gunicorn app:app --bind 0.0.0.0:5000
```

---

## Arquitetura e Engenharia do Sistema

O sistema foi arquitetado como uma aplicação modular de alto desempenho, adotando uma estratégia **SPA (Single Page Application)** no frontend e um modelo **Dual-Entry** no backend. Isso permite que ele execute tanto localmente como um binário leve de Desktop (via `server.py` nativo + SQLite), quanto em servidores de nuvem de larga escala (via Flask `app.py` + WSGI Gunicorn).

### Diagrama de Blocos

```
   SPA Frontend (HTML5 + Javascript ES Modules)
          │
          ├── Interceptor Global (injetor automático Bearer Auth)
          │
          ├── HTTP API (REST / SSE em tempo real)
          │
          ▼
   Backend Python (Multi-Plataforma)
     ├── [Desktop] server.py ──► http.server puro (sem dependências, porta 5000)
     ├── [Cloud]   app.py    ──► Flask / WSGI Gunicorn (produção)
     │
     ├── db_manager.py       ──► SQLite engine (Modo WAL, mmap 128MB, cache 20MB)
     ├── auth_manager.py     ──► Criptografia (Argon2 / bcrypt / AES-256)
     └── background_jobs.py  ──► Threads assíncronas de sincronização & monitor SSE
```

---

### Fluxo de Dados: Ciclo de Vida do Bootstrap (Inicialização)

Quando o usuário acessa o sistema, uma sequência síncrona rigorosa é executada no frontend para garantir segurança de dados e evitar o fenômeno **FOUC** (Flash of Unstyled Content):

1. **Anti-Flash Síncrono (Immediate IIFE):** Um script inline e imediato no `<head>` intercepta a carga do DOM, lê a chave `themePreference` no `localStorage` e atribui imediatamente o estilo de background do tema ao elemento `<html>`. Isso previne o piscar de tela branca por milissegundos antes do Tailwind carregar.
2. **SystemLoader (`system-loader.js`):** Instancia e executa testes rápidos e síncronos na memória:
   - *Verificação de Segurança:* Confirma acessibilidade do `localStorage` e integridade das estruturas JSON.
   - *Inicialização do Núcleo:* Valida a injeção correta dos módulos fundamentais (`Storage`, `Auth`, `Utils`).
   - *Carregamento de Protocolos:* Identifica o ambiente em execução (Electron IPC, REST API ou Offline Fallback).
   - *Ativação de Módulos:* Executa o método `Auth.init()` e detecta a presença dos contêineres de UI.
3. **Carregamento Assíncrono:** Remove a tela de carregamento (em apenas `150ms` de transição) e renderiza a tela de login ou o dashboard principal reativo.

---

### Mecanismo de Segurança de Camada

A comunicação entre o cliente e o servidor é blindada por duas barreiras automáticas:

*   **No Cliente (Interceptor Global - `auth.js`):** O método global `window.fetch` é decorado usando uma IIFE (Immediately Invoked Function Expression). Ela intercepta todas as chamadas HTTP direcionadas para `/api/*`, injetando automaticamente o header `Authorization: Bearer <token>` a partir da sessão ativa no `Storage`. Isso simplifica a escrita de novos módulos de negócio, removendo a necessidade de tratar cabeçalhos em solicitações individuais.
*   **No Servidor (Rate Limiting & Privilege Guards):**
    *   *Rate Limiter:* Monitora acessos por IP usando janela deslizante na memória. Limita `/api/auth/login` em 10 requisições/min (anti-força bruta) e rotas gerais em 120 requisições/min.
    *   *Privilege Guard:* Middleware avalia o payload do Bearer Token e impede que usuários com papel `funcionario` acessem rotas do tipo `DELETE` ou endpoints administrativos (`/api/backup`, `/api/users`), retornando `403 Forbidden`.

---

### Fluxo de Check-in e Check-out Reativo

```
 Operador/Totem           JS Manager             Interceptor             Servidor API          SQLite/Storage
       │                      │                       │                        │                      │
       │─── Inicia entrada ──►│                       │                        │                      │
       │    de bicicleta      │── Injeta Token ──────►│                        │                      │
       │                      │   Bearer Header       │─── Envia POST ────────►│                      │
       │                      │                       │    /api/registro       │── Valida Token ─────►│
       │                      │                       │                        │   e insere no banco  │
       │                      │                       │                        │◄── Sucesso (201) ────│
       │                      │◄── Retorna Registro ──│                        │                      │
       │◄── Atualiza UI ──────│    criado com sucesso │                        │                      │
       │    (Áudio/Notif)     │                       │                        │                      │
```

---

### Adaptação de Interface (Aesthetics & Mobile-First)

*   **Mobile-First CSS Grid:** A interface foi construída usando uma hierarquia de pontos de quebra inteligentes. Resoluções abaixo de `640px` colapsam tabelas complexas em cartões dinâmicos (`responsive-table`), ocultam navegações horizontais e fixam uma **Bottom Navigation Bar** com alvos de toque de tamanho mínimo `52x48px` (WCAG 2.5.5).
*   **iOS Safe-Area & Viewport Fit:** Uso de `viewport-fit=cover` e variáveis CSS dinâmicas baseadas em `env(safe-area-inset-bottom)` garantem que a barra inferior de navegação não fique atrás do indicador de gestos do sistema em iPhones e dispositivos Android modernos.
*   **Autofill Override:** O estilo global de autofill do navegador (`-webkit-autofill`) é neutralizado usando sombras internas (`-webkit-box-shadow` inset com a cor exata do tema dark). Isso impede que campos de preenchimento automático fiquem com a cor branca original do navegador sob o tema escuro.

---

---

## API REST — Endpoints

### Autenticação
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/api/auth/login` | Login com username e password |

### Clientes
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/clients` | Listar todos os clientes |
| POST | `/api/client` | Criar/atualizar cliente |
| GET | `/api/client/:id` | Buscar cliente por ID |
| DELETE | `/api/client/:id` | Excluir cliente |
| POST | `/api/clear/clients` | Limpar todos os clientes |
| POST | `/api/import/clients` | Importar clientes em lote |

### Registros
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/registros` | Listar registros |
| POST | `/api/registro` | Criar registro |
| GET | `/api/registro/:id` | Buscar registro |
| DELETE | `/api/registro/:id` | Excluir registro |
| POST | `/api/clear/registros` | Limpar registros |
| POST | `/api/import/registros` | Importar registros em lote |

### Categorias
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/categorias` | Listar categorias |
| POST | `/api/categorias` | Salvar categorias |
| POST | `/api/clear/categorias` | Limpar categorias |

### Usuários
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/users` | Listar usuários |
| POST | `/api/users` | Criar usuário |
| PUT | `/api/users/:id` | Atualizar usuário |
| DELETE | `/api/users/:id` | Excluir usuário |
| POST | `/api/users/change-password` | Trocar senha |

### Sistema e Configuração
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/health` | Status do servidor |
| GET | `/api/storage-mode` | Modo de armazenamento atual |
| GET/POST | `/api/system-config` | Configurações do sistema |
| GET | `/api/sync/status` | Status de sincronização pendente |
| POST | `/api/migrate` | Migrar dados JSON → SQLite |

### Backup
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/backups` | Listar backups |
| POST | `/api/backup` | Criar backup |
| POST | `/api/backup/restore` | Restaurar backup |
| POST | `/api/backup/upload` | Fazer upload de backup |
| GET/POST | `/api/backup/settings` | Configurações de backup |
| GET | `/api/backup/download/:id` | Baixar arquivo de backup |

### Mobile e QR
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/solicitacoes` | Listar solicitações QR pendentes |
| POST | `/api/solicitacoes` | Criar solicitação QR |
| POST | `/api/solicitacoes/process` | Aprovar ou rejeitar solicitação |
| POST | `/api/mobile/register-client` | Cadastro pelo totem mobile |
| POST | `/api/mobile/bike/add` | Adicionar bike pelo mobile |
| POST | `/api/mobile/identify` | Identificar cliente pelo mobile |

### Jobs e Tempo Real
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/jobs` | Listar jobs ativos e recentes |
| GET | `/api/job/:id` | Detalhe de um job |
| GET | `/api/changes` | Contadores de mudanças |
| GET | `/api/events` | Stream SSE de eventos em tempo real |
| POST | `/api/notify-change` | Notificar mudança de dados |

### Mídia
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/api/upload-image` | Upload de imagem |
| GET | `/api/audit` | Log de auditoria |
| POST | `/api/audit` | Registrar ação de auditoria |

---

## Banco de Dados — Estrutura SQLite

| Tabela | Campos principais |
|--------|-------------------|
| `clientes` | id, cpf (único), nome, telefone, categoria, comentarios, ativo, data_cadastro |
| `bicicletas` | id, cliente_id (FK), descricao, marca, modelo, cor, aro, ativa |
| `registros` | id, cliente_id (FK), bicicleta_id (FK), data_hora_entrada, data_hora_saida, pernoite, acesso_removido, origem |
| `usuarios` | id, username (único), password_hash, nome, tipo, ativo, permissoes |
| `auditoria` | id, usuario, acao, detalhes, timestamp |
| `categorias` | id, nome (único), emoji |
| `configuracoes` | chave, valor |
| `sincronizacao_pendente` | tipo, operacao, dados, sincronizado |

**Índices criados automaticamente:** CPF, nome (case-insensitive), cliente_id, bicicleta_id, data de entrada, usuário e timestamp de auditoria.

**Otimizações SQLite:** WAL mode, cache de 20MB, mmap de 128MB, busy timeout de 5s, chaves estrangeiras ativas.

---

## Estrutura de Arquivos

```
/
├── server.py                    # Servidor principal (HTTP + API REST)
├── db_manager.py                # Gerenciador SQLite
├── auth_manager.py              # Autenticação (bcrypt / SHA-256)
├── background_jobs.py           # Jobs assíncronos e SSE
├── storage_api.py               # API REST de armazenamento por arquivo
├── app.py                       # Wrapper Flask para deploy cloud
│
├── index.html                   # Interface principal (6 abas)
├── login.html                   # Tela de login
├── dashboard.html               # Dashboard alternativo
├── mobile-access.html           # Interface mobile
├── admin-mobile.html            # Painel admin mobile
├── admin-qr.html                # Gerador de QR para totem
├── qrcode.html                  # Exibição de QR Code
├── style.css                    # CSS customizado (glass, dark mode)
├── sw.js                        # Service Worker (PWA/offline)
├── manifest.json                # Manifesto PWA
│
├── js/
│   ├── app-modular.js           # Entry point — orquestra todos os módulos
│   ├── cadastros/
│   │   ├── clientes.js          # ClientesManager: cadastro, busca, paginação
│   │   └── bicicletas.js        # BicicletasManager: CRUD bikes, fotos, câmera
│   ├── registros/
│   │   ├── registros-diarios.js # RegistrosManager: entradas/saídas, filtros, exports
│   │   └── conexoes-qr.js       # ConexoesQRManager: solicitações QR, aprovação
│   ├── dono/
│   │   └── dashboard.js         # DonoDashboard: métricas, gráficos, capacidade
│   ├── usuarios/
│   │   └── usuarios.js          # Usuarios: CRUD usuários, permissões, auditoria
│   ├── configuracao/
│   │   └── configuracao.js      # ConfiguracaoManager: categorias, tema, backup
│   ├── jogos/
│   │   └── jogos.js             # JogosManager: 15 mini-jogos, ranking, conquistas
│   └── shared/
│       ├── storage.js           # Camada de abstração de dados (localStorage/API/Electron)
│       ├── auth.js              # Auth: login, sessão, permissões, brute-force protection
│       ├── utils.js             # Utilitários: UUID, CPF, telefone, debounce
│       ├── modals.js            # Modals: alert, confirm, prompt, showImage
│       ├── notifications.js     # NotificationManager: inatividade, rondas
│       ├── job-monitor.js       # JobMonitor: SSE, progresso, toasts
│       ├── audit-logger.js      # logAction(): registro de auditoria
│       ├── performance-config.js# PerformanceConfig: debounce, limites de lista
│       ├── platform.js          # Detecção: web, electron, capacitor, PWA
│       ├── file-storage.js      # FileStorage: API REST de arquivos
│       ├── offline-storage.js   # Armazenamento offline
│       ├── photo-handler.js     # Captura e compressão de fotos
│       ├── config.js            # Config global (capacidade, horas de permanência)
│       ├── constants.js         # Constantes do sistema
│       ├── validator.js         # Validações de dados
│       ├── sanitizer.js         # Sanitização de inputs
│       ├── logger.js            # Logger do frontend
│       ├── debug.js             # Utilitários de debug
│       ├── hotkeys.js           # Atalhos de teclado
│       ├── help-guide.js        # Guia de ajuda
│       ├── system-loader.js     # Carregamento e inicialização do sistema
│       └── modals.js            # Sistema de modais
│
├── css/
│   ├── tailwind-compiled.css    # Tailwind pré-compilado
│   └── tailwind-input.css       # Source do Tailwind
├── libs/
│   ├── tailwind.min.js          # Tailwind offline
│   ├── lucide.js                # Ícones SVG Lucide
│   └── xlsx.full.min.js         # SheetJS (export Excel)
├── electron/
│   ├── main.js                  # Processo principal do Electron
│   ├── preload.js               # Preload (IPC bridge)
│   └── storage-backend.js       # Backend de armazenamento nativo
├── dados/                       # Dados em runtime (não versionado)
│   ├── database/
│   │   ├── bicicletario.db      # Banco SQLite principal
│   │   └── backups/             # Backups automáticos
│   ├── auth/                    # Tokens e chave de criptografia
│   ├── imagens/                 # Fotos de bicicletas
│   └── navegador/               # Dados em JSON (modo arquivo)
├── scripts/
│   ├── post-merge.sh            # Script executado após merge de PR
│   ├── INICIAR.bat              # Launcher Windows
│   └── check-system.js          # Verificação do sistema
├── docs/                        # Documentação técnica
└── tests/                       # Testes e verificações
```

---

## Dependências

### Python (backend)
```
# Obrigatório — já incluso no Python 3.11+
sqlite3, http.server, zipfile, gzip, threading, logging

# Opcionais — melhoram segurança e recursos
cryptography>=41.0.0   # Criptografia AES (Fernet) para dados sensíveis
bcrypt>=4.1.0          # Hash seguro de senhas (fallback: SHA-256)
argon2-cffi>=23.1.0    # Hash alternativo de senhas

# Para deploy cloud
flask>=3.0.0
flask-cors>=4.0.0
```

Instalar opcionais:
```bash
pip install cryptography bcrypt argon2-cffi flask flask-cors
```

### Node.js (apenas para recompilar o Tailwind)
```bash
npm install
npx tailwindcss -i css/tailwind-input.css -o css/tailwind-compiled.css --minify
```

---

## Segurança

- Senhas com **bcrypt** (custo 12) ou SHA-256 + salt como fallback automático
- Proteção contra força bruta: **bloqueio após 5 tentativas** de login por 15 minutos
- **Auditoria** de todas as ações críticas registradas no banco SQLite
- Criptografia **AES via Fernet** para dados sensíveis em `dados/auth/` (quando `cryptography` disponível)
- Headers de segurança em todas as respostas HTTP
- Permissões granulares por módulo e ação — validadas no servidor e no cliente

---

## Histórico de Versões

| Versão | Data | Destaques |
|--------|------|-----------|
| **v6.2.0** | Abr/2026 | Seleção visual de bicicletas, busca com autocomplete, filtro de auditoria, documentação completa |
| **v6.1.2** | Abr/2026 | Ajustes de configuração e segurança |
| **v6.1.1** | Abr/2026 | Otimização de performance, novos jogos |
| **v6.1.0** | Mar/2026 | Desempenho e robustez |
| **v6.0.x** | Mar/2026 | Atualização completa da versão 6 |
| **v5.x** | Jan–Fev/2026 | Reorganização, upload de arquivos, modo online |
| **v3.x** | Jan/2026 | Módulo de jogos, clean code, documentação PT-BR |
| **v3.0** | Jan/2026 | SQLite, autenticação offline, sincronização automática |

---

## Documentação Técnica

A pasta `docs/` contém documentação detalhada:

- `DOCUMENTACAO.md` — Arquitetura e esquema do banco
- `MANUAL_USUARIO.md` — Manual do usuário final
- `MANUAL_CONFIGURACAO.md` — Guia de configuração
- `MANUAL_JOGOS.md` — Documentação dos mini-jogos
- `ESTRUTURA-DADOS.txt` — Estrutura completa dos dados
- `EXPORTACAO-IMPORTACAO-DADOS.md` — Guia de importação/exportação
- `NOTIFICACOES-E-ALARMES.md` — Sistema de alertas
- `FUNCIONALIDADE-PERNOITE.md` — Controle de pernoites
- `SECURITY.md` — Modelo de segurança

---

**Desenvolvido para o Bicicletário do Shopping Boulevard V.V.**
