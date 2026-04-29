from datetime import datetime

from sqlmodel import JSON, Column, Field, SQLModel


class Organization(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    slug: str = Field(unique=True, index=True)
    stripe_customer_id: str | None = None
    plan: str = Field(default="free")
    trial_ends_at: datetime | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str | None = None
    full_name: str | None = None
    role: str = Field(default="member")  # owner | admin | member
    organization_id: int | None = Field(default=None, foreign_key="organization.id")
    is_active: bool = True
    is_verified: bool = False
    referral_code: str | None = Field(default=None, unique=True)
    referred_by_id: int | None = Field(default=None, foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Subscription(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    organization_id: int = Field(foreign_key="organization.id")
    stripe_subscription_id: str | None = None
    status: str = Field(default="trialing")  # trialing|active|past_due|canceled
    plan: str
    current_period_end: datetime | None = None
    cancel_at_period_end: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)


class UsageEvent(SQLModel, table=True):
    __tablename__ = "usage_event"
    id: int | None = Field(default=None, primary_key=True)
    organization_id: int = Field(foreign_key="organization.id", index=True)
    user_id: int | None = Field(default=None, foreign_key="user.id")
    kind: str  # note.generated | minute.processed | api.call
    quantity: float = 1
    metadata_json: dict | None = Field(default=None, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)


class Note(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    organization_id: int = Field(foreign_key="organization.id", index=True)
    user_id: int = Field(foreign_key="user.id")
    patient_ref: str | None = None
    transcript: str
    soap_subjective: str | None = None
    soap_objective: str | None = None
    soap_assessment: str | None = None
    soap_plan: str | None = None
    status: str = Field(default="pending")  # pending|processing|done|failed
    duration_seconds: float | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)


class EmailLog(SQLModel, table=True):
    __tablename__ = "email_log"
    id: int | None = Field(default=None, primary_key=True)
    user_id: int | None = Field(default=None, foreign_key="user.id")
    template: str
    status: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
