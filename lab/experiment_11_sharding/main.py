import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=11
TITLE='Sharding and Horizontal Scalability'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_11")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
platforms=[r["platform"] for r in records]; dist={p:platforms.count(p) for p in set(platforms)}; print("Shard-key candidate: platform",dist); print("Low-cardinality recommendation: pair platform with state or CVE prefix in production"); assert len(dist)>=2
print("PASS: shard-key analysis")

if __name__ == "__main__":
    pass
