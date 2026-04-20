import os
from typing import Any

from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel

from .llm import chat
from .prompts import BLOG_PROMPT, SOAP_PROMPT, parse_soap
from .vector import search_memory, upsert_memory

app = FastAPI(title="ClariScribe AI", version="0.1.0")
Instrumentator().instrument(app).expose(app, endpoint="/metrics")


class SoapIn(BaseModel):
    transcript: str


class SoapOut(BaseModel):
    subjective: str
    objective: str
    assessment: str
    plan: str
    raw: str


class BlogIn(BaseModel):
    topic: str


class BlogOut(BaseModel):
    markdown: str


class MemoryIn(BaseModel):
    org_id: int
    text: str
    metadata: dict[str, Any] | None = None


class QueryIn(BaseModel):
    org_id: int
    query: str
    k: int = 5


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model": os.getenv("OLLAMA_MODEL", "llama3.1:8b-instruct")}


@app.post("/v1/soap", response_model=SoapOut)
async def soap(payload: SoapIn) -> SoapOut:
    prompt = SOAP_PROMPT.format(transcript=payload.transcript)
    raw = await chat(prompt)
    parsed = parse_soap(raw)
    return SoapOut(raw=raw, **parsed)


@app.post("/v1/blog", response_model=BlogOut)
async def blog(payload: BlogIn) -> BlogOut:
    prompt = BLOG_PROMPT.format(topic=payload.topic)
    md = await chat(prompt)
    return BlogOut(markdown=md)


@app.post("/v1/memory/upsert")
def memory_upsert(payload: MemoryIn) -> dict:
    return upsert_memory(payload.org_id, payload.text, payload.metadata or {})


@app.post("/v1/memory/query")
def memory_query(payload: QueryIn) -> dict:
    return {"results": search_memory(payload.org_id, payload.query, payload.k)}
