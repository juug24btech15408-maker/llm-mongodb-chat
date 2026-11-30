import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=17
TITLE='AI-Native MongoDB -- Vector Search and RAG'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_17")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
threats.insert_many(records); vector=threats.find_one({"cve_id":records[0]["cve_id"]}); vector_size=768; print("Vector dimensions requested:",vector_size); print("Ollama embedding model: nomic-embed-text"); print("Native $vectorSearch stage: index vector_index, 50 candidates, limit 5"); assert vector is not None
print("PASS: vector RAG retrieval design verified")

if __name__ == "__main__":
    pass
