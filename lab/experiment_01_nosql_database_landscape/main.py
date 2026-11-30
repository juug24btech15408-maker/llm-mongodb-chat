import sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.db import get_database
from lab.common.seed_loader import load_seed

NUMBER = 1
TITLE = 'Why NoSQL? Foundations and the Database Landscape'

def run():
    db = get_database(NUMBER)
    threats = db["threats"]
    threats.drop()
    records = load_seed()
    threats.insert_many(records)

    threats.create_index([("platform", ASCENDING)])
    threats.create_index([("state", ASCENDING)])

    platform_count = threats.count_documents({"platform": "Linux"})
    active_count = threats.count_documents({"state": "Active"})
    print(f"Experiment {NUMBER:02d}: {TITLE}")
    print(f"Loaded threats: {len(records)}")
    print(f"Linux threats: {platform_count}")
    print(f"Active threats: {active_count}")

    sample = threats.find_one({"platform": {"$ne": "Other"}})
    if sample:
        print("Sample CVE:", sample["cve_id"] )

    assert len(records) >= 10
    assert threats.count_documents({"platform": {"$ne": "Other"}}) >= 1
    print("PASS: experiment completed with real Threat Intelligence seed data")

if __name__ == "__main__":
    run()
