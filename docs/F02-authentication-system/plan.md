# Implementation Plan: F02 — Authentication System

**Prerequisites:**
- Python 3.12+
- PostgreSQL 16 rodando localmente (ou container Docker)
- Variáveis de ambiente configuradas conforme `backend/.env.example`: `DATABASE_URL`, `JWT_SECRET`, `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `EMAIL_FROM`, `FRONTEND_URL`
- Virtual environment Python: `python -m venv backend/.venv`

---

### Stage 1: Backend Scaffolding

**1. Estrutura e dependências do backend** - Criar o diretório `backend/` com `requirements.txt`, `.env.example` e instruções de ambiente virtual. Instalar todas as dependências conforme a lista no spec: FastAPI, Uvicorn, SQLAlchemy async, asyncpg, Alembic, PyJWT, passlib[bcrypt], pydantic-settings e pydantic[email].

**2. Settings e camada de banco de dados** - Criar `backend/config.py` com pydantic-settings para carregar as variáveis de ambiente, e `backend/database.py` com o engine assíncrono SQLAlchemy, a factory `AsyncSession`, a `Base` declarativa e a dependência `get_db` para injeção via FastAPI. Ver spec seção 4 para lista completa de variáveis.

**3. ORM models** - Definir os models `User` e `PasswordResetToken` em `backend/models/` mapeando as tabelas `users` e `password_reset_tokens` conforme o Data Model do spec (seção 6).

**4. Migrações Alembic** - Inicializar Alembic em `backend/`, configurar `env.py` para usar o engine async e importar `Base.metadata`, então gerar a migração inicial `001_create_auth_tables.py` que cria ambas as tabelas, os indexes e a extension `pgcrypto`. Executar `alembic upgrade head` para aplicar.

---

### Stage 2: Auth Backend

**5. Pydantic schemas** - Criar `backend/schemas/auth.py` com os cinco schemas de request/response: `RegisterRequest`, `LoginRequest`, `ForgotPasswordRequest`, `ResetPasswordRequest` e `MessageResponse`, incluindo todas as validações de campo especificadas no spec (seção 5).

**6. Auth service** - Implementar `backend/services/auth.py` com as funções de negócio: `register_user`, `login_user`, `request_password_reset` e `reset_password`. Incluir encode/decode JWT com PyJWT, hashing de senha com passlib bcrypt, e SHA-256 para tokens de reset conforme descrito na seção 3 do spec.

**7. Email service** - Implementar `backend/services/email.py` com a função `send_reset_email(to, reset_link)` usando `smtplib.SMTP`. A função compõe email em texto plano com o link de reset e usa as credenciais SMTP das settings.

**8. Auth router e app factory** - Criar `backend/routers/auth.py` com os cinco endpoints conforme os API Contracts do spec (seção 5), delegando ao auth service e gerenciando o cookie `session` via `response.set_cookie` e `response.delete_cookie`. Criar `backend/main.py` com a instância FastAPI, CORS middleware configurado para `http://localhost:3000` com credenciais, e o auth router montado em `/api/auth`.

**9. Dependência get_current_user** - Criar `backend/dependencies.py` exportando `get_current_user`: lê o cookie `session`, valida o JWT com PyJWT, busca o usuário no banco e levanta HTTP 401 se inválido ou ausente. Esta dependência será reutilizada por todas as features subsequentes.

---

### Stage 3: Frontend Integration

**10. Proxy de API no Next.js** - Atualizar `next.config.ts` adicionando a função `rewrites()` que mapeia todas as requisições `/api/:path*` para `http://localhost:8000/api/:path*`. Isso garante que o cookie `session` seja definido na origem do Next.js e legível pelo `proxy.ts`.

**11. Fetch wrapper** - Criar `lib/api.ts` com a função `apiFetch` tipada que adiciona `credentials: "include"` em todas as requisições e lança `ApiError` tipado (com `code` e `message`) em respostas não-2xx. Esta função será usada por todos os forms de auth e pelas features subsequentes.

**12. Páginas de auth** - Construir os quatro Client Components de formulário (`RegisterForm.tsx`, `LoginForm.tsx`, `ForgotPasswordForm.tsx`, `ResetPasswordForm.tsx`) com seus respectivos page wrappers, layout compartilhado `app/(auth)/layout.tsx` e CSS Modules conforme listado na seção 4 do spec. Cada form chama o endpoint correspondente via `apiFetch` e trata sucesso/erro conforme os Error Codes do spec.

**13. Expansão do proxy.ts** - Atualizar `proxy.ts` expandindo o `matcher` para cobrir rotas protegidas (`/library`, `/upload`, `/video`, `/categories`, `/tags` e sub-paths) e rotas de auth (`/register`, `/login`, `/forgot-password`, `/reset-password`). A lógica expandida deve: redirecionar não-autenticados em rotas protegidas → `/login`; redirecionar autenticados em rotas de auth → `/library`; manter o redirect existente de `/` com sessão → `/library`.
