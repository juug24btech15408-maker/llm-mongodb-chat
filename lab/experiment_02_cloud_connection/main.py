import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=2
TITLE='Cloud Computing Primer and Environment Setup'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_02")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
print("MongoDB URI host:",uri)
print("Ping:",client.admin.command("ping")["ok"]==1)
assert client.admin.command("ping")["ok"]==1
print("PASS: environment-based MongoDB connection")

if __name__ == "__main__":
    pass
