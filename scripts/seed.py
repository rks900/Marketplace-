"""Seed the database with a demo org + user for local development.

Usage (from inside the api container):
    docker compose exec api python ../../scripts/seed.py
"""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "apps" / "api"))

from sqlmodel import Session, select

from app.db import engine  # type: ignore
from app.models import Organization, User  # type: ignore
from app.security import hash_password  # type: ignore


def main() -> None:
    with Session(engine) as s:
        org = s.exec(select(Organization).where(Organization.slug == "demo-clinic")).first()
        if not org:
            org = Organization(
                name="Demo Clinic",
                slug="demo-clinic",
                plan="pro",
                trial_ends_at=datetime.now(timezone.utc) + timedelta(days=30),
            )
            s.add(org)
            s.flush()

        if not s.exec(select(User).where(User.email == "demo@clariscribe.app")).first():
            s.add(
                User(
                    email="demo@clariscribe.app",
                    hashed_password=hash_password("demodemo"),
                    full_name="Demo Doctor",
                    role="owner",
                    organization_id=org.id,
                    is_verified=True,
                    referral_code="demo123",
                )
            )
        s.commit()
        print("Seeded demo@clariscribe.app / demodemo")


if __name__ == "__main__":
    main()
