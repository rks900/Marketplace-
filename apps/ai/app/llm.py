import os

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://ollama:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b-instruct")


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=8))
async def chat(prompt: str, system: str | None = None, temperature: float = 0.2) -> str:
    """Call Ollama's /api/chat with a single user turn. Returns assistant text."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    async with httpx.AsyncClient(timeout=600) as client:
        r = await client.post(
            f"{OLLAMA_HOST}/api/chat",
            json={
                "model": OLLAMA_MODEL,
                "messages": messages,
                "stream": False,
                "options": {"temperature": temperature},
            },
        )
        r.raise_for_status()
        data = r.json()
    return data.get("message", {}).get("content", "")
