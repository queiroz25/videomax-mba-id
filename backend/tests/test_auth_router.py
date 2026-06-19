from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from backend.database import Base, get_db
from backend.main import app
from backend.models.password_reset_token import PasswordResetToken
from backend.models.user import User
from backend.services.auth import _hash_token, register_user

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

pytestmark = pytest.mark.asyncio


@pytest_asyncio.fixture
async def client():
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    factory = async_sessionmaker(engine, expire_on_commit=False)

    async def override_get_db():
        async with factory() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac, factory

    app.dependency_overrides.clear()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


async def test_register_returns_201_and_cookie(client):
    ac, _ = client
    resp = await ac.post(
        "/api/auth/register",
        json={"email": "new@example.com", "password": "ValidPass1"},
    )
    assert resp.status_code == 201
    assert "session" in resp.cookies


async def test_register_duplicate_email_returns_409(client):
    ac, _ = client
    payload = {"email": "dup@example.com", "password": "ValidPass1"}
    await ac.post("/api/auth/register", json=payload)
    resp = await ac.post("/api/auth/register", json=payload)
    assert resp.status_code == 409
    assert resp.json()["detail"]["code"] == "AUTH001"


async def test_login_returns_200_and_cookie(client):
    ac, factory = client
    async with factory() as db:
        await register_user("login@example.com", "ValidPass1", db)
    resp = await ac.post(
        "/api/auth/login",
        json={"email": "login@example.com", "password": "ValidPass1"},
    )
    assert resp.status_code == 200
    assert "session" in resp.cookies


async def test_login_wrong_credentials_returns_401(client):
    ac, factory = client
    async with factory() as db:
        await register_user("wrong@example.com", "ValidPass1", db)
    resp = await ac.post(
        "/api/auth/login",
        json={"email": "wrong@example.com", "password": "BadPass999"},
    )
    assert resp.status_code == 401
    assert resp.json()["detail"]["code"] == "AUTH003"


async def test_logout_clears_cookie(client):
    ac, _ = client
    resp = await ac.post("/api/auth/logout")
    assert resp.status_code == 200
    set_cookie = resp.headers.get("set-cookie", "")
    assert "session" in set_cookie
    assert "max-age=0" in set_cookie.lower()


async def test_forgot_password_always_200(client):
    ac, factory = client
    async with factory() as db:
        await register_user("known@example.com", "ValidPass1", db)

    with patch("backend.services.auth.send_reset_email"):
        resp_known = await ac.post(
            "/api/auth/forgot-password", json={"email": "known@example.com"}
        )
        resp_unknown = await ac.post(
            "/api/auth/forgot-password", json={"email": "nobody@example.com"}
        )

    assert resp_known.status_code == 200
    assert resp_unknown.status_code == 200


async def test_reset_password_success(client):
    import os

    ac, factory = client
    async with factory() as db:
        await register_user("rst@example.com", "ValidPass1", db)
        from sqlalchemy import select

        result = await db.execute(select(User).where(User.email == "rst@example.com"))
        user = result.scalar_one()
        plaintext = os.urandom(32).hex()
        record = PasswordResetToken(
            user_id=user.id,
            token_hash=_hash_token(plaintext),
            expires_at=datetime.now(timezone.utc) + timedelta(hours=1),
        )
        db.add(record)
        await db.commit()

    resp = await ac.post(
        "/api/auth/reset-password",
        json={"token": plaintext, "new_password": "NewValidPass1"},
    )
    assert resp.status_code == 200

    async with factory() as db:
        from sqlalchemy import select

        result = await db.execute(
            select(PasswordResetToken).where(
                PasswordResetToken.token_hash == _hash_token(plaintext)
            )
        )
        rec = result.scalar_one()
        assert rec.used_at is not None


async def test_reset_password_invalid_token(client):
    ac, _ = client
    resp = await ac.post(
        "/api/auth/reset-password",
        json={"token": "invalidtoken", "new_password": "NewValidPass1"},
    )
    assert resp.status_code == 400
    assert resp.json()["detail"]["code"] == "AUTH004"
