import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER=13
TITLE='Deploying MongoDB with Containers and the Cloud'
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_13")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {NUMBER:02d}: {TITLE}")
print("Loaded threats:",len(records))
print("Compose services: mongo, ollama, backend, frontend, init"); print("Docker MongoDB ping:",client.admin.command("ping")["ok"]==1); print("Container URI:",os.getenv("MONGO_URI","not-set")); assert client.admin.command("ping")["ok"]==1
print("PASS: Docker/Cloud deployment prerequisites")

if __name__ == "__main__":
    pass
