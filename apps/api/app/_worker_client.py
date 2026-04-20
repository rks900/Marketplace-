"""Thin wrapper to enqueue Celery tasks by name without importing the worker package."""
import os

from celery import Celery

_broker = os.getenv("CELERY_BROKER_URL", "redis://redis:6379/1")
_backend = os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/2")
_app = Celery("api_producer", broker=_broker, backend=_backend)


def enqueue(task_name: str, *args, **kwargs) -> str:
    result = _app.send_task(task_name, args=args, kwargs=kwargs)
    return result.id
