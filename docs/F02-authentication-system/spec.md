# F02 — Authentication System

## 1. Technical Overview

**What:** F02 implements the complete authentication system: scaffolding of the Python/FastAPI backend (app factory, SQLAlchemy async engine, Alembic migrations, pydantic-settings config) and five API endpoints (register, login, logout, forgot-password, reset-password). On the Next.js frontend, it adds four auth pages, a `lib/api.ts` fetch wrapper, an expanded `proxy.ts` that protects all authenticated routes, and a `next.config.ts` rewrite that proxies all `/api/*` calls to the FastAPI server so the `session` cookie is set on the Next.js origin.

**Why:** F02 is the Foundation Feature of the project. It establishes the shared backend infrastructure — FastAPI app factory, database connection, JWT cookie convention, and the `get_current_user` dependency — that every subsequent feature inherits. Authentication is required before any private data (videos, categories, tags) can be stored or served.

**Scope:**

Included:
- `backend/` directory with FastAPI app, SQLAlchemy async models, Alembic setup, auth router, auth service, email service, pydantic-settings config, and `get_current_user` dependency
- `users` and `password_reset_tokens` database tables with indexes and migration
- Five endpoints: `POST /api/auth/register`, `POST /api/auth/login`, `POST /api/auth/logout`, `POST /api/auth/forgot-password`, `POST /api/auth/reset-password`
- Next.js pages: `/register`, `/login`, `/forgot-password`, `/reset-password` using route group `(auth)`
- `next.config.ts` rewrite: `/api/:path*` → `http://localhost:8000/api/:path*`
- `proxy.ts` expansion: protects `/library`, `/upload`, `/video`, `/categories`, `/tags` (and sub-paths) — unauthenticated → `/login`; redirects authenticated users from auth routes → `/library`
- `lib/api.ts` typed fetch wrapper

Excluded:
- JWT signature verification inside `proxy.ts` — the cookie presence check is sufficient for edge routing; the backend validates the token on every protected API call
- `/library` and all other authenticated page implementations (subsequent features)
- OAuth / third-party providers (out of scope per PRD)

---

## 2. Architecture Impact

```mermaid
graph TD
    Browser -->|"GET /library (no cookie)"| Proxy["proxy.ts (edge)"]
    Proxy -->|"redirect"| LoginPage["app/(auth)/login/page.tsx"]
    Browser -->|"GET /login (cookie present)"| Proxy
    Proxy -->|"redirect"| Library["/library (F07)"]
    Browser -->|"POST /api/auth/login"| NextRewrites["next.config.ts rewrites"]
    NextRewrites -->|"http://localhost:8000/api/auth/login"| FastAPI["FastAPI main.py"]
    FastAPI --> AuthRouter["routers/auth.py"]
    AuthRouter --> AuthService["services/auth.py"]
    AuthService --> UserModel["models/user.py"]
    AuthService --> ResetModel["models/password_reset_token.py"]
    AuthService --> EmailSvc["services/email.py (smtplib)"]
    AuthService --> DB[(PostgreSQL)]
    AuthRouter -->|"Set-Cookie: session=JWT"| Browser
```

---

## 3. Technical Decisions

| Decision | Chosen Approach | Alternative Considered | Trade-off |
|----------|----------------|----------------------|-----------|
| Backend framework | FastAPI + Pydantic v2 | Flask | Async nativo, validação declarativa, OpenAPI automático. Mais boilerplate que Flask para rotas simples. |
| ORM + migrations | SQLAlchemy 2.x async + asyncpg + Alembic | Tortoise ORM | Ecossistema maduro, SQL familiar, histórico de migrações. Requer configuração do engine async e `asyncpg` como driver. |
| JWT library | PyJWT | python-jose | Ativamente mantido, API simples. python-jose é comum em tutoriais FastAPI mas tem manutenção inconsistente. |
| Password hashing | passlib[bcrypt] | Argon2 | bcrypt é padrão, suportado amplamente; passlib provê interface limpa. Argon2 é mais forte mas adiciona dependência desnecessária para um projeto de prática. |
| Cookie forwarding | `next.config.ts` rewrites `/api/*` → FastAPI | CORS direto do browser | Mantém o cookie `session` na origem do Next.js para que `proxy.ts` possa lê-lo; elimina restrições de cookie cross-origin no desenvolvimento. |
| Reset token storage | SHA-256 do token plaintext no banco | Token plaintext | Protege contra vazamento via dump de banco; o plaintext só existe no link do email e no browser do usuário. |

---

## 4. Component Overview

**Frontend:**

