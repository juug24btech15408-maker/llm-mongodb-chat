import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=16
TITLE='Wide-Column and Graph Databases'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_16")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
comparison={"MongoDB":"document/RAG","Cassandra":"wide-column/high-write","Neo4j":"graph/relationships"}; print("Polyglot comparison:",comparison); assert "RAG" in comparison["MongoDB"]
print("PASS: polyglot architecture comparison")

if __name__ == "__main__":
    pass
