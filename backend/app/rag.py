import math
import requests
from datetime import datetime
from .config import OLLAMA_URL, EMBED_MODEL
from . import db


def embed_question(question):
    response = requests.post(f"{OLLAMA_URL}/api/embed", json={"model": EMBED_MODEL, "input": question}, timeout=30)
    response.raise_for_status()
    values = response.json().get("embeddings")
    return values[0] if values else None


def cosine(a, b):
    if not a or not b or len(a) != len(b):
        return -1.0
    dot = sum(x*y for x, y in zip(a, b))
    length = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))
    return dot / length if length else -1.0


def ensure_vector_index():
    """Create the Atlas-style vector search index once when MongoDB is available."""
    try:
        from pymongo.operations import SearchIndexModel
        collection = db.db["threats"]
        existing = [row.get("name") for row in collection.list_search_indexes()]
        if "vector_index" in existing:
            return True
        model = SearchIndexModel(
            definition={"fields": [
                {"type": "vector", "path": "embedding", "numDimensions": 768, "similarity": "cosine"},
                {"type": "filter", "path": "platform"},
                {"type": "filter", "path": "state"},
            ]},
            name="vector_index",
            type="vectorSearch",
        )
        collection.create_search_index(model=model)
        return True
    except Exception:
        return False


def retrieve(question, platform=None, state=None, limit=5):
    """Retrieve threat chunks with $vectorSearch, falling back to Python cosine search."""
    vector = embed_question(question)
    if not vector:
        return _cosine_fallback(None, platform, state, limit)

    filter_parts = []
    if platform and platform not in ("All", "all"):
        filter_parts.append({"platform": platform})
    if state and state not in ("All", "all"):
        filter_parts.append({"state": state})

    vector_stage = {
        "index": "vector_index",
        "path": "embedding",
        "queryVector": vector,
        "numCandidates": 50,
        "limit": limit,
    }
    if len(filter_parts) == 1:
        vector_stage["filter"] = filter_parts[0]
    elif filter_parts:
        vector_stage["filter"] = {"$and": filter_parts}

    pipeline = [{"$vectorSearch": vector_stage}, {"$project": {"embedding": 0}}]
    try:
        return list(db.db["threats"].aggregate(pipeline))
    except Exception:
        return _cosine_fallback(vector, platform, state, limit)


def _cosine_fallback(vector, platform=None, state=None, limit=5):
    """Clearly separated Python cosine fallback for local/offline environments."""
    query = {"embedding": {"$exists": True}, "platform": {"$ne": "Other"}}
    if platform and platform not in ("All", "all"):
        query["platform"] = platform
    if state and state not in ("All", "all"):
        query["state"] = state
    candidates = list(db.db["threats"].find(query))
    if vector:
        candidates.sort(key=lambda row: cosine(vector, row.get("embedding", [])), reverse=True)
    return candidates[:limit]


def build_sources(records):
    return [{"cve_id": r["cve_id"], "title": r["title"], "state": r["state"]} for r in records]
