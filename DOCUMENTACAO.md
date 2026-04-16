# Bicicletário — Documentação Completa do Projeto
> Gerado em Abril/2026. Este documento serve como handoff completo para qualquer IA ou desenvolvedor continuar o projeto.

---

## 1. O QUE É O PROJETO

Sistema de gerenciamento de bicicletário para o **Shopping Boulevard V.V.** Permite:
- Cadastrar clientes e suas bicicletas (com foto)
- Registrar entrada e saída diária de bicicletas
- Controlar "pernoites" (bicicletas que ficam fora do horário)
- Gerenciar usuários do sistema (Dono, Admin, Funcionário)
- Acesso por totem de autoatendimento (clientes se identificam pelo celular)
- 15 mini-jogos para entretenimento dos clientes
- Dashboard do dono com gráficos

O sistema roda como **servidor Python local** e o frontend é acessado pelo navegador — sem instalação de app, funciona em qualquer computador da rede.

---

## 2. ARQUITETURA

```
┌─────────────────────────────────────────────────────┐
│  NAVEGADOR (Chrome/Edge/Firefox)                    │
│  index.html + style.css + js/* + libs/*             │
└──────────────────┬──────────────────────────────────┘
                   │ HTTP REST + SSE
┌──────────────────▼──────────────────────────────────┐
│  server.py  (Python http.server, porta 5000)        │
│  ├── Serve arquivos estáticos (GET /)               │
│  ├── API REST (/api/*)                              │
│  ├── SSE events (/api/events) — tempo real         │
│  └── Gzip, segurança, logs                         │
├─────────────────────────────────────────────────────┤
│  db_manager.py  → SQLite (dados/database/*.db)     │
│  auth_manager.py → Autenticação (bcrypt/SHA-256)   │
│  background_jobs.py → Jobs assíncronos (import)    │
│  jwt_manager.py → Tokens JWT para mobile           │
│  qr_generator.py → QR code para totem             │
│  log_exporter.py → Export CSV/TXT de logs         │
└─────────────────────────────────────────────────────┘
                   │
         dados/ (SQLite DB + arquivos)
         ├── database/bicicletario.db
         ├── auth/
         ├── imagens/  (fotos de bicicletas)
         ├── navegador/ (JSON legado)
         ├── logs/
         └── database/backups/
```

---

## 3. CREDENCIAIS PADRÃO

| Usuário    | Senha    | Papel             |
|------------|----------|-------------------|
| CELO123    | CELO123  | Dono do Sistema   |
| admin      | admin123 | Administrador     |
| Funcionario | 1234    | Funcionário       |

> Credenciais são criadas automaticamente no primeiro boot se não existirem.

---

## 4. ESTRUTURA DE ARQUIVOS