| File Path | New/Modified | Purpose | Key Responsibilities |
|-----------|--------------|---------|---------------------|
| `next.config.ts` | Modified | Proxy de API | Adiciona `rewrites()` mapeando `/api/:path*` → `http://localhost:8000/api/:path*` |
| `proxy.ts` | Modified | Auth guard expandido | Expande `matcher`; redireciona não-autenticados de rotas protegidas → `/login`; redireciona autenticados de rotas de auth → `/library` |
| `lib/api.ts` | New | Fetch wrapper tipado | Função `apiFetch` com `credentials: "include"` em todas as requisições; lança `ApiError` tipado com `code` e `message` em respostas não-2xx |
| `app/(auth)/layout.tsx` | New | Layout das páginas de auth | Coluna centralizada com link "Video Max" → `/` |
| `app/(auth)/register/page.tsx` | New | Página de registro | Server Component; renderiza `RegisterForm`; define metadata de título |
| `app/(auth)/register/RegisterForm.tsx` | New | Formulário de registro (Client Component) | Campos email + senha; chama `POST /api/auth/register`; exibe erros por campo; redireciona para `/library` no sucesso |
| `app/(auth)/register/register.module.css` | New | Estilos do registro | Layout do formulário, estados de erro, botão de submit |
| `app/(auth)/login/page.tsx` | New | Página de login | Server Component; renderiza `LoginForm`; define metadata de título |
| `app/(auth)/login/LoginForm.tsx` | New | Formulário de login (Client Component) | Campos email + senha; link "Forgot password?" → `/forgot-password`; chama `POST /api/auth/login`; redireciona para `/library` no sucesso |
| `app/(auth)/login/login.module.css` | New | Estilos do login | Layout do formulário, estados de erro |
| `app/(auth)/forgot-password/page.tsx` | New | Página de esqueceu senha | Server Component; renderiza `ForgotPasswordForm` |
| `app/(auth)/forgot-password/ForgotPasswordForm.tsx` | New | Formulário de recuperação (Client Component) | Campo de email; chama `POST /api/auth/forgot-password`; exibe mensagem genérica de sucesso independente do resultado |
| `app/(auth)/forgot-password/forgot-password.module.css` | New | Estilos esqueceu senha | Layout do formulário |
| `app/(auth)/reset-password/page.tsx` | New | Página de redefinição | Server Component; lê `token` de `searchParams`; passa para `ResetPasswordForm` |
| `app/(auth)/reset-password/ResetPasswordForm.tsx` | New | Formulário de reset (Client Component) | Campo nova senha; chama `POST /api/auth/reset-password` com token + new_password; redireciona para `/login` com mensagem de sucesso |
| `app/(auth)/reset-password/reset-password.module.css` | New | Estilos reset senha | Layout do formulário |

**Backend:**

