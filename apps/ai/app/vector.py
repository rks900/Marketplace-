import os
from typing import Any

import chromadb

_client = chromadb.HttpClient(
    host=os.getenv("CHROMA_HOST", "chroma"),
    port=int(os.getenv("CHROMA_PORT", "8000")),
)


def _col(org_id: int):
    return _client.get_or_create_collection(name=f"org_{org_id}")


def upsert_memory(org_id: int, text: str, metadata: dict[str, Any]) -> dict:
    col = _col(org_id)
    doc_id = metadata.get("id") or f"{org_id}-{abs(hash(text))}"
    col.upsert(ids=[doc_id], documents=[text], metadatas=[metadata])
    return {"id": doc_id, "count": col.count()}


def search_memory(org_id: int, query: str, k: int = 5) -> list[dict]:
    col = _col(org_id)
    res = col.query(query_texts=[query], n_results=k)
    out = []
    for i in range(len(res["ids"][0] if res["ids"] else [])):
        out.append(
            {
                "id": res["ids"][0][i],
                "document": res["documents"][0][i],
                "metadata": (res["metadatas"][0][i] if res.get("metadatas") else {}) or {},
                "distance": (res["distances"][0][i] if res.get("distances") else None),
            }
        )
    return out