```
/ (raiz do projeto)
├── server.py              ← Servidor principal (porta 5000)
├── db_manager.py          ← Banco SQLite (singleton get_db_manager())
├── auth_manager.py        ← Auth offline bcrypt/SHA-256
├── background_jobs.py     ← Jobs assíncronos de import
├── jwt_manager.py         ← JWT para mobile/QR
├── qr_generator.py        ← Geração de QR codes
├── log_exporter.py        ← Export de logs CSV/TXT
├── offline_storage_api.py ← API storage SQLite + fallback JSON
├── storage_api.py         ← API storage JSON (legado)
├── app.py                 ← Flask wrapper para deploy Render/Discloud
├── main_desktop.py        ← Launcher portátil (abre browser, exibe IP)
├── criar_pacote_portatil.py ← Gera Bicicletario_Portatil.zip
├── INICIAR.bat            ← Launcher Windows (baixa Python se não tiver)
├── requirements.txt       ← Dependências Python
│
├── index.html             ← Painel admin desktop (2300+ linhas, 6 abas)
├── login.html             ← Página de login
├── admin-mobile.html      ← Painel admin mobile (5 abas)
├── mobile-access.html     ← Totem autoatendimento clientes
├── dashboard.html         ← Dashboard dono
├── admin-qr.html          ← Painel QR admin
├── qrcode.html            ← Página QR
│
├── style.css              ← CSS customizado (glass effects, tabs, cards)
│                            ⚠️ CRÍTICO — deve estar no ZIP portátil
├── favicon.svg
│
├── js/
│   ├── app-modular.js     ← Entry point principal, orquestra managers
│   ├── mobile-access.js   ← Lógica do totem
│   ├── cadastros/
│   │   ├── clientes.js    ← CRUD clientes (ClientesManager)
│   │   └── bicicletas.js  ← Bikes + foto (BicicletasManager)
│   ├── registros/
│   │   ├── registros-diarios.js ← Entrada/saída (RegistrosManager)
│   │   └── conexoes-qr.js       ← Solicitações QR/mobile
│   ├── configuracao/
│   │   └── configuracao.js      ← Ajustes, categorias, tema
│   ├── dados/
│   │   └── dados.js             ← Import/export, backups
│   ├── usuarios/
│   │   └── usuarios.js          ← Gerenciamento de usuários
│   ├── jogos/
│   │   └── jogos.js             ← 15 mini-jogos (~8170 linhas, 352KB)
│   ├── dono/
│   │   └── dashboard.js         ← Dashboard com gráficos CSS puros
│   └── shared/                  ← 21 módulos compartilhados
│       ├── auth.js              ← Autenticação frontend
│       ├── storage.js           ← Abstração de armazenamento
│       ├── utils.js
│       ├── config.js
│       ├── constants.js
│       ├── modals.js
│       ├── notifications.js
│       ├── hotkeys.js
│       ├── help-guide.js
│       ├── system-loader.js
│       ├── job-monitor.js
│       ├── platform.js          ← Detecta Web/Electron/Capacitor/PWA
│       ├── debug.js
│       ├── validator.js
│       ├── sanitizer.js
│       ├── logger.js
│       ├── audit-logger.js
│       ├── performance-config.js
│       ├── photo-handler.js
│       ├── file-storage.js
│       └── offline-storage.js
│
├── css/
│   ├── tailwind-compiled.css    ← CSS Tailwind compilado (78KB)
│   └── tailwind-input.css       ← Input para recompilação
│
├── libs/
│   ├── tailwind.min.js          ← Tailwind Play CDN (499KB, offline)
│   ├── lucide.js                ← Ícones SVG
│   └── xlsx.full.min.js         ← SheetJS para Excel
│
├── dados/                       ← Dados em runtime (não versionar)
│   ├── database/
│   │   ├── bicicletario.db      ← Banco SQLite principal
│   │   └── backups/
│   ├── auth/                    ← Chaves de criptografia
│   ├── imagens/                 ← Fotos de bicicletas
│   ├── navegador/               ← JSON legado
│   └── logs/
│
├── tailwind.config.js           ← Config Tailwind (scan html + js/**)
├── package.json                 ← Configs Node (devDep: tailwindcss@3)
│
└── Bicicletario_Portatil.zip   ← Pacote gerado por criar_pacote_portatil.py
```

---

## 5. COMO EXECUTAR

### No Replit (online)
- Workflow: **"Start application"** → `python server.py`
- URL: preview na porta 5000

### Versão Portátil (Windows local, sem instalação)
1. Extrair `Bicicletario_Portatil.zip` em pasta nova
2. Rodar `INICIAR.bat` (duplo clique)
3. Na primeira vez, o `.bat` baixa Python embeddable automaticamente
4. Aparece janela CMD com o IP local: `http://[IP]:5000/`
5. Outros computadores da rede acessam via esse IP no navegador

---

## 6. API REST — ENDPOINTS COMPLETOS

### Auth
| Método | Endpoint              | Descrição                    |
|--------|-----------------------|------------------------------|
| POST   | /api/auth/login       | Login (retorna user + role)  |

