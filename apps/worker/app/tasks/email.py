from ..celery_app import celery
from ..mailer import send_email


@celery.task(name="app.tasks.email.engagement_drip")
def engagement_drip() -> dict:
    # Select inactive-7d users and send a re-engagement email.
    # Stub for scaffold — wire to DB in production build.
    return {"sent": 0, "window": "7d"}


@celery.task(name="app.tasks.email.send_transactional")
def send_transactional(to: str, subject: str, html: str) -> dict:
    send_email(to, subject, html)
    return {"to": to, "subject": subject, "sent": True}
