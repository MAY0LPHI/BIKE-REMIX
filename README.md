# 🚲 Bicicletário — Shopping Boulevard V.V.

**Sistema completo de gerenciamento de estacionamento de bicicletas** | Versão 6.2.0

[![Versão](https://img.shields.io/badge/versão-6.2.0-blue)](https://github.com/MAY0LPHI/BICICLET)
[![Python](https://img.shields.io/badge/Python-3.11%2B-yellow)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Docs](https://img.shields.io/badge/docs-PT--BR-orange)](DOCUMENTACAO.md)

---

## 📋 Sobre o Projeto

Sistema web profissional desenvolvido para o **Bicicletário do Shopping Boulevard V.V.** Roda como servidor Python local e é acessado pelo navegador — sem instalação de app, funciona em qualquer computador da rede.

---

## ✨ Funcionalidades

| Módulo | Descrição |
|--------|-----------|
| 👤 **Clientes** | Cadastro completo com validação de CPF, foto e categorização |
| 🚲 **Bicicletas** | Múltiplas bikes por cliente com foto, modelo, cor e número de quadro |
| 📋 **Registros** | Entrada e saída diária com histórico, pernoite e observações |
| 👥 **Usuários** | Perfis hierárquicos — Dono, Admin e Funcionário |
| 🔍 **Auditoria** | Rastreamento completo de ações com filtros por data e usuário |
| 📊 **Dashboard** | Gráficos e estatísticas exclusivos para o Dono |
| 💾 **Backup** | Backup automático e manual em ZIP/JSON, restauração com um clique |
| 📥 **Import/Export** | Excel, CSV e JSON com detecção automática de colunas |
| 🎮 **Jogos** | 15 mini-jogos com ranking e conquistas para clientes aguardando |
| 📱 **Totem** | Autoatendimento mobile — clientes se identificam pelo celular via QR |
| 🌙 **Dark Mode** | Tema claro/escuro com persistência em localStorage |
| 📶 **Offline** | Service Worker PWA — funciona sem internet |

---

## 🚀 Como Executar

### No Replit
O workflow **"Start application"** já está configurado. Clique em **Run** e acesse pelo preview na porta 5000.

### Versão Portátil (Windows — sem instalação)
1. Gere o pacote portátil:
   ```bash
   python3 criar_pacote_portatil.py
   ```
2. Extraia `Bicicletario_Portatil.zip` em qualquer pasta
3. Execute `INICIAR.bat` (duplo clique)
   - Na primeira execução, baixa Python automaticamente (~7MB)
4. Acesse `http://localhost:5000` ou compartilhe o IP da rede com outros computadores

### Via terminal
```bash
python server.py
# Acesse: http://localhost:5000
```

---

## 🔑 Credenciais Padrão

| Usuário | Senha | Papel |
|---------|-------|-------|
| `CELO123` | `CELO123` | Dono do Sistema |
| `admin` | `admin123` | Administrador |
| `Funcionario` | `1234` | Funcionário |

> Criadas automaticamente no primeiro boot se não existirem.

---

## 🏗️ Arquitetura

```
Navegador  ──HTTP/REST──▶  server.py (Python, porta 5000)
                               ├── db_manager.py    (SQLite)
                               ├── auth_manager.py  (bcrypt / SHA-256)
                               ├── background_jobs.py (import assíncrono)
                               ├── jwt_manager.py   (tokens mobile)
                               └── qr_generator.py  (QR totem)
```

**Frontend:** HTML + CSS (glass design) + JavaScript ES Modules (sem framework)  
**Backend:** Python `http.server` puro (sem Flask em produção)  
**Banco:** SQLite em `dados/database/bicicletario.db`

---

## 📁 Estrutura de Arquivos

```
/
├── server.py                  # Servidor principal
├── db_manager.py              # Banco SQLite
├── auth_manager.py            # Autenticação
├── index.html                 # Painel admin (6 abas)
├── style.css                  # CSS customizado (glass, dark mode)
├── sw.js                      # Service Worker (PWA/offline)
├── js/
│   ├── app-modular.js         # Entry point — orquestra todos os módulos
│   ├── cadastros/             # Clientes e bicicletas
│   ├── registros/             # Entrada/saída diária
│   ├── usuarios/              # Gerenciamento de usuários e auditoria
│   ├── configuracao/          # Ajustes, categorias, tema
│   ├── dados/                 # Import/export e backups
│   ├── jogos/                 # 15 mini-jogos
│   ├── dono/                  # Dashboard exclusivo do dono
│   └── shared/                # 21 módulos compartilhados (auth, storage, modals...)
├── css/
│   └── tailwind-compiled.css  # Tailwind pré-compilado (78KB)
├── libs/
│   ├── tailwind.min.js        # Tailwind CDN offline (499KB)
│   ├── lucide.js              # Ícones SVG
│   └── xlsx.full.min.js       # SheetJS (export Excel)
├── dados/                     # Dados em runtime (não versionado)
│   ├── database/bicicletario.db
│   ├── auth/
│   └── imagens/
├── DOCUMENTACAO.md            # Documentação técnica completa (handoff)
├── criar_pacote_portatil.py   # Gera o ZIP portátil para Windows
└── INICIAR.bat                # Launcher Windows sem instalação
```

---

## 📦 Dependências

**Python** (instalação automática no modo portátil):
```
cryptography   # Criptografia de dados (obrigatório)
bcrypt         # Hash seguro de senhas (opcional — fallback SHA-256)
qrcode         # QR code para totem (opcional)
Pillow         # Imagens para QR (opcional)
PyJWT          # Tokens JWT mobile (opcional)
```

**Node.js** (só para recompilar o Tailwind CSS):
```bash
npm install -D tailwindcss@3
npx tailwindcss -i css/tailwind-input.css -o css/tailwind-compiled.css --minify
```

---

## 🔒 Segurança

- Senhas com **bcrypt** (custo 12) ou SHA-256 + salt como fallback
- Sessões via **JWT** armazenadas em `sessionStorage`
- **Auditoria** de todas as ações críticas no banco SQLite
- Headers de segurança em todas as respostas HTTP

---

## 📅 Histórico de Versões

| Versão | Data | Destaques |
|--------|------|-----------|
| **v6.2.0** | Abr/2026 | Seleção visual de bicicletas, busca de cliente com autocomplete, correção de dropdowns em modais, filtro de auditoria com select nativo, documentação completa |
| **v6.1.2** | Abr/2026 | Ajustes de configuração, documentação e segurança |
| **v6.1.1** | Abr/2026 | Otimização de performance, novos jogos e melhorias |
| **v6.1.0** | Mar/2026 | Desempenho e robustez |
| **v6.0.x** | Mar/2026 | Versão 6.0 — atualização completa (partes 1–4) |
| **v5.x** | Jan–Fev/2026 | Correções, reorganização, upload de arquivos, modo online |
| **v3.x** | Jan/2026 | Módulo de jogos, clean code, documentação PT-BR |
| **v3.0** | Jan/2026 | SQLite, autenticação offline, sincronização automática |

---

## 📖 Documentação Técnica

Consulte o arquivo **[DOCUMENTACAO.md](DOCUMENTACAO.md)** para:
- Arquitetura detalhada e esquema do banco de dados
- API REST completa (todos os endpoints)
- Como funciona o sistema de dropdowns e CSS
- Histórico completo de bugs e melhorias
- Checklist para próximo desenvolvedor
- Comandos úteis de manutenção

---

**Desenvolvido para o Bicicletário do Shopping Boulevard V.V.**
