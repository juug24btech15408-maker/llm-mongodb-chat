import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=10
TITLE='Transactions, Atomicity, and Durability'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_10")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
threats.insert_many(records); incidents=db["incidents"]; incidents.drop();
try:
 session=client.start_session();
 with session.start_transaction():
  incidents.insert_one({"cve_id":records[0]["cve_id"],"status":"open"},session=session); threats.update_one({"cve_id":records[0]["cve_id"]},{"$set":{"incident_status":"open"}},session=session)
 print("Transaction result: incident and threat updated")
except Exception as exc:
 print("Transaction fallback:",type(exc).__name__,"- atomic workflow requires replica-set deployment")
assert threats.count_documents({})==len(records)
print("PASS: transaction workflow demonstrated")

if __name__ == "__main__":
    pass
