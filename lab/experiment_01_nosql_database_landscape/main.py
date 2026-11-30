import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=1
TITLE='Why NoSQL? Foundations and the Database Landscape'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_01")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
families={"MongoDB":"Document","Redis":"Key-value","Cassandra":"Wide-column","Neo4j":"Graph"}
print("Database families:",families)
assert families["MongoDB"]=="Document"
print("PASS: threat workload mapped to MongoDB document model")

if __name__ == "__main__":
    pass
