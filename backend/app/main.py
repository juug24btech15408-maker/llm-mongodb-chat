import time
import requests
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse, JSONResponse
from bson.errors import InvalidId
from . import db
from .config import HISTORY_MESSAGES, SYSTEM_PROMPT, MODEL_NAME, LLM_PROVIDER, GITHUB_MODEL
from .llm import stream_reply
from .rag import retrieve, build_sources
from .schemas import ChatRequest
from .audit_helpers import rate_limiter

@asynccontextmanager
async def lifespan(app):
    try:
        from .ingest import ingest_seed
        ingest_seed()
    except Exception:
        pass
    try:
        from .rag import ensure_vector_index
        ensure_vector_index()
    except Exception:
        pass
    yield
    db.client.close()

app = FastAPI(title="Threat Intelligence Chat Assistant", lifespan=lifespan)

@app.get("/health")
def health():
    mongodb_ok = llm_ok = False
    try:
        db.client.admin.command("ping")
        mongodb_ok = True
    except Exception:
        pass
    try:
        requests.get(f"{__import__('backend.app.config', fromlist=['OLLAMA_URL']).OLLAMA_URL}/api/tags", timeout=2).raise_for_status()
        llm_ok = True
    except Exception:
        pass
    vector_count = 0
    if mongodb_ok:
        try:
            vector_count = db.threats.count_documents({"embedding": {"$exists": True}})
        except Exception:
            vector_count = 0
    return {"mongodb": mongodb_ok, "llm": llm_ok, "vector_documents": vector_count,
            "vector_index": "pending_or_cosine_fallback", "status": "ok" if mongodb_ok and llm_ok else "degraded"}

@app.post("/chat")
def chat(body: ChatRequest, request: Request):
    start = time.perf_counter()
    key = f"{body.session_id}:{request.client.host if request.client else 'unknown'}"
    if not rate_limiter.allow(key):
        db.record_metric(round((time.perf_counter()-start)*1000), 429, error=True)
        return JSONResponse(status_code=429, content={"detail":"Rate limit reached. Wait one minute and try again."})

    try:
        db.save_session_message(body.session_id, "user", body.message)
        records = retrieve(body.message, body.platform, body.state)
        sources = build_sources(records)
        context_lines = []
        cve_ids = set()
        for row in records:
            cve_ids.add(row["cve_id"])
            context_lines.append(
                f"CVE: {row['cve_id']} | Title: {row['title']} | State: {row['state']} | "
                f"Severity: {row['severity']} | Platform: {row['platform']} | Published: {row.get('published','Unknown')} | "
                f"Source: {row.get('source','offline_seed')} | Reference: {row['references'][0] if row.get('references') else 'Unknown'} | "
                f"Mitigation: {row['mitigation']}"
            )
        history = db.get_session_history(body.session_id, HISTORY_MESSAGES)
        prompt_messages = [{"role": "system", "content": SYSTEM_PROMPT},
                           {"role": "system", "content": "Threat records:\n" + ("\n".join(context_lines) if context_lines else "No matching threat records.")}]
        prompt_messages.extend(history)

        def generate():
            full_reply = ""
            token_count = 0
            for token in stream_reply(prompt_messages):
                full_reply += token
                token_count += 1
                yield token
            latency = int((time.perf_counter()-start)*1000)
            db.save_session_message(body.session_id, "assistant", full_reply,
                                    f"{LLM_PROVIDER}:{GITHUB_MODEL if LLM_PROVIDER == 'github' else MODEL_NAME}",
                                    latency, token_count, sources)
            db.record_metric(latency, 200, token_count)

        return StreamingResponse(generate(), media_type="text/plain")
    except Exception:
        db.record_metric(round((time.perf_counter()-start)*1000), 500, error=True)
        return StreamingResponse(iter(["Service unavailable. Please try Ollama and MongoDB again later."]), media_type="text/plain")

@app.post("/conversations")
def create_conversation():
    return {"id": db.create_conversation()}

@app.get("/conversations")
def list_conversations():
    return db.list_conversations()

@app.get("/conversations/{conversation_id}/messages")
def get_messages(conversation_id: str):
    return db.get_messages(conversation_id)

@app.delete("/conversations/{conversation_id}")
def delete_conversation(conversation_id: str):
    deleted = db.delete_conversation(conversation_id)
    return {"deleted": deleted}

@app.get("/stats")
def stats():
    return db.stats()

@app.get("/metrics")
def metrics():
    return db.metric_summary()
