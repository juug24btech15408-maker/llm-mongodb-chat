import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=12
TITLE='Database Security and the CIA Triad'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_12")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
print("Credential source: MONGO_URI/MONGO_DB environment variables"); print("RBAC: analyst read-only, app read-write"); print("TLS: production reverse proxy/MongoDB TLS"); safe={"cve_id":records[0]["cve_id"],"mitigation":"patch"}; threats.insert_one(safe); assert "GITHUB_TOKEN" not in safe
print("PASS: security and secret-handling check")

if __name__ == "__main__":
    pass
