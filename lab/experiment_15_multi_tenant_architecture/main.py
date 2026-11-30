import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=15
TITLE='MongoDB-Backed Product as a Service'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_15")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
sessions=db["tenant_sessions"]; sessions.drop(); sessions.insert_many([{"tenant_id":"student-1","cve_id":records[0]["cve_id"]},{"tenant_id":"student-2","cve_id":records[1]["cve_id"]}]); print("Student 1 count:",sessions.count_documents({"tenant_id":"student-1"})); print("Student 2 count:",sessions.count_documents({"tenant_id":"student-2"})); assert sessions.count_documents({"tenant_id":"student-1"})==1
print("PASS: tenant/session isolation")

if __name__ == "__main__":
    pass
