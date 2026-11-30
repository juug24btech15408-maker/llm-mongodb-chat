import json
from datetime import datetime, timezone
from pathlib import Path
import requests
from pymongo import ASCENDING
from .config import MONGODB_DB, OLLAMA_URL
from .db import db

EMBED_URL = f"{OLLAMA_URL}/api/embed"

PLATFORM_WORDS = {
    "Windows": ["microsoft", "windows", "smbv1", "msdt", "print spooler"],
    "Linux": ["linux", "sudo", "openssl", "ssh", "openssh", "kernel", "xz", "unix"],
    "macOS": ["macos", "mac os", "apple mac"],
    "Android": ["android", "google mobile"],
    "iOS": ["ios", "iphone", "ipad", "apple coregraphics", "apple"],
}

def classify_state(record):
    kev = record.get("date_added_kev")
    ransomware = record.get("ransomware_use") == "Known"
    if ransomware:
        return "Evolving"
    if kev:
        return "Active"
    published = record.get("published")
    try:
        age = (datetime.now(timezone.utc) - datetime.fromisoformat(published.replace("Z", "+00:00"))).days
    except Exception:
        age = 9999
    if record.get("severity") in ("High", "Critical") and record.get("cvss_score", 0) >= 7.0 and age <= 30:
        return "Anticipated"
    if record.get("mitigation") and age > 365:
        return "Resolved"
    return "Anticipated" if age <= 30 else "Active"

def tag_platform(record):
    haystack = " ".join([record.get("title", ""), record.get("description", ""), record.get("vendor", ""), record.get("product", "")]).lower()
    for platform, words in PLATFORM_WORDS.items():
        if any(word in haystack for word in words):
            return platform
    return "Other"

def embed(text):
    try:
        response = requests.post(EMBED_URL, json={"model": "nomic-embed-text", "input": text}, timeout=30)
        response.raise_for_status()
        values = response.json().get("embeddings")
        if values:
            return values[0]
    except requests.RequestException:
        pass
    return None

def ingest_seed():
    seed_path = Path(__file__).resolve().parents[2] / "data" / "seed_threats.json"
    records = json.loads(seed_path.read_text(encoding="utf-8"))
    threat_collection = db["threats"]
    threat_collection.delete_many({"source": "offline_seed"})
    inserted = 0
    for record in records:
        record["platform"] = tag_platform(record)
        record["state"] = classify_state(record)
        record["text"] = f"{record['title']}\n{record['description']}\nMitigation: {record['mitigation']}"
        record["source"] = "offline_seed"
        record["chunk_index"] = 0
        record["ingested_at"] = datetime.now(timezone.utc)
        record["embedding"] = embed(record["text"])
        threat_collection.insert_one(record)
        inserted += 1
    threat_collection.create_index([("cve_id", ASCENDING)])
    threat_collection.create_index([("platform", ASCENDING)])
    threat_collection.create_index([("state", ASCENDING)])
    return inserted

if __name__ == "__main__":
    print(json.dumps({"inserted": ingest_seed()}))
