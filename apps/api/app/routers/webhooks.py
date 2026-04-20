import stripe
from fastapi import APIRouter, Depends, Header, HTTPException, Request, status
from sqlmodel import Session, select

from ..config import settings
from ..db import get_session
from ..models import Organization, Subscription

router = APIRouter()


@router.post("/stripe")
async def stripe_webhook(
    request: Request,
    stripe_signature: str | None = Header(default=None),
    session: Session = Depends(get_session),
) -> dict:
    payload = await request.body()
    if not settings.stripe_webhook_secret:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "Webhook not configured")
    try:
        event = stripe.Webhook.construct_event(
            payload, stripe_signature, settings.stripe_webhook_secret
        )
    except Exception as e:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, f"Invalid signature: {e}") from e

    etype = event["type"]
    data = event["data"]["object"]

    if etype in {"customer.subscription.created", "customer.subscription.updated"}:
        org_id = int((data.get("metadata") or {}).get("org_id", 0)) or None
        org = None
        if org_id:
            org = session.get(Organization, org_id)
        if not org:
            org = session.exec(
                select(Organization).where(Organization.stripe_customer_id == data.get("customer"))
            ).first()
        if org:
            sub = session.exec(
                select(Subscription).where(Subscription.organization_id == org.id)
            ).first() or Subscription(organization_id=org.id, plan="pro")
            sub.stripe_subscription_id = data["id"]
            sub.status = data["status"]
            sub.cancel_at_period_end = bool(data.get("cancel_at_period_end"))
            price_nickname = ((data.get("items", {}).get("data") or [{}])[0].get("price", {}) or {}).get(
                "nickname"
            ) or "pro"
            sub.plan = price_nickname
            org.plan = "enterprise" if "enterprise" in price_nickname else (
                "pro" if data["status"] in {"active", "trialing"} else "free"
            )
            session.add(sub)
            session.add(org)
            session.commit()

    elif etype == "customer.subscription.deleted":
        org = session.exec(
            select(Organization).where(Organization.stripe_customer_id == data.get("customer"))
        ).first()
        if org:
            org.plan = "free"
            session.add(org)
            session.commit()

    elif etype == "invoice.payment_failed":
        # Trigger dunning email via worker
        try:
            from .._worker_client import enqueue

            enqueue("app.tasks.billing.send_dunning_email", data.get("customer"))
        except Exception:
            pass

    return {"received": True}
