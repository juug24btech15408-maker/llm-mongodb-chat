import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=6
TITLE='Indexing Strategies and Performance Tuning'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_06")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
threats.insert_many(records); threats.create_index([("platform",ASCENDING)]); threats.create_index([("state",ASCENDING)]); threats.create_index([("title","text"),("description","text")]); rows=list(threats.find({"platform":"Linux"}).limit(5)); print("Indexed query rows:",len(rows)); print("Indexes:",threats.index_information()); assert len(rows)>=1
print("PASS: platform, state and text indexes")

if __name__ == "__main__":
    pass
