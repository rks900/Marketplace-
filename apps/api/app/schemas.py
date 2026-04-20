from datetime import datetime

from pydantic import BaseModel, EmailStr


class SignupIn(BaseModel):
    email: EmailStr
    password: str
    full_name: str | None = None
    org_name: str | None = None
    referral_code: str | None = None


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class TokenOut(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: str | None
    role: str
    organization_id: int | None
    is_verified: bool
    referral_code: str | None


class OrgOut(BaseModel):
    id: int
    name: str
    slug: str
    plan: str
    trial_ends_at: datetime | None


class CheckoutIn(BaseModel):
    plan: str  # pro | enterprise
    success_url: str
    cancel_url: str


class NoteCreateIn(BaseModel):
    transcript: str
    patient_ref: str | None = None
    duration_seconds: float | None = None


class NoteOut(BaseModel):
    id: int
    patient_ref: str | None
    status: str
    soap_subjective: str | None
    soap_objective: str | None
    soap_assessment: str | None
    soap_plan: str | None
    created_at: datetime


class UsageSummaryOut(BaseModel):
    period_start: datetime
    period_end: datetime
    notes_generated: int
    minutes_processed: float
    api_calls: int
