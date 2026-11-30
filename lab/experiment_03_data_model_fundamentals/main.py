import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=3
TITLE='MongoDB Data Model Fundamentals'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_03")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
record=dict(records[0]); record["embedded_mitigation"]={"steps":record["mitigation"],"references":record["references"]}
threats.insert_one(record); found=threats.find_one({"cve_id":record["cve_id"]},{"embedded_mitigation":1})
print("Embedded mitigation:",found["embedded_mitigation"]); assert "steps" in found["embedded_mitigation"]
print("PASS: embedded threat document model")

if __name__ == "__main__":
    pass
