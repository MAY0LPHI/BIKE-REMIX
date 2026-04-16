# Sistema de Gerenciamento de Bicicletário

## Overview
A comprehensive Bicycle Management System (Sistema de Gerenciamento de Bicicletário) designed for Shopping Boulevard V.V. Handles client registrations, bicycle tracking with photos, daily entry/exit logs, overnight stay controls ("pernoites"), and user role management (Owner, Admin, Employee).

## Tech Stack
- **Backend**: Python 3.11 using `http.server` (standard library) — no Flask needed for local/Replit mode
- **Database**: SQLite (stored at `dados/database/bicicletario.db`)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript (modular), Tailwind CSS, Lucide.js, SheetJS
- **Security**: bcrypt, cryptography (AES), argon2-cffi
- **Optional**: Flask (for cloud/alternative deployments)

## Project Structure
- `server.py` — Main web server (serves static files + REST API)
- `db_manager.py` — SQLite database manager
- `auth_manager.py` — Authentication and encryption
- `background_jobs.py` — Background job system
- `index.html` — Main application UI
- `login.html` — Login page
- `dashboard.html` — Dashboard page
- `js/` — Modular JavaScript (cadastros, registros, jogos, shared)
- `css/` — Tailwind CSS source and compiled output
- `libs/` — Vendor libraries (offline-capable)
- `dados/` — Runtime data (SQLite DB, backups, images, logs)

## Running the App
The app runs via `python server.py` on port 5000 using `0.0.0.0` as host.

## Default Credentials
- Admin: username `admin`, password `admin123`
- Owner: username `CELO123`, password `CELO123`

## Workflows
- **Start application**: `python server.py` → port 5000

## Dependencies
Install with: `pip install cryptography bcrypt argon2-cffi flask flask-cors`
