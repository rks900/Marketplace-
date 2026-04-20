from fastapi import APIRouter, Depends
from pydantic import BaseModel

from .._worker_client import enqueue
from ..models import User
from ..security import get_current_user

router = APIRouter()


class OnboardingStep(BaseModel):
    specialty: str | None = None
    team_size: int | None = None
    goals: list[str] | None = None


@router.post("/profile")
def submit_profile(step: OnboardingStep, user: User = Depends(get_current_user)) -> dict:
    # Kick off personalized setup: sample notes, drip campaign, etc.
    try:
        enqueue("app.tasks.onboarding.personalize_account", user.id, step.model_dump())
    except Exception:
        pass
    return {"ok": True, "next": "invite_team"}


@router.post("/complete")
def mark_complete(user: User = Depends(get_current_user)) -> dict:
    try:
        enqueue("app.tasks.onboarding.send_activation_nudge", user.id)
    except Exception:
        pass
    return {"ok": True}
