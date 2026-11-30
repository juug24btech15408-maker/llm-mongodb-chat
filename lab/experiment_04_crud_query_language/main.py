import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=4
TITLE='Mastering Queries -- CRUD and the Query Language'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_04")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
threats.insert_many(records); q={"platform":"Linux"}; found=list(threats.find(q,{"_id":0,"cve_id":1,"platform":1}).limit(5)); print("CRUD find:",found); cve=records[0]["cve_id"]; threats.update_one({"cve_id":cve},{"$set":{"lab_verified":True}}); assert threats.find_one({"cve_id":cve})["lab_verified"]
print("PASS: insert, find and update CRUD operations")

if __name__ == "__main__":
    pass
