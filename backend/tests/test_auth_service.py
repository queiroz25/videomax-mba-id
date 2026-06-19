from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock, patch

import jwt
import pytest
import pytest_asyncio

from backend.config import settings
from backend.models.password_reset_token import PasswordResetToken
from backend.models.user import User
from backend.services.auth import (
    EmailAlreadyRegisteredError,
    InvalidCredentialsError,
    InvalidResetTokenError,
    _decode_jwt,
    _encode_jwt,
    _hash_token,
    _verify_password,
    login_user,
    register_user,
    request_password_reset,
    reset_password,
)

pytestmark = pytest.mark.asyncio


async def test_register_success(db):
    token = await register_user("new@example.com", "ValidPass1", db)
    assert isinstance(token, str)
    payload = _decode_jwt(token)
    assert "sub" in payload

    from sqlalchemy import select

    result = await db.execute(select(User).where(User.email == "new@example.com"))
    user = result.scalar_one()
    assert user.password_hash != "ValidPass1"
    assert _verify_password("ValidPass1", user.password_hash)


async def test_register_duplicate_email(db):
    await register_user("dup@example.com", "ValidPass1", db)
    with pytest.raises(EmailAlreadyRegisteredError):
        await register_user("dup@example.com", "ValidPass1", db)


async def test_login_success(db):
    await register_user("login@example.com", "ValidPass1", db)
    token = await login_user("login@example.com", "ValidPass1", db)
    assert isinstance(token, str)
    payload = _decode_jwt(token)
    assert "sub" in payload


async def test_login_wrong_password(db):
    await register_user("wp@example.com", "ValidPass1", db)
    with pytest.raises(InvalidCredentialsError):
        await login_user("wp@example.com", "WrongPass1", db)


async def test_login_unknown_email(db):
    with pytest.raises(InvalidCredentialsError):
        await login_user("nobody@example.com", "ValidPass1", db)


async def test_jwt_encode_decode():
    import uuid

    uid = uuid.uuid4()
    token = _encode_jwt(uid)
    payload = _decode_jwt(token)
    assert payload["sub"] == str(uid)


async def test_jwt_expired():
    import uuid

    uid = uuid.uuid4()
    payload = {
        "sub": str(uid),
        "exp": datetime.now(timezone.utc) - timedelta(seconds=1),
    }
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)
    with pytest.raises(jwt.ExpiredSignatureError):
        _decode_jwt(token)


async def test_request_password_reset_known_email(db):
    await register_user("reset@example.com", "ValidPass1", db)
    with patch("backend.services.auth.send_reset_email") as mock_send:
        await request_password_reset("reset@example.com", db)
        mock_send.assert_called_once()

    from sqlalchemy import select

    result = await db.execute(select(PasswordResetToken))
    tokens = result.scalars().all()
    assert len(tokens) == 1


async def test_request_password_reset_unknown_email(db):
    with patch("backend.services.auth.send_reset_email") as mock_send:
        await request_password_reset("nobody@example.com", db)
        mock_send.assert_not_called()

    from sqlalchemy import select

    result = await db.execute(select(PasswordResetToken))
    tokens = result.scalars().all()
    assert len(tokens) == 0


async def test_reset_password_success(db):
    import os

    await register_user("rst@example.com", "ValidPass1", db)

    from sqlalchemy import select

    user_result = await db.execute(select(User).where(User.email == "rst@example.com"))
    user = user_result.scalar_one()

    plaintext = os.urandom(32).hex()
    token_record = PasswordResetToken(
        user_id=user.id,
        token_hash=_hash_token(plaintext),
        expires_at=datetime.now(timezone.utc) + timedelta(hours=1),
    )
    db.add(token_record)
    await db.commit()

    await reset_password(plaintext, "NewValidPass1", db)

    await db.refresh(user)
    assert user.password_hash != "$2b$"

    await db.refresh(token_record)
    assert token_record.used_at is not None


async def test_reset_password_expired_token(db):
    import os

    await register_user("exp@example.com", "ValidPass1", db)

    from sqlalchemy import select

    user_result = await db.execute(select(User).where(User.email == "exp@example.com"))
    user = user_result.scalar_one()

    plaintext = os.urandom(32).hex()
    token_record = PasswordResetToken(
        user_id=user.id,
        token_hash=_hash_token(plaintext),
        expires_at=datetime.now(timezone.utc) - timedelta(hours=1),
    )
    db.add(token_record)
    await db.commit()

    with pytest.raises(InvalidResetTokenError):
        await reset_password(plaintext, "NewValidPass1", db)


async def test_reset_password_used_token(db):
    import os

    await register_user("used@example.com", "ValidPass1", db)

    from sqlalchemy import select

    user_result = await db.execute(
        select(User).where(User.email == "used@example.com")
    )
    user = user_result.scalar_one()

    plaintext = os.urandom(32).hex()
    token_record = PasswordResetToken(
        user_id=user.id,
        token_hash=_hash_token(plaintext),
        expires_at=datetime.now(timezone.utc) + timedelta(hours=1),
        used_at=datetime.now(timezone.utc),
    )
    db.add(token_record)
    await db.commit()

    with pytest.raises(InvalidResetTokenError):
        await reset_password(plaintext, "NewValidPass1", db)
