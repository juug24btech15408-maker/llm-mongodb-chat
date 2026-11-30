from datetime import datetime, timezone
from pymongo import MongoClient, DESCENDING, ASCENDING
from bson.objectid import ObjectId
from .config import MONGODB_URI, MONGODB_DB

client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=3000)
db = client[MONGODB_DB]
conversations = db["conversations"]
sessions = db["sessions"]
messages = db["messages"]
threats = db["threats"]
metrics = db["metrics"]

def create_conversation(title="New chat"):
    now = datetime.now(timezone.utc)
    result = conversations.insert_one({"title": title, "created_at": now, "updated_at": now})
    return str(result.inserted_id)

def list_conversations():
    return [{**row, "_id": str(row["_id"])} for row in conversations.find().sort("updated_at", DESCENDING)]

def get_messages(conversation_id):
    rows = []
    for row in messages.find({"conversation_id": ObjectId(conversation_id)}).sort("created_at", 1):
        row["_id"] = str(row["_id"])
        row["conversation_id"] = str(row["conversation_id"])
        rows.append(row)
    return rows

def add_message(conversation_id, role, content, model="", latency_ms=None, tokens_generated=None):
    now = datetime.now(timezone.utc)
    row = {"conversation_id": ObjectId(conversation_id), "role": role, "content": content,
           "model": model, "created_at": now, "latency_ms": latency_ms, "tokens_generated": tokens_generated}
    result = messages.insert_one(row)
    conversations.update_one({"_id": ObjectId(conversation_id)}, {"$set": {"updated_at": now}})
    return str(result.inserted_id)

def rename_conversation(conversation_id, title):
    conversations.update_one({"_id": ObjectId(conversation_id)}, {"$set": {"title": title}})

def delete_conversation(conversation_id):
    oid = ObjectId(conversation_id)
    messages.delete_many({"conversation_id": oid})
    return conversations.delete_one({"_id": oid}).deleted_count

def save_session_message(session_id, role, content, model="", latency_ms=None, tokens_generated=None, sources=None):
    return str(sessions.insert_one({
        "session_id": session_id,
        "role": role,
        "content": content,
        "timestamp": datetime.now(timezone.utc),
        "model": model,
        "latency_ms": latency_ms,
        "tokens_generated": tokens_generated,
        "sources": sources or [],
    }).inserted_id)

def get_session_history(session_id, limit=10):
    """Return the newest session messages in chronological order."""
    newest = list(sessions.find({"session_id": session_id}).sort("timestamp", DESCENDING).limit(limit))
    newest.reverse()
    return [{"role": row["role"], "content": row["content"]} for row in newest]

def stats():
    pipeline = [{"$group": {"_id": {"platform": "$platform", "state": "$state"}, "count": {"$sum": 1}}}, {"$sort": {"count": -1}}]
    by_platform_state = list(threats.aggregate(pipeline))
    severe = list(threats.find({"state": "Active"}).sort("cvss_score", DESCENDING).limit(10))
    for row in severe:
        row["_id"] = str(row["_id"])
    return {"by_platform_state": by_platform_state, "top_active": severe}

def record_metric(latency_ms, status, tokens=0, error=False):
    metrics.insert_one({"timestamp": datetime.now(timezone.utc), "latency_ms": latency_ms, "status": status, "tokens": tokens, "error": error})

def metric_summary():
    rows = list(metrics.find({}).sort("timestamp", DESCENDING).limit(500))
    latencies = sorted(row.get("latency_ms", 0) for row in rows)
    errors = sum(1 for row in rows if row.get("error"))
    def percentile(values, fraction):
        if not values:
            return 0
        position = max(0, min(len(values)-1, int(len(values)*fraction)))
        return values[position]
    count = len(rows)
    return {"request_count": count, "error_rate": round(errors/count, 4) if count else 0,
            "p50_latency_ms": percentile(latencies, 0.50), "p95_latency_ms": percentile(latencies, 0.95),
            "total_tokens": sum(row.get("tokens", 0) for row in rows)}

def ensure_indexes():
    """Create application indexes when MongoDB is reachable."""
    try:
        conversations.create_index([("updated_at", DESCENDING)])
        messages.create_index([("conversation_id", 1), ("created_at", 1)])
        sessions.create_index([("session_id", ASCENDING), ("timestamp", ASCENDING)])
        threats.create_index([("cve_id", ASCENDING)])
        threats.create_index([("platform", ASCENDING)])
        threats.create_index([("state", ASCENDING)])
        threats.create_index([("severity", ASCENDING)])
        threats.create_index([("title", "text"), ("description", "text")])
    except Exception:
        pass

ensure_indexes()
