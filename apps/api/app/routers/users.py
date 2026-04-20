from fastapi import APIRouter, Depends
from sqlmodel import Session

from ..db import get_session
from ..models import Organization, User
from ..schemas import OrgOut, UserOut
from ..security import get_current_user

router = APIRouter()


@router.get("/me", response_model=UserOut)
def get_me(user: User = Depends(get_current_user)) -> UserOut:
    return UserOut(
        id=user.id,
        email=user.email,
        full_name=user.full_name,
        role=user.role,
        organization_id=user.organization_id,
        is_verified=user.is_verified,
        referral_code=user.referral_code,
    )


@router.get("/me/organization", response_model=OrgOut)
def get_my_org(
    user: User = Depends(get_current_user), session: Session = Depends(get_session)
) -> OrgOut:
    org = session.get(Organization, user.organization_id)
    return OrgOut(
        id=org.id, name=org.name, slug=org.slug, plan=org.plan, trial_ends_at=org.trial_ends_at
    )
