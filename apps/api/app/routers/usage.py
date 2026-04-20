from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from ..db import get_session
from ..models import UsageEvent, User
from ..schemas import UsageSummaryOut
from ..security import get_current_user

router = APIRouter()


@router.get("/summary", response_model=UsageSummaryOut)
def summary(
    days: int = 30,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> UsageSummaryOut:
    end = datetime.now(UTC)
    start = end - timedelta(days=days)
    rows = session.exec(
        select(UsageEvent).where(
            UsageEvent.organization_id == user.organization_id,
            UsageEvent.created_at >= start,
        )
    ).all()
    notes = sum(1 for r in rows if r.kind == "note.generated")
    minutes = sum(r.quantity for r in rows if r.kind == "minute.processed")
    api = sum(1 for r in rows if r.kind == "api.call")
    return UsageSummaryOut(
        period_start=start,
        period_end=end,
        notes_generated=notes,
        minutes_processed=minutes,
        api_calls=api,
    )