### Clientes
| Método | Endpoint              | Descrição                    |
|--------|-----------------------|------------------------------|
| GET    | /api/clients          | Lista todos os clientes      |
| POST   | /api/client           | Cria cliente                 |
| POST   | /api/clients          | Bulk insert clientes         |
| GET    | /api/client/:id       | Busca cliente por ID ou CPF  |
| DELETE | /api/client/:id       | Remove cliente               |
| POST   | /api/clear/clients    | Apaga todos os clientes      |
| POST   | /api/import/clients   | Import JSON clientes (job)   |

### Registros
| Método | Endpoint              | Descrição                    |
|--------|-----------------------|------------------------------|
| GET    | /api/registros        | Lista registros              |
| POST   | /api/registro         | Cria registro entrada/saída  |
| DELETE | /api/registro/:id     | Remove registro              |
| POST   | /api/clear/registros  | Apaga todos os registros     |
| POST   | /api/import/registros | Import JSON registros (job)  |

### Categorias
| Método | Endpoint              | Descrição                    |
|--------|-----------------------|------------------------------|
| GET    | /api/categorias       | Lista categorias             |
| POST   | /api/categorias       | Salva categorias             |
| POST   | /api/clear/categorias | Apaga todas as categorias    |

### Usuários
| Método | Endpoint                    | Descrição                 |
|--------|-----------------------------|---------------------------|
| GET    | /api/users                  | Lista usuários            |
| POST   | /api/users                  | Cria usuário              |
| DELETE | /api/users/:id              | Remove usuário            |
| POST   | /api/users/change-password  | Altera senha              |

### Backup / Dados
| Método | Endpoint                  | Descrição                    |
|--------|---------------------------|------------------------------|
| GET    | /api/backups              | Lista backups                |
| POST   | /api/backup               | Cria backup                  |
| POST   | /api/backup/restore       | Restaura backup              |
| POST   | /api/backup/upload        | Upload backup externo        |
| GET    | /api/backup/download/:id  | Download backup              |
| GET    | /api/backup/settings      | Config backup automático     |
| POST   | /api/backup/settings      | Salva config backup          |
| POST   | /api/import/backup        | Import backup completo (job) |

### Sistema / Misc
| Método | Endpoint              | Descrição                    |
|--------|-----------------------|------------------------------|
| GET    | /api/health           | Health check                 |
| GET    | /api/system-config    | Config global do sistema     |
| POST   | /api/system-config    | Salva config global          |
| GET    | /api/storage-mode     | Modo armazenamento ativo     |
| POST   | /api/storage-mode     | Troca modo storage           |
| POST   | /api/migrate          | Migra JSON → SQLite          |
| GET    | /api/audit            | Logs de auditoria            |
| POST   | /api/audit            | Registra evento auditoria    |
| GET    | /api/sync/status      | Status de sincronização      |
| POST   | /api/upload-image     | Upload foto bicicleta        |
| GET    | /api/events           | SSE — eventos tempo real     |
| GET    | /api/jobs             | Jobs em background           |
| GET    | /api/job/:id          | Status de job específico     |
| POST   | /api/notify-change    | Notifica mudança             |
| GET    | /api/changes          | Mudanças recentes (SSE)      |

### Mobile / QR / Totem
| Método | Endpoint                        | Descrição                    |
|--------|---------------------------------|------------------------------|
| GET    | /api/solicitacoes               | Lista solicitações mobile    |
| POST   | /api/solicitacoes               | Cria solicitação (totem)     |
| POST   | /api/solicitacoes/process       | Processa solicitação         |
| DELETE | /api/solicitacoes/:id           | Remove solicitação           |
| POST   | /api/mobile/identify            | Identifica cliente (QR)      |
| POST   | /api/mobile/register-client     | Cadastro via totem           |
| POST   | /api/mobile/bike/add            | Adiciona bike via totem      |

---

## 7. BANCO DE DADOS — ESQUEMA SQLite

**Tabelas principais:**

- `clientes` — id, nome, cpf, telefone, categoria, foto_url, criada_em, atualizada_em
- `bicicletas` — id, cliente_id, modelo, cor, numero_quadro, foto_url, criada_em, atualizada_em
- `registros` — id, cliente_id, tipo (entrada/saida), data, hora, observacao, usuario
- `categorias` — chave, valor (par key-value)
- `usuarios` — id, username, senha_hash, papel (dono/admin/funcionario), ativo
- `audit_log` — id, usuario, acao, detalhes, timestamp
- `configuracao` — chave, valor (par key-value para config sistema)
- `pending_sync` — fila de sincronização (legado)

