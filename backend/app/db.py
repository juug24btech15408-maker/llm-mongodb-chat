from datetime import datetime, timezone
from pymongo import MongoClient, DESCENDING
from bson.objectid import ObjectId
from .config import MONGODB_URI, MONGODB_DB

client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=1500)
db = client[MONGODB_DB]
conversations = db["conversations"]
messages = db["messages"]
conversations.create_index([("updated_at", DESCENDING)])
messages.create_index([("conversation_id", 1), ("created_at", 1)])

def create_conversation(title="New chat"):
    now = datetime.now(timezone.utc)
    result = conversations.insert_one({"title": title, "created_at": now, "updated_at": now})
    return str(result.inserted_id)

def list_conversations():
    rows = []
    for row in conversations.find().sort("updated_at", DESCENDING):
        row["_id"] = str(row["_id"])
        rows.append(row)
    return rows

def get_messages(conversation_id):
    rows = []
    query = {"conversation_id": ObjectId(conversation_id)}
    for row in messages.find(query).sort("created_at", 1):
        row["_id"] = str(row["_id"])
        row["conversation_id"] = str(row["conversation_id"])
        rows.append(row)
    return rows

def add_message(conversation_id, role, content, model="", latency_ms=None, tokens_generated=None):
    now = datetime.now(timezone.utc)
    row = {"conversation_id": ObjectId(conversation_id), "role": role, "content": content,
           "model": model, "created_at": now, "latency_ms": latency_ms,
           "tokens_generated": tokens_generated}
    result = messages.insert_one(row)
    conversations.update_one({"_id": ObjectId(conversation_id)}, {"$set": {"updated_at": now}})
    return str(result.inserted_id)

def rename_conversation(conversation_id, title):
    conversations.update_one({"_id": ObjectId(conversation_id)}, {"$set": {"title": title}})

def delete_conversation(conversation_id):
    oid = ObjectId(conversation_id)
    messages.delete_many({"conversation_id": oid})
    return conversations.delete_one({"_id": oid}).deleted_count
