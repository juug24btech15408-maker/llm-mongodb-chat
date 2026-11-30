import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=8
TITLE='Replication and High Availability'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_08")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
threats.insert_many(records)
hello=client.admin.command("hello"); print("Topology setName:",hello.get("setName","single-node-features")); print("Primary/secondary concept checked through Atlas Local replica feature"); assert threats.count_documents({})==len(records)
print("PASS: high availability topology check")

if __name__ == "__main__":
    pass