| File Path | New/Modified | Purpose | Key Responsibilities |
|-----------|--------------|---------|---------------------|
| `backend/main.py` | New | FastAPI app factory | Cria instância `FastAPI`; configura CORS (`allow_origins=["http://localhost:3000"]`, `allow_credentials=True`); monta auth router em `/api/auth` |
| `backend/config.py` | New | Settings | Lê via `pydantic-settings`: `DATABASE_URL`, `JWT_SECRET`, `JWT_ALGORITHM` (HS256), `JWT_EXPIRE_DAYS` (7), `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `EMAIL_FROM`, `FRONTEND_URL` |
| `backend/database.py` | New | Engine + sessão async | Cria engine assíncrono com `asyncpg`; exporta `AsyncSession` factory, `Base` declarativa e dependência `get_db` |
| `backend/dependencies.py` | New | Dependências FastAPI | `get_current_user(request, db)`: lê cookie `session`, valida JWT com PyJWT, busca usuário no banco; levanta HTTP 401 se inválido ou ausente |
| `backend/models/user.py` | New | ORM User | Mapeia tabela `users`: `id`, `email`, `password_hash`, `created_at` |
| `backend/models/password_reset_token.py` | New | ORM PasswordResetToken | Mapeia tabela `password_reset_tokens`: `id`, `user_id`, `token_hash`, `expires_at`, `used_at`, `created_at` |
| `backend/schemas/auth.py` | New | Pydantic schemas | `RegisterRequest`, `LoginRequest`, `ForgotPasswordRequest`, `ResetPasswordRequest`, `MessageResponse` com todas as validações do spec |
| `backend/routers/auth.py` | New | Router HTTP de auth | Define os cinco endpoints; delega para `AuthService`; seta/limpa cookie `session` via `response.set_cookie` e `response.delete_cookie` |
| `backend/services/auth.py` | New | Lógica de negócio de auth | `register_user`, `login_user`, `request_password_reset`, `reset_password`; encode/decode JWT com PyJWT; bcrypt com passlib; SHA-256 para tokens de reset |
| `backend/services/email.py` | New | Envio de email SMTP | `send_reset_email(to, reset_link)` via `smtplib.SMTP`; compõe email em texto plano; usa credenciais SMTP das settings |
| `backend/alembic.ini` | New | Configuração Alembic | Aponta para `backend/alembic/`; lê `DATABASE_URL` do ambiente |
| `backend/alembic/env.py` | New | Env Alembic async | Importa `Base.metadata`; usa engine async para `run_migrations_online` |
| `backend/alembic/versions/001_create_auth_tables.py` | New | Migração inicial | Cria `users` e `password_reset_tokens` com indexes conforme Data Model |
| `backend/requirements.txt` | New | Dependências Python | `fastapi`, `uvicorn[standard]`, `sqlalchemy[asyncio]`, `asyncpg`, `alembic`, `pydantic[email]`, `pydantic-settings`, `PyJWT`, `passlib[bcrypt]`, `python-dotenv` |
| `backend/.env.example` | New | Template de variáveis | Documenta todas as variáveis de ambiente necessárias |

**Database:**

| Migration File | Tables Affected | Operation | Notes |
|----------------|-----------------|-----------|-------|
| `001_create_auth_tables.py` | `users`, `password_reset_tokens` | CREATE | Schema inicial de auth com extension `pgcrypto` para `gen_random_uuid()` |

---

## 5. API Contracts

### POST /api/auth/register
**Authentication:** None

**Request:**

| Field | Type | Required | Validation | Description |
|-------|------|----------|------------|-------------|
| `email` | `string` | Yes | Formato RFC 5321, max 255 chars | Email do usuário |
| `password` | `string` | Yes | Min 8 chars, ≥1 maiúscula, ≥1 minúscula, ≥1 dígito | Senha |

**Request Example:**
```json
{
  "email": "user@example.com",
  "password": "MyPassword1"
}
```

**Response (201):** Seta cookie `session` (HttpOnly, SameSite=lax, Path=/, Max-Age=604800)

| Field | Type | Description |
|-------|------|-------------|
| `message` | `string` | "Account created successfully" |

**Response Example:**
```json
{ "message": "Account created successfully" }
```

**Error Codes:**

| Code | HTTP Status | Mensagem ao usuário |
|------|-------------|---------------------|
| `AUTH001` | 409 | "This email is already in use." |
| — | 422 | "Enter a valid email address." / "Password must be at least 8 characters and include uppercase, lowercase, and a number." |

---

### POST /api/auth/login
**Authentication:** None

**Request:**

| Field | Type | Required | Validation | Description |
|-------|------|----------|------------|-------------|
| `email` | `string` | Yes | non-empty | Email do usuário |
| `password` | `string` | Yes | non-empty | Senha |

**Request Example:**
```json
{
  "email": "user@example.com",
  "password": "MyPassword1"
}
```

**Response (200):** Seta cookie `session`

| Field | Type | Description |
|-------|------|-------------|
| `message` | `string` | "Logged in successfully" |

**Response Example:**
```json
{ "message": "Logged in successfully" }
```

**Error Codes:**

| Code | HTTP Status | Mensagem ao usuário |
|------|-------------|---------------------|
| `AUTH003` | 401 | "Incorrect email or password." |

---

### POST /api/auth/logout
**Authentication:** Cookie `session` (opcional — limpa o cookie independente)

**Request:** Body vazio

**Response (200):** Limpa cookie `session` (Max-Age=0)

**Response Example:**
```json
{ "message": "Logged out successfully" }
```

---

### POST /api/auth/forgot-password
**Authentication:** None

**Request:**

| Field | Type | Required | Validation | Description |
|-------|------|----------|------------|-------------|
| `email` | `string` | Yes | formato válido | Email registrado |

**Request Example:**
```json
{ "email": "user@example.com" }
```

**Response (200):** Sempre 200 independente de o email existir (evita enumeração de usuários)

**Response Example:**
```json
{ "message": "If this email is registered, a reset link has been sent." }
```

---

### POST /api/auth/reset-password
**Authentication:** None

**Request:**

| Field | Type | Required | Validation | Description |
|-------|------|----------|------------|-------------|
| `token` | `string` | Yes | non-empty | Token plaintext do link do email |
| `new_password` | `string` | Yes | Min 8 chars, ≥1 maiúscula, ≥1 minúscula, ≥1 dígito | Nova senha |

**Request Example:**
```json
{
  "token": "aB3xY9...64chars",
  "new_password": "NewPassword1"
}
```

**Response (200):**

**Response Example:**
```json
{ "message": "Password reset successfully" }
```

**Error Codes:**

| Code | HTTP Status | Mensagem ao usuário |
|------|-------------|---------------------|
| `AUTH004` | 400 | "This link has expired. Request a new password reset." |
| — | 422 | "Password must be at least 8 characters and include uppercase, lowercase, and a number." |

**Formato de erro para erros de negócio (401, 409, 400):**
```json
{
  "detail": {
    "code": "AUTH003",
    "message": "Incorrect email or password."
  }
}
```

---

## 6. Data Model

**Table: `users`**

| Column | Type | Nullable | Default | Description |
|--------|------|----------|---------|-------------|
| `id` | `uuid` | No | `gen_random_uuid()` | Primary key |
| `email` | `varchar(255)` | No | — | Email único do usuário |
| `password_hash` | `varchar(255)` | No | — | Hash bcrypt da senha |
| `created_at` | `timestamptz` | No | `NOW()` | Timestamp de criação da conta |

**Indexes:**

| Index Name | Columns | Type | Purpose |
|------------|---------|------|---------|
| `pk_users` | `id` | PRIMARY KEY | — |
| `uq_users_email` | `email` | UNIQUE btree | Unicidade de email e lookup no login |

---

**Table: `password_reset_tokens`**

| Column | Type | Nullable | Default | Description |
|--------|------|----------|---------|-------------|
| `id` | `uuid` | No | `gen_random_uuid()` | Primary key |
| `user_id` | `uuid` | No | — | FK → `users.id` ON DELETE CASCADE |
| `token_hash` | `varchar(64)` | No | — | SHA-256 hex digest do token plaintext |
| `expires_at` | `timestamptz` | No | — | `NOW() + 1 hour` no momento da criação |
| `used_at` | `timestamptz` | Yes | `NULL` | Preenchido ao consumir o token; NULL = não usado |
| `created_at` | `timestamptz` | No | `NOW()` | Timestamp de criação |

**Indexes:**

| Index Name | Columns | Type | Purpose |
|------------|---------|------|---------|
| `pk_password_reset_tokens` | `id` | PRIMARY KEY | — |
| `uq_password_reset_tokens_token_hash` | `token_hash` | UNIQUE btree | Lookup do token por hash |
| `ix_password_reset_tokens_user_id` | `user_id` | btree | Listagem de tokens por usuário |

**Constraints:**

| Constraint | Type | Definition | Purpose |
|------------|------|------------|---------|
| `fk_prt_user_id` | FOREIGN KEY | `user_id REFERENCES users(id) ON DELETE CASCADE` | Remove tokens ao deletar o usuário |

**Migration:**
```sql
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE UNIQUE INDEX uq_users_email ON users(email);

