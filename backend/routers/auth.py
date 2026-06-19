from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database import get_db
from backend.schemas.auth import (
    ForgotPasswordRequest,
    LoginRequest,
    MessageResponse,
    RegisterRequest,
    ResetPasswordRequest,
)
from backend.services.auth import (
    EmailAlreadyRegisteredError,
    InvalidCredentialsError,
    InvalidResetTokenError,
    login_user,
    register_user,
    request_password_reset,
    reset_password,
)

router = APIRouter(prefix="/api/auth", tags=["auth"])

_COOKIE_OPTS = dict(
    key="session",
    httponly=True,
    samesite="lax",
    path="/",
    max_age=60 * 60 * 24 * 7,
)


@router.post("/register", response_model=MessageResponse, status_code=201)
async def register(
    body: RegisterRequest, response: Response, db: AsyncSession = Depends(get_db)
):
    try:
        token = await register_user(body.email, body.password, db)
    except EmailAlreadyRegisteredError:
        raise HTTPException(
            status_code=409,
            detail={"code": "AUTH001", "message": "This email is already in use."},
        )
    response.set_cookie(**_COOKIE_OPTS, value=token)
    return {"message": "Account created successfully"}


@router.post("/login", response_model=MessageResponse)
async def login(
    body: LoginRequest, response: Response, db: AsyncSession = Depends(get_db)
):
    try:
        token = await login_user(body.email, body.password, db)
    except InvalidCredentialsError:
        raise HTTPException(
            status_code=401,
            detail={"code": "AUTH003", "message": "Incorrect email or password."},
        )
    response.set_cookie(**_COOKIE_OPTS, value=token)
    return {"message": "Logged in successfully"}


@router.post("/logout", response_model=MessageResponse)
async def logout(response: Response):
    response.delete_cookie(key="session", path="/")
    return {"message": "Logged out successfully"}


@router.post("/forgot-password", response_model=MessageResponse)
async def forgot_password(
    body: ForgotPasswordRequest, db: AsyncSession = Depends(get_db)
):
    await request_password_reset(body.email, db)
    return {"message": "If this email is registered, a reset link has been sent."}


@router.post("/reset-password", response_model=MessageResponse)
async def reset_password_endpoint(
    body: ResetPasswordRequest, db: AsyncSession = Depends(get_db)
):
    try:
        await reset_password(body.token, body.new_password, db)
    except InvalidResetTokenError:
        raise HTTPException(
            status_code=400,
            detail={
                "code": "AUTH004",
                "message": "This link has expired. Request a new password reset.",
            },
        )
    return {"message": "Password reset successfully"}
