from ..celery_app import celery


@celery.task(name="app.tasks.reports.daily_usage_report")
def daily_usage_report() -> dict:
    # Generate per-org daily usage email summary.
    return {"status": "scheduled"}
