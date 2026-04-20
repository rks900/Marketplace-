from ..celery_app import celery
from ..mailer import send_email


@celery.task(name="app.tasks.billing.send_dunning_email")
def send_dunning_email(customer_id: str) -> dict:
    send_email(
        "billing@example.invalid",
        "We couldn't process your card — action required",
        f"<p>Please update payment info for customer {customer_id}.</p>",
    )
    return {"customer_id": customer_id, "sent": True}


@celery.task(name="app.tasks.billing.report_usage_to_stripe")
def report_usage_to_stripe() -> dict:
    # Each night push metered minute usage to Stripe.
    # Stub in scaffold; see docs/DEPLOYMENT.md for the SQL needed.
    return {"reported": 0}
