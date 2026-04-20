import os
from pathlib import Path

import httpx

from ..celery_app import celery

SEED_TOPICS = [
    "ai medical scribe for family medicine",
    "how to automate SOAP notes for urgent care",
    "EHR-ready documentation for telehealth",
    "AI dictation vs traditional transcription cost",
    "HIPAA-aware local LLMs for clinics",
]


@celery.task(name="app.tasks.growth.generate_seo_page")
def generate_seo_page() -> dict:
    """Ask the AI service to produce an SEO blog post and persist to /content/blog."""
    ai_url = os.getenv("AI_URL", "http://ai:8001")
    topic = SEED_TOPICS[int(os.getenv("SEO_INDEX", "0")) % len(SEED_TOPICS)]
    try:
        r = httpx.post(f"{ai_url}/v1/blog", json={"topic": topic}, timeout=600)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        return {"ok": False, "err": str(e)}
    out_dir = Path("/app/generated_content")
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = topic.replace(" ", "-").lower()[:80]
    (out_dir / f"{slug}.md").write_text(data.get("markdown", ""), encoding="utf-8")
    return {"ok": True, "slug": slug}


@celery.task(name="app.tasks.growth.post_to_social")
def post_to_social(text: str) -> dict:
    # Hook up Buffer/Typefully/X API keys in production.
    return {"posted": False, "text_len": len(text), "note": "configure social keys"}