CREATE TABLE password_reset_tokens (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token_hash VARCHAR(64) NOT NULL,
    expires_at TIMESTAMPTZ NOT NULL,
    used_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE UNIQUE INDEX uq_password_reset_tokens_token_hash ON password_reset_tokens(token_hash);
CREATE INDEX ix_password_reset_tokens_user_id ON password_reset_tokens(user_id);
```

---

## 7. Testing Strategy

**Test Files:**

| Test File | Test Type | Target | Coverage Goal |
|-----------|-----------|--------|---------------|
| `backend/tests/test_auth_service.py` | Unit | `services/auth.py` | 90% |
| `backend/tests/test_auth_router.py` | Integration | `routers/auth.py` + DB | 85% |
| `app/(auth)/register/RegisterForm.test.tsx` | Unit (component) | `RegisterForm` | 85% |
| `app/(auth)/login/LoginForm.test.tsx` | Unit (component) | `LoginForm` | 85% |
| `proxy.test.ts` | Unit | `proxy.ts` expandido | 90% |

---

**Test Functions — `backend/tests/test_auth_service.py`:**

| Test Function | Description | Assertions |
|---------------|-------------|------------|
| `test_register_success` | Email + senha válidos | Retorna JWT; registro no banco com hash bcrypt (não o texto puro) |
| `test_register_duplicate_email` | Mesmo email duas vezes | Levanta `EmailAlreadyRegisteredError` |
| `test_login_success` | Credenciais corretas | Retorna string JWT válido |
| `test_login_wrong_password` | Email correto, senha errada | Levanta `InvalidCredentialsError` |
| `test_login_unknown_email` | Email inexistente | Levanta `InvalidCredentialsError` (mesmo erro, sem enumeração) |
| `test_jwt_encode_decode` | Encode + decode de JWT | `sub` decodificado igual ao UUID original |
| `test_jwt_expired` | JWT com `exp` no passado | Levanta `ExpiredSignatureError` do PyJWT |
| `test_request_password_reset_known_email` | Email conhecido | Row do token no banco; `send_reset_email` chamado uma vez |
| `test_request_password_reset_unknown_email` | Email desconhecido | Sem row no banco; `send_reset_email` não chamado; nenhum erro levantado |
| `test_reset_password_success` | Token válido + nova senha | `used_at` preenchido; `password_hash` do usuário atualizado |
| `test_reset_password_expired_token` | Token com `expires_at` no passado | Levanta `InvalidResetTokenError` |
| `test_reset_password_used_token` | Token com `used_at` preenchido | Levanta `InvalidResetTokenError` |

---

**Test Functions — `backend/tests/test_auth_router.py`:**

| Test Function | Description | Assertions |
|---------------|-------------|------------|
| `test_register_returns_201_and_cookie` | Payload válido | Status 201; header `Set-Cookie` com `session=` presente |
| `test_register_duplicate_email_returns_409` | Email duplicado | Status 409; body com `code: "AUTH001"` |
| `test_login_returns_200_and_cookie` | Credenciais corretas | Status 200; `Set-Cookie: session=` presente |
| `test_login_wrong_credentials_returns_401` | Senha errada | Status 401; body com `code: "AUTH003"` |
| `test_logout_clears_cookie` | POST /logout | Status 200; `Set-Cookie: session=; Max-Age=0` |
| `test_forgot_password_always_200` | Email qualquer | Status 200 para email conhecido e desconhecido |
| `test_reset_password_success` | Token válido | Status 200; `used_at` definido no banco |
| `test_reset_password_invalid_token` | Token inválido/expirado | Status 400; body com `code: "AUTH004"` |

---

**Test Functions — `app/(auth)/register/RegisterForm.test.tsx`:**

| Test Function | Description | Assertions |
|---------------|-------------|------------|
| `renders_email_and_password_fields` | Renderiza o formulário | Inputs de email e senha presentes |
| `shows_error_on_duplicate_email` | API retorna 409 | Mensagem "This email is already in use." visível |
| `shows_error_on_invalid_password` | API retorna 422 | Mensagem de requisitos de senha visível |
| `redirects_to_library_on_success` | API retorna 201 | `router.push` chamado com `/library` |

---

**Test Functions — `app/(auth)/login/LoginForm.test.tsx`:**

| Test Function | Description | Assertions |
|---------------|-------------|------------|
| `renders_email_password_and_forgot_link` | Renderiza o formulário | Inputs e link "Forgot password?" presentes |
| `shows_error_on_wrong_credentials` | API retorna 401 | Mensagem "Incorrect email or password." visível |
| `redirects_to_library_on_success` | API retorna 200 | `router.push` chamado com `/library` |

---

**Test Functions — `proxy.test.ts` (adições aos testes existentes):**

| Test Function | Description | Assertions |
|---------------|-------------|------------|
| `redirects_unauthenticated_to_login_on_library` | Sem cookie, request para `/library` | Resposta redireciona para `/login` |
| `redirects_authenticated_away_from_login_page` | Cookie presente, request para `/login` | Resposta redireciona para `/library` |
| `passes_through_unauthenticated_on_login_page` | Sem cookie, request para `/login` | Sem redirect (passa direto) |
| `passes_through_unauthenticated_on_register_page` | Sem cookie, request para `/register` | Sem redirect (passa direto) |

---

## Assumptions

- O nome do cookie `session` está estabelecido pelo `proxy.ts` do F01 e é o nome acordado para toda a plataforma.
- O link de reset de senha tem o formato: `${FRONTEND_URL}/reset-password?token=${plaintextToken}`.
- O `proxy.ts` valida apenas a **presença** do cookie `session` — não verifica a assinatura JWT. Um JWT expirado resultará em 401 da API do backend; o frontend trata redirecionando para `/login`.
- O `get_current_user` exportado de `backend/dependencies.py` será reutilizado por todas as features subsequentes (F03, F05, F06, F07, F08) sem modificação.
- CORS em produção: a URL de origem do frontend é adicionada via variável de ambiente `FRONTEND_URL`; o backend aceita múltiplas origens se necessário.
- O Alembic usa modo "online" com o engine async (padrão para projetos SQLAlchemy async).
