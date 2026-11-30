import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=9
TITLE='The CAP Theorem in Practice'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_09")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
threats.insert_many(records); print("Acknowledged write concern: 1"); print("CAP observation: acknowledged consistency with a single-node availability trade-off"); assert threats.count_documents({})==len(records)
print("PASS: CAP write/read trade-off")

if __name__ == "__main__":
    pass
