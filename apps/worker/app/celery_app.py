import os

from celery import Celery
from celery.schedules import crontab

broker = os.getenv("CELERY_BROKER_URL", "redis://redis:6379/1")
backend = os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/2")

celery = Celery("clariscribe", broker=broker, backend=backend)
celery.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
)

# Autodiscover task modules
celery.autodiscover_tasks(["app.tasks"])

# Scheduled jobs
celery.conf.beat_schedule = {
    "daily-usage-report": {
        "task": "app.tasks.reports.daily_usage_report",
        "schedule": crontab(hour=7, minute=0),
    },
    "drip-engagement": {
        "task": "app.tasks.email.engagement_drip",
        "schedule": crontab(hour=14, minute=0),
    },
    "churn-risk-scan": {
        "task": "app.tasks.retention.churn_risk_scan",
        "schedule": crontab(hour=3, minute=0),
    },
    "seo-content-generate": {
        "task": "app.tasks.growth.generate_seo_page",
        "schedule": crontab(hour=5, minute=0),
    },
}
