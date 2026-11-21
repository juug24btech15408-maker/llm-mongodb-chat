import time
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from bson.errors import InvalidId
from . import db
from .config import HISTORY_MESSAGES, SYSTEM_PROMPT, MODEL_NAME, LLM_PROVIDER, GITHUB_MODEL
from .llm import stream_reply
from .schemas import ChatRequest

app = FastAPI(title="LLM MongoDB Chat")

@app.get("/health")
def health():
    mongodb_ok = ollama_ok = False
    try:
        db.client.admin.command("ping")
        mongodb_ok = True
    except Exception:
        pass
    import requests
    try:
        requests.get(db.db.client_options._ClientOptions__repr__ if False else "http://localhost:11434/api/tags", timeout=1).raise_for_status()
        ollama_ok = True
    except Exception:
        pass
    return {"mongodb": mongodb_ok, "ollama": ollama_ok, "status": "ok" if mongodb_ok else "degraded"}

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

@app.post("/conversations/{conversation_id}/chat")
def chat(conversation_id: str, body: ChatRequest):
    try:
        db.add_message(conversation_id, "user", body.message,
                       model=f"{LLM_PROVIDER}:{GITHUB_MODEL if LLM_PROVIDER == 'github' else MODEL_NAME}")
        rows = db.get_messages(conversation_id)
        history = [{"role": r["role"], "content": r["content"]} for r in rows[-HISTORY_MESSAGES:]]
        all_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

        def generate():
            start = time.perf_counter()
            full_reply = ""
            token_count = 0
            for token in stream_reply(all_messages):
                full_reply += token
                token_count += 1
                yield token
            latency = int((time.perf_counter() - start) * 1000)
            model_name = f"{LLM_PROVIDER}:{GITHUB_MODEL if LLM_PROVIDER == 'github' else MODEL_NAME}"
            db.add_message(conversation_id, "assistant", full_reply, model_name, latency, token_count)

            conversations = db.conversations
            from bson.objectid import ObjectId
            conv = conversations.find_one({"_id": ObjectId(conversation_id)})
            if conv and conv.get("title") == "New chat":
                title = body.message.strip()[:40]
                db.rename_conversation(conversation_id, title)
        return StreamingResponse(generate(), media_type="text/plain")
    except (InvalidId, Exception) as exc:
        return StreamingResponse(iter(["Server error: the conversation or database could not be reached."]), media_type="text/plain")
