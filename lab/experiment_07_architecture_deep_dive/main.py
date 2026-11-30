import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=7
TITLE='MongoDB Architecture Deep Dive'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_07")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
threats.insert_many(records)
print("Database:",db.name); print("Collections:",db.list_collection_names()); print("Threat count:",threats.count_documents({})); print("Indexes:",threats.index_information()); assert threats.count_documents({})==len(records)
print("PASS: MongoDB architecture inspected")

if __name__ == "__main__":
    pass
