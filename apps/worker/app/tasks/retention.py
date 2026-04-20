from ..celery_app import celery


@celery.task(name="app.tasks.retention.churn_risk_scan")
def churn_risk_scan() -> dict:
    # Identify orgs with declining weekly usage and trigger recovery emails.
    return {"flagged": 0}
