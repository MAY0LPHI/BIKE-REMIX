# Bicicletário — Documentação Completa do Projeto
> Atualizado em Abril/2026. Este documento serve como handoff completo para qualquer IA ou desenvolvedor continuar o projeto.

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
│       ├── modals.js            ← CustomDropdown class + utilitários de modal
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
- `.theme-glass-input` — inputs dentro dos modais/formulários
- `.dropdown-button` / `.dropdown-menu` — dropdowns custom (JS-driven)
- `.audit-native-select` / `.audit-select-wrapper` — select nativo estilizado (filtro de auditoria)
- Variáveis CSS: `--color-primary` (#2563eb), `--color-secondary`, `--theme-primary`
- Animações: fadeIn, slideUp, scaleIn, slideDown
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

## 9. SISTEMA DE DROPDOWNS — COMO FUNCIONA

O projeto usa **dois sistemas de dropdown**, usados em contextos diferentes:

### CustomDropdown (JS-driven) — `js/shared/modals.js`
Usado nos modais de edição/cadastro e em filtros de categoria.

```js
const dd = new CustomDropdown(containerEl, options, onChange);
// options: [{ value, label, icon? }]
// onChange: function(value, label)
```

**Como funciona internamente:**
- Cria `.dropdown-button` + `.dropdown-menu` dentro do container
- `.dropdown-menu` usa `position: fixed` + `z-index: 9999` para não ser cortado por `overflow:hidden` do painel pai
- JS calcula `top/left` via `getBoundingClientRect()` no momento da abertura
- `closeIfClickedOutside` no `document` fecha ao clicar fora (listener de bubbling)
- Exposto em `window.CustomDropdown` para uso em módulos ES

**Regras de z-index:**
- `.dropdown-menu` = `z-index: 9999` (global)
- Modais = `z-index: 10000+`
- Para dropdowns DENTRO de modais: `z-index: 10020+` (ver CSS do modal de edição)

### Select Nativo Estilizado — Filtro de Auditoria
Usado no filtro "Usuário" da aba Auditoria (`index.html`).

**Por que select nativo?** O custom dropdown JS nessa posição específica apresentava problema de não abrir (possível conflito de listeners com o `setupEventListeners` do módulo de usuários). A solução mais confiável foi usar `<select>` nativo com `appearance: none` estilizado via CSS.

```html
<div class="audit-select-wrapper">
    <select id="audit-user-filter" class="audit-native-select">
        <option value="todos">Todos os usuários</option>
    </select>
    <svg class="audit-select-arrow">...</svg>
</div>
```

Classes CSS:
- `.audit-select-wrapper` — container `position: relative`
- `.audit-native-select` — `appearance: none`, borda arredondada, dark mode
- `.audit-select-arrow` — ícone SVG posicionado com `position: absolute; pointer-events: none`

**O select é populado por JS** em `usuarios.js → initAuditReport()`:
```js
userFilter.innerHTML = '<option value="todos">Todos os usuários</option>' +
    users.map(u => `<option value="${u.id}">${u.nome} (@${u.username})</option>`).join('');
```

---

## 10. VERSÃO PORTÁTIL — DETALHES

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

## 11. HISTÓRICO DE MUDANÇAS

### v6.1.0 — Performance e robustez
- Otimizações de startup e cache de módulos JS
- Melhorias no processo de import de planilhas (multi-sheet, mapeamento flexível de colunas)
- Suporte a dados de bicicletas em múltiplos formatos de arquivo
- Import em lotes para evitar timeout em bases grandes
- Monitoramento de jobs em tempo real com polling SSE

### v6.1.1 — Otimização de Performance, Novos Jogos e Melhorias
- Melhorias de performance geral no carregamento
- Novos jogos adicionados
- Diversas melhorias de UX

### v6.1.2 — Ajustes de configuração, documentação e segurança
- Ajustes de configuração do sistema
- Documentação atualizada
- Melhorias de segurança

### v6.2.0 — Melhorias de UX: Dropdowns, Modais e Seleção de Bicicletas

#### Bug 1 — Dropdown "Registros Diários" sumindo atrás do painel
**Problema**: `.dropdown-menu` com `position:absolute` ficava cortado pelo `overflow:hidden` e pelo `backdrop-filter` do `.theme-glass-panel` (que cria novo containing block).

**Solução** (`js/registros/registros-diarios.js`):
- `.dropdown-menu` → `position: fixed; z-index: 9999`
- JS calcula posição: `btnRect.bottom - panelRect.top + panelEl.scrollTop` compensando o `backdrop-filter`
- Listener de scroll fecha dropdowns abertos automaticamente

#### Bug 2 — Versão portátil sem estilo visual
**Causa raiz**: `style.css` (32KB, CSS customizado completo) **nunca era incluído no ZIP**.

**Solução** (`criar_pacote_portatil.py`):
- Adicionado `'style.css'` na lista `INCLUDE_FILES`

**Consequências de não ter o `style.css`**:
- Abas sem destaque azul (`.liquid-glass-item.active` não existia)
- Painéis sem bordas e efeito glass (`.theme-glass-panel` não existia)
- Variáveis CSS não definidas (`--color-primary`, etc.)
- Os fundos escuros ainda funcionavam (Tailwind CDN resolvia)

#### Bug 3 — Modais bloqueando interface / sumindo atrás de outros elementos
**Problema**: Modal de edição de registro ficava atrás do painel glass, e após fechar o modal o sistema ficava não-responsivo.

**Solução** (`js/shared/modals.js`, `style.css`):
- Z-index do overlay do modal elevado para `z-index: 10000`
- Dropdowns DENTRO do modal de edição de registro recebem `z-index: 10020`
- CSS específico para `#edit-registro-modal` garante que fica acima do backdrop
- Correção do `pointer-events: none` no overlay após fechar

#### Melhoria — Seleção visual de bicicletas no modal de registro
**Antes**: Dropdown simples mostrando apenas nome/cor da bike.

**Depois** (`js/registros/registros-diarios.js`, `js/shared/modals.js`):
- Selector visual com cards de bicicleta (foto em miniatura ou ícone fallback)
- Exibe: modelo, cor, número de quadro
- Destaque da bike selecionada com borda azul
- Troca de cliente no modal atualiza automaticamente a lista de bikes disponíveis
- Pesquisa inteligente de cliente com dropdown de sugestões em tempo real

#### Melhoria — Busca de cliente no modal de edição de registro
**Antes**: Campo `<select>` simples com todos os clientes.

**Depois** (`js/registros/registros-diarios.js`):
- Campo de texto com busca em tempo real
- Dropdown de sugestões com nome + CPF formatado
- Ao selecionar cliente, a lista de bikes é filtrada automaticamente
- Visual alinhado com o padrão glass do sistema

#### Melhoria — Consistência visual dos dropdowns
Todos os dropdowns custom do sistema (`CustomDropdown`) padronizados:
- Mesma largura do campo de origem (calculada via `getBoundingClientRect`)
- Borda arredondada `0.5rem`
- Hover e seleção com `--color-primary`
- Dark mode consistente em todos

#### Melhoria — Tailwind CSS compilado
**Problema**: `css/tailwind-compiled.css` estava com 0 bytes (vazio).

**Solução**:
```bash
npm install -D tailwindcss@3
npx tailwindcss -i css/tailwind-compiled.css -o css/tailwind-compiled.css --minify
```
Agora tem 78KB com todas as classes Tailwind usadas no HTML e JS.

#### Melhoria — Erros `WinError 10053` no console do servidor portátil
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

#### Fix — Filtro "Usuário" na aba Auditoria não abria
**Problema**: O dropdown customizado JS (`CustomDropdown`) nessa posição específica não abria ao clicar. Múltiplas tentativas de correção (flag `_dropdownBound`, delegação de eventos, diagnóstico via `console.log`) não foram conclusivas em debug remoto.

**Solução definitiva** (`index.html`, `style.css`, `js/usuarios/usuarios.js`):
- Substituído `CustomDropdown` por `<select>` nativo com `appearance: none`
- Novo CSS: `.audit-native-select` + `.audit-select-wrapper` (visual idêntico aos outros inputs)
- Código morto removido: método `_initAuditUserDropdown`, atualização do menu no `initAuditReport`, referências ao wrapper em `clearAuditFilters`
- Evento `change` nativo já é ouvido pelo `setupEventListeners` de `usuarios.js` — zero adaptação necessária

#### Cache Busting — Service Worker
**Estratégia**: Service Worker usa `Cache First`. Ao alterar arquivos JS, a versão do cache deve ser incrementada para forçar revalidação:
- `sw.js`: incrementar `CACHE_NAME = 'bicicletario-cache-vN'`
- `index.html`: incrementar `?v=N` nos `<script>` e `<link>` críticos
- Import dinâmico em `app-modular.js`: incrementar `?v=N` no import de módulos lazy

---

## 12. PENDÊNCIAS / ISSUES CONHECIDOS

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

5. **Outros CustomDropdown não auditados**: Após substituir o filtro de Auditoria por select nativo, os demais `CustomDropdown` do sistema (categoria em configurações, bikes nos modais) não foram individualmente verificados em todos os cenários de múltiplas visitas à aba. Podem apresentar o mesmo problema de listeners empilhados.

### 🟢 Baixo
6. **Aviso do Tailwind CDN**: O console do browser mostra `cdn.tailwindcss.com should not be used in production`. É um warning do próprio script Tailwind e não afeta o funcionamento.

7. **bcrypt opcional**: Se `bcrypt` não estiver instalado (ambiente embeddable mínimo), o auth cai para SHA-256. Funciona mas é menos seguro.

---

## 13. DEPENDÊNCIAS PYTHON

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

## 14. COMPORTAMENTO DOS JOGOS

- **15 jogos** em `js/jogos/jogos.js` (~8170 linhas, ~352KB)
- **Carregamento lazy**: só baixa quando o usuário clica na aba "Jogos"
- **Categorias**: Ação (6), Palavras (4), Diversos (5)
- **Rankings**: top 100 por jogo em `localStorage['bicicletario_game_rankings']`
- **Achievements**: 7 conquistas salvas em localStorage
- **SpaceInvadersGame**: Reescrito completamente — estética neon, inimigos pentagon com olhos, jogador arrowhead verde, 5 ondas, boss na onda 5 com HP bar, power-ups, UFO especial
- **BrainTestGame**: 19 puzzles trick, 3 vidas, drag-and-drop, hints com tecla H

---

## 15. COMO FAZER BACKUP DO BANCO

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

## 16. SEGURANÇA E AUTENTICAÇÃO

- **Senhas**: bcrypt (custo 12) com fallback para SHA-256 + salt
- **Sessão**: Token JWT via `jwt_manager.py`, armazenado em `sessionStorage` no browser
- **Papéis**:
  - `dono` — acesso total, ver dashboard financeiro, gerenciar usuários
  - `admin` — tudo exceto dashboard do dono
  - `funcionario` — só clientes e registros
- **Auditoria**: Toda ação crítica registra em `audit_log` (SQLite)
- **Headers de segurança**: `X-Content-Type-Options`, `X-Frame-Options`, `X-XSS-Protection` em todas as respostas

---

## 17. AMBIENTE REPLIT

- **Workflow**: "Start application" → `python server.py`
- **Porta**: 5000 (bind em `0.0.0.0`)
- **Node.js**: v20.20.0 (para compilar Tailwind)
- **Python**: 3.11+ (ambiente Nix)
- **Pacotes Node**: `tailwindcss@3` em `devDependencies` (package.json)
- **Service Worker**: `sw.js` — cache v17 (atualizar ao mudar arquivos JS críticos)
- **Integração GitHub**: via `GITHUB_TOKEN` (secret Replit), remote `https://github.com/MAY0LPHI/BICICLET`

---

## 18. CHECKLIST PARA PRÓXIMO DESENVOLVEDOR

Antes de entregar ao usuário final:

- [ ] Verificar `python3 -c "import zipfile; z=zipfile.ZipFile('Bicicletario_Portatil.zip'); print('style.css' in z.namelist())"` retorna `True`
- [ ] Testar portátil em máquina Windows limpa (sem Python instalado globalmente)
- [ ] Confirmar que Firewall do Windows permite porta 5000
- [ ] Confirmar que banco de dados **não** está incluído no ZIP (dados de produção separados)
- [ ] Testar login com CELO123/CELO123, admin/admin123, Funcionario/1234
- [ ] Verificar que entrada e saída de bicicleta funcionam
- [ ] Verificar que o filtro "Usuário" na aba Auditoria (select nativo) popula corretamente os usuários
- [ ] Verificar que backup automático está configurado
- [ ] Testar acesso de segundo computador via IP de rede
- [ ] Ao modificar JS: incrementar `CACHE_NAME` no `sw.js` e `?v=N` nos `<script>` do `index.html`

---

## 19. COMANDOS ÚTEIS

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

# Verificar sincronização com GitHub
git rev-list --left-right --count origin/main...HEAD
# Saída esperada: "0 0" (em sincronia)

# Push para GitHub (usar GITHUB_TOKEN)
git remote set-url origin https://${GITHUB_TOKEN}@github.com/MAY0LPHI/BICICLET.git
git push origin main
git remote set-url origin https://github.com/MAY0LPHI/BICICLET.git
```
