import stripe
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from ..config import settings
from ..db import get_session
from ..models import Organization, User
from ..schemas import CheckoutIn
from ..security import get_current_user

router = APIRouter()

if settings.stripe_secret_key:
    stripe.api_key = settings.stripe_secret_key


def _price_for(plan: str) -> str:
    return {
        "pro": settings.stripe_price_pro,
        "enterprise": settings.stripe_price_enterprise,
    }.get(plan, "")


@router.post("/checkout")
def create_checkout(
    payload: CheckoutIn,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
) -> dict:
    if not settings.stripe_secret_key:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "Stripe not configured")
    org = session.get(Organization, user.organization_id)
    if not org:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Organization missing")

    if not org.stripe_customer_id:
        customer = stripe.Customer.create(
            email=user.email, name=org.name, metadata={"org_id": str(org.id)}
        )
        org.stripe_customer_id = customer.id
        session.add(org)
        session.commit()

    price_id = _price_for(payload.plan)
    if not price_id:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Unknown plan")

    items = [{"price": price_id, "quantity": 1}]
    if settings.stripe_price_usage_minutes:
        items.append({"price": settings.stripe_price_usage_minutes})

    cs = stripe.checkout.Session.create(
        mode="subscription",
        customer=org.stripe_customer_id,
        line_items=items,
        success_url=payload.success_url,
        cancel_url=payload.cancel_url,
        allow_promotion_codes=True,
        subscription_data={"trial_period_days": 14, "metadata": {"org_id": str(org.id)}},
    )
    return {"url": cs.url, "id": cs.id}


@router.post("/portal")
def portal(
    user: User = Depends(get_current_user), session: Session = Depends(get_session)
) -> dict:
    if not settings.stripe_secret_key:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "Stripe not configured")
    org = session.get(Organization, user.organization_id)
    if not org or not org.stripe_customer_id:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "No Stripe customer on file")
    bp = stripe.billing_portal.Session.create(
        customer=org.stripe_customer_id, return_url=settings.app_url + "/dashboard/billing"
    )
    return {"url": bp.url}