> ⚠️ Colunas de bicicletas usam `criada_em`/`atualizada_em` (feminino) — padrão já estabelecido, não alterar.

---

## 8. CSS — COMO FUNCIONA (IMPORTANTE)

O sistema usa **duas camadas de CSS**:

### Camada 1: `style.css` (CSS customizado — CRÍTICO)
Contém todas as classes proprietárias:
- `.liquid-glass-item` / `.liquid-glass-item.active` — tabs de navegação (ativa = azul)
- `.theme-glass-panel` / `.theme-glass-header` — efeito glass/frosted nos painéis
- `.theme-glass-action-btn` — botões de ação
- `.dropdown-button` / `.dropdown-menu` — dropdowns custom
- Variáveis CSS: `--color-primary` (#2563eb), `--color-secondary`, `--theme-primary`
- Animações: fadeIn, slideUp, scaleIn
- Modo escuro: seletores `html.dark .classe`

### Camada 2: Tailwind CSS (utilitários)
Duas fontes:
- `libs/tailwind.min.js` (499KB) — Play CDN offline, gera utilit. dinamicamente via DOM scan
- `css/tailwind-compiled.css` (78KB) — Pré-compilado via CLI, garante classes estáticas

### Como recompilar o Tailwind
```bash
npm install -D tailwindcss@3
npx tailwindcss -i css/tailwind-input.css -o css/tailwind-compiled.css --minify
```

### Modo escuro
Controlado por classe `dark` no `<html>`. O script IIFE no `<head>` do `index.html` aplica o tema imediatamente (antes do CSS carregar) usando `localStorage.themePreference`.

---

## 9. VERSÃO PORTÁTIL — DETALHES

### Como gerar o ZIP
```bash
python3 criar_pacote_portatil.py
```
Gera `Bicicletario_Portatil.zip` (~0.9MB).

### Arquivos incluídos no ZIP
Definidos em `criar_pacote_portatil.py`:
- **Diretórios completos**: `js/`, `css/`, `libs/`
- **Arquivos raiz individuais**: `index.html`, `style.css` ⚠️, `login.html`, `dashboard.html`, `admin-qr.html`, `admin-mobile.html`, `mobile-access.html`, `qrcode.html`, `favicon.svg`, `server.py`, `db_manager.py`, `auth_manager.py`, `background_jobs.py`, `storage_api.py`, `offline_storage_api.py`, `log_exporter.py`, `qr_generator.py`, `jwt_manager.py`, `main_desktop.py`, `INICIAR.bat`
- **Pasta dados/**: Só os `.gitkeep` (estrutura vazia)
- **LEIA-ME.txt**: Instruções de uso

### Como o launcher funciona
1. `INICIAR.bat` verifica se `runtime/python.exe` existe
2. Se não: baixa Python 3.11.9 embeddable (~7MB), configura pip, instala `cryptography`
3. Roda `runtime\python.exe main_desktop.py`
4. `main_desktop.py` descobre porta livre (5000+), obtém IP local, abre navegador em `127.0.0.1:PORT`, exibe IP de rede no console
5. Importa e inicia `ThreadingHTTPServer` do `server.py`

### Cenário de uso na rede
- **Computador central** (mais forte): roda `INICIAR.bat`, servidor fica em `http://[IP]:5000/`
- **Computador do bicicletário**: abre browser em `http://[IP]:5000/` — sem instalar nada

---

## 10. HISTÓRICO DE MUDANÇAS (SESSÃO ATUAL)

### Bug 1 — Dropdown "Registros Diários" sumindo atrás do painel
**Problema**: `.dropdown-menu` com `position:absolute` ficava cortado pelo `overflow:hidden` e pelo `backdrop-filter` do `.theme-glass-panel` (que cria novo containing block).

**Solução** (`js/registros/registros-diarios.js`):
- `.dropdown-menu` → `position: fixed; z-index: 9999`
- JS calcula posição: `btnRect.bottom - panelRect.top + panelEl.scrollTop` compensando o `backdrop-filter`
- Listener de scroll fecha dropdowns abertos automaticamente

### Bug 2 — Versão portátil sem estilo visual
**Causa raiz**: `style.css` (32KB, CSS customizado completo) **nunca era incluído no ZIP**.

**Solução** (`criar_pacote_portatil.py`):
- Adicionado `'style.css'` na lista `INCLUDE_FILES`

**Consequências de não ter o `style.css`**:
- Abas sem destaque azul (`.liquid-glass-item.active` não existia)
- Painéis sem bordas e efeito glass (`.theme-glass-panel` não existia)
- Variáveis CSS não definidas (`--color-primary`, etc.)
- Os fundos escuros ainda funcionavam (Tailwind CDN resolvia)

### Melhoria — Tailwind CSS compilado
**Problema**: `css/tailwind-compiled.css` estava com 0 bytes (vazio).

**Solução**:
```bash
npm install -D tailwindcss@3
npx tailwindcss -i css/tailwind-compiled.css -o css/tailwind-compiled.css --minify
```
Agora tem 78KB com todas as classes Tailwind usadas no HTML e JS.

### Melhoria — Erros `WinError 10053` no console do servidor portátil
**Problema**: Windows mostrava `ConnectionAbortedError: [WinError 10053]` quando o browser fechava conexões normalmente.

**Solução** (`server.py`, classe `ThreadingHTTPServer`):
```python
def handle_error(self, request, client_address):
    import sys
    exc_type = sys.exc_info()[0]
    if exc_type in (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
        return
    exc_val = sys.exc_info()[1]
    if exc_val and hasattr(exc_val, 'winerror') and exc_val.winerror in (10053, 10054):
        return
    super().handle_error(request, client_address)
```

---

## 11. PENDÊNCIAS / ISSUES CONHECIDOS

### 🔴 Crítico
1. **Versão portátil — visual ainda pode estar errado** se o usuário estiver usando um ZIP gerado ANTES da correção do `style.css`. A solução é regenerar o ZIP com `python3 criar_pacote_portatil.py` e garantir que `style.css` aparece na lista do ZIP.

   **Como verificar se está correto:**
   ```bash
   python3 -c "
   import zipfile
   with zipfile.ZipFile('Bicicletario_Portatil.zip') as zf:
       print('style.css ok?', 'style.css' in zf.namelist())
   "
   ```

### 🟡 Médio
2. **Cache do browser no portátil**: Versões anteriores sem `style.css` podem ter cacheado o 404 do arquivo. O usuário deve usar F5 ou Ctrl+Shift+R após atualizar.

3. **`css/tailwind-input.css` incluído desnecessariamente no ZIP**: O arquivo de input do Tailwind (`@tailwind base; @tailwind components; @tailwind utilities;`) está sendo copiado para o ZIP mas não é necessário em produção. É inofensivo mas ocupa espaço desnecessário.

4. **Firewall Windows**: Na primeira vez que o servidor abre porta 5000, o Windows pode bloquear. O `.bat` informa o usuário mas não há confirmação automática.

### 🟢 Baixo
5. **Aviso do Tailwind CDN**: O console do browser mostra `cdn.tailwindcss.com should not be used in production`. É um warning do próprio script Tailwind e não afeta o funcionamento.

6. **bcrypt opcional**: Se `bcrypt` não estiver instalado (ambiente embeddable mínimo), o auth cai para SHA-256. Funciona mas é menos seguro.

---

## 12. DEPENDÊNCIAS PYTHON

`requirements.txt`:
```
cryptography    # Fernet/AES para criptografia de dados
bcrypt          # Hash seguro de senhas (opcional, fallback SHA-256)
argon2-cffi     # Hash Argon2 (opcional)
qrcode          # Geração de QR codes (opcional)
Pillow          # Imagens para QR (opcional, usado com qrcode)
PyJWT           # JWT tokens (opcional, fallback HMAC)
```

> O ambiente portátil instala apenas `cryptography` automaticamente. O restante é opcional.

---

## 13. COMPORTAMENTO DOS JOGOS

- **15 jogos** em `js/jogos/jogos.js` (~8170 linhas, ~352KB)
- **Carregamento lazy**: só baixa quando o usuário clica na aba "Jogos"
- **Categorias**: Ação (6), Palavras (4), Diversos (5)
- **Rankings**: top 100 por jogo em `localStorage['bicicletario_game_rankings']`
- **Achievements**: 7 conquistas salvas em localStorage
- **SpaceInvadersGame**: Reescrito completamente — estética neon, inimigos pentagon com olhos, jogador arrowhead verde, 5 ondas, boss na onda 5 com HP bar, power-ups, UFO especial
- **BrainTestGame**: 19 puzzles trick, 3 vidas, drag-and-drop, hints com tecla H

---

## 14. COMO FAZER BACKUP DO BANCO

### Via interface web
Aba "Dados" → seção "Backup" → "Criar Backup"

### Via linha de comando
```python
from db_manager import get_db_manager
db = get_db_manager()
db.create_backup(format='zip')  # ou 'json'
```

### Manual (copiar arquivo)
```
dados/database/bicicletario.db
```

---

## 15. SEGURANÇA E AUTENTICAÇÃO

- **Senhas**: bcrypt (custo 12) com fallback para SHA-256 + salt
- **Sessão**: Token JWT via `jwt_manager.py`, armazenado em `sessionStorage` no browser
- **Papéis**:
  - `dono` — acesso total, ver dashboard financeiro, gerenciar usuários
  - `admin` — tudo exceto dashboard do dono
  - `funcionario` — só clientes e registros
- **Auditoria**: Toda ação crítica registra em `audit_log` (SQLite)
- **Headers de segurança**: `X-Content-Type-Options`, `X-Frame-Options`, `X-XSS-Protection` em todas as respostas

---

## 16. AMBIENTE REPLIT

- **Workflow**: "Start application" → `python server.py`
- **Porta**: 5000 (bind em `0.0.0.0`)
- **Node.js**: v20.20.0 (para compilar Tailwind)
- **Python**: 3.11+ (ambiente Nix)
- **Pacotes Node**: `tailwindcss@3` em `devDependencies` (package.json)

---

## 17. CHECKLIST PARA PRÓXIMO DESENVOLVEDOR

Antes de entregar ao usuário final:

- [ ] Verificar `python3 -c "import zipfile; z=zipfile.ZipFile('Bicicletario_Portatil.zip'); print('style.css' in z.namelist())"` retorna `True`
- [ ] Testar portátil em máquina Windows limpa (sem Python instalado globalmente)
- [ ] Confirmar que Firewall do Windows permite porta 5000
- [ ] Confirmar que banco de dados **não** está incluído no ZIP (dados de produção separados)
- [ ] Testar login com CELO123/CELO123, admin/admin123, Funcionario/1234
- [ ] Verificar que entrada e saída de bicicleta funcionam
- [ ] Verificar que backup automático está configurado
- [ ] Testar acesso de segundo computador via IP de rede

---

## 18. COMANDOS ÚTEIS

```bash
# Gerar ZIP portátil
python3 criar_pacote_portatil.py

# Verificar conteúdo do ZIP
python3 -c "import zipfile; [print(n) for n in zipfile.ZipFile('Bicicletario_Portatil.zip').namelist()]"

# Recompilar CSS Tailwind
npx tailwindcss -i css/tailwind-input.css -o css/tailwind-compiled.css --minify

# Rodar servidor
python server.py

# Testar banco de dados
python3 -c "from db_manager import get_db_manager; db=get_db_manager(); print(db.get_all_clientes()[:2])"

# Ver usuários cadastrados
python3 -c "from auth_manager import get_auth_manager; a=get_auth_manager(); print(a.list_users())"
```
