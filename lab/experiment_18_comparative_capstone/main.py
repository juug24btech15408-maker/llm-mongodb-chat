import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=18
TITLE='Comparative Capstone Lab'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_18")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
import time
threats.insert_many(records)
threat_count=threats.count_documents({}); queries=[{"platform":"Linux"},{"state":"Active"},{"severity":"Critical"}]; print("Threat count:",threat_count)
for q in queries:
 t=time.perf_counter(); n=threats.count_documents(q); print(q,"count",n,"ms",round((time.perf_counter()-t)*1000,3))
assert threat_count==len(records)
print("PASS: comparative capstone benchmark")

if __name__ == "__main__":
    pass
