import httpx
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from ..config import settings
from ..db import get_session
from ..models import Note, UsageEvent, User
from ..schemas import NoteCreateIn, NoteOut
from ..security import get_current_user

router = APIRouter()


def _plan_quota(plan: str) -> int:
    return {"free": 10, "pro": 1000, "enterprise": 100000}.get(plan, 10)


@router.post("", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
async def create_note(
    payload: NoteCreateIn,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> NoteOut:
    from ..models import Organization

    org = session.get(Organization, user.organization_id)
    used_count = len(
        session.exec(
            select(UsageEvent).where(
                UsageEvent.organization_id == user.organization_id,
                UsageEvent.kind == "note.generated",
            )
        ).all()
    )
    if used_count >= _plan_quota(org.plan if org else "free"):
        raise HTTPException(status.HTTP_402_PAYMENT_REQUIRED, "Plan quota exceeded — upgrade to continue")

    note = Note(
        organization_id=user.organization_id,
        user_id=user.id,
        patient_ref=payload.patient_ref,
        transcript=payload.transcript,
        duration_seconds=payload.duration_seconds,
        status="processing",
    )
    session.add(note)
    session.commit()
    session.refresh(note)

    # Synchronous call to AI service for MVP; worker handles long-running via Celery otherwise
    try:
        async with httpx.AsyncClient(timeout=120) as client:
            resp = await client.post(
                f"{settings.ai_url}/v1/soap",
                json={"transcript": payload.transcript},
            )
            resp.raise_for_status()
            data = resp.json()
        note.soap_subjective = data.get("subjective")
        note.soap_objective = data.get("objective")
        note.soap_assessment = data.get("assessment")
        note.soap_plan = data.get("plan")
        note.status = "done"
    except Exception:
        note.status = "failed"

    session.add(note)
    session.add(
        UsageEvent(
            organization_id=user.organization_id,
            user_id=user.id,
            kind="note.generated",
            quantity=1,
            metadata_json={"note_id": note.id},
        )
    )
    if payload.duration_seconds:
        session.add(
            UsageEvent(
                organization_id=user.organization_id,
                user_id=user.id,
                kind="minute.processed",
                quantity=payload.duration_seconds / 60.0,
            )
        )
    session.commit()
    session.refresh(note)
    return NoteOut(**note.model_dump())


@router.get("", response_model=list[NoteOut])
def list_notes(
    limit: int = 50,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> list[NoteOut]:
    rows = session.exec(
        select(Note)
        .where(Note.organization_id == user.organization_id)
        .order_by(Note.created_at.desc())
        .limit(limit)
    ).all()
    return [NoteOut(**n.model_dump()) for n in rows]


@router.get("/{note_id}", response_model=NoteOut)
def get_note(
    note_id: int,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> NoteOut:
    note = session.get(Note, note_id)
    if not note or note.organization_id != user.organization_id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Note not found")
    return NoteOut(**note.model_dump())
