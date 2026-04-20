import secrets
from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from ..config import settings
from ..db import get_session
from ..models import Organization, User
from ..schemas import LoginIn, SignupIn, TokenOut, UserOut
from ..security import (
    create_token,
    decode_token,
    get_current_user,
    hash_password,
    verify_password,
)

router = APIRouter()


def _slugify(s: str) -> str:
    return "".join(c.lower() if c.isalnum() else "-" for c in s).strip("-")[:48] or "org"


def _tokens(user_id: int) -> TokenOut:
    return TokenOut(
        access_token=create_token(str(user_id), settings.jwt_access_ttl_min, "access"),
        refresh_token=create_token(
            str(user_id), settings.jwt_refresh_ttl_days * 24 * 60, "refresh"
        ),
    )


@router.post("/signup", response_model=TokenOut)
def signup(payload: SignupIn, session: Session = Depends(get_session)) -> TokenOut:
    existing = session.exec(select(User).where(User.email == payload.email)).first()
    if existing:
        raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")

    org_name = payload.org_name or f"{payload.email.split('@')[0]}'s clinic"
    slug = f"{_slugify(org_name)}-{secrets.token_hex(3)}"
    org = Organization(
        name=org_name,
        slug=slug,
        plan="free",
        trial_ends_at=datetime.now(UTC) + timedelta(days=14),
    )
    session.add(org)
    session.flush()

    referred_by = None
    if payload.referral_code:
        referrer = session.exec(
            select(User).where(User.referral_code == payload.referral_code)
        ).first()
        if referrer:
            referred_by = referrer.id

    user = User(
        email=payload.email,
        hashed_password=hash_password(payload.password),
        full_name=payload.full_name,
        role="owner",
        organization_id=org.id,
        referral_code=secrets.token_urlsafe(8),
        referred_by_id=referred_by,
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    # Enqueue onboarding jobs (welcome email, setup tasks)
    try:
        from .._worker_client import enqueue

        enqueue("app.tasks.onboarding.send_welcome_email", user.id)
    except Exception:
        pass

    return _tokens(user.id)


@router.post("/login", response_model=TokenOut)
def login(payload: LoginIn, session: Session = Depends(get_session)) -> TokenOut:
    user = session.exec(select(User).where(User.email == payload.email)).first()
    if not user or not user.hashed_password or not verify_password(
        payload.password, user.hashed_password
    ):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid credentials")
    return _tokens(user.id)


@router.post("/refresh", response_model=TokenOut)
def refresh(refresh_token: str) -> TokenOut:
    payload = decode_token(refresh_token)
    if payload.get("type") != "refresh":
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token type")
    return _tokens(int(payload["sub"]))


@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)) -> UserOut:
    return UserOut(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        role=user.role,
        organization_id=user.organization_id,
        is_verified=user.is_verified,
        referral_code=user.referral_code,
    )
