import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=5
TITLE='Aggregation Framework and Advanced Querying'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_05")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
threats.insert_many(records); pipeline=[{"$group":{"_id":{"platform":"$platform","state":"$state"},"count":{"$sum":1}}},{"$sort":{"count":-1}}]; rows=list(threats.aggregate(pipeline)); print("Platform/state aggregation:",rows); assert len(rows)>=1
print("PASS: aggregation framework")

if __name__ == "__main__":
    pass
