import os
from pymongo import MongoClient


def get_client():
    """Create a MongoDB client from an environment URI or local fallback."""
    uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/?directConnection=true")
    return MongoClient(uri, serverSelectionTimeoutMS=5000)


def get_database(number):
    """Return an experiment-specific database name."""
    client = get_client()
    name = os.getenv("MONGO_DB", f"lab_exp_{number:02d}")
    return client[name]
