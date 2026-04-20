from ..celery_app import celery
from ..mailer import send_email


@celery.task(name="app.tasks.onboarding.send_welcome_email")
def send_welcome_email(user_id: int) -> dict:
    html = (
        "<h2>Welcome to ClariScribe</h2>"
        "<p>Your 14-day Pro trial just started. Paste a patient conversation and get a SOAP note in seconds.</p>"
        "<p><a href='https://clariscribe.app/dashboard'>Open your dashboard →</a></p>"
    )
    # In a full build we'd look up the email from DB; for scaffold we just log.
    send_email(f"user-{user_id}@example.invalid", "Welcome to ClariScribe", html)
    return {"user_id": user_id, "sent": True}


@celery.task(name="app.tasks.onboarding.personalize_account")
def personalize_account(user_id: int, profile: dict) -> dict:
    # Create sample templates / vector index seeds based on specialty
    return {"user_id": user_id, "profile": profile, "personalized": True}


@celery.task(name="app.tasks.onboarding.send_activation_nudge")
def send_activation_nudge(user_id: int) -> dict:
    send_email(
        f"user-{user_id}@example.invalid",
        "Generate your first SOAP note in 60s",
        "<p>Here's a 60-second demo: https://clariscribe.app/demo</p>",
    )
    return {"user_id": user_id, "nudged": True}
