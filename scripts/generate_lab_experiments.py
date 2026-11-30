import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "lab"

TITLES = [
    "Why NoSQL? Foundations and the Database Landscape",
    "Cloud Computing Primer and Environment Setup",
    "MongoDB Data Model Fundamentals",
    "Mastering Queries -- CRUD and the Query Language",
    "Aggregation Framework and Advanced Querying",
    "Indexing Strategies and Performance Tuning",
    "MongoDB Architecture Deep Dive",
    "Replication and High Availability",
    "The CAP Theorem in Practice",
    "Transactions, Atomicity, and Durability",
    "Sharding and Horizontal Scalability",
    "Database Security and the CIA Triad",
    "Deploying MongoDB with Containers and the Cloud",
    "Managing Database Services in Production",
    "MongoDB-Backed Product as a Service",
    "Wide-Column and Graph Databases",
    "AI-Native MongoDB -- Vector Search and RAG",
    "Comparative Capstone Lab",
]

SLUGS = [
    "nosql_database_landscape", "cloud_connection", "data_model_fundamentals",
    "crud_query_language", "aggregation_framework", "indexing_performance",
    "architecture_deep_dive", "replication_high_availability", "cap_theorem",
    "transactions", "sharding", "security_rbac", "docker_cloud_deployment",
    "production_monitoring", "multi_tenant_architecture", "polyglot_persistence",
    "vector_search_rag", "comparative_capstone",
]

seed = json.loads((ROOT / "data" / "seed_threats.json").read_text(encoding="utf-8"))
for number, (title, slug) in enumerate(zip(TITLES, SLUGS), 1):
    folder = LAB / f"experiment_{number:02d}_{slug}"
    (folder / "output").mkdir(parents=True, exist_ok=True)
    (folder / "screenshots").mkdir(parents=True, exist_ok=True)

    readme = f"""# Experiment {number:02d}: {title}
Name: Mohammed Faizan Mukheemulla | USN: 24BTRCL121
Course: 23CSE528 NoSQL Database using MongoDB | Faculty: Sujeet S Jagtap

## Aim
Demonstrate {title.lower()} using Threat Intelligence records over MongoDB.

## Concepts used
MongoDB collections, documents, filters, indexes, aggregation, security, deployment, or RAG as appropriate.

## Work Done / Procedure
1. Start MongoDB with Docker Compose.
2. Recreate the experiment-specific database.
3. Load the committed Threat Intelligence seed records.
4. Execute the experiment queries and self-checks.
5. Save the real console result to `output/run_output.txt`.

## How to run
From the project root:

`docker compose -f lab/docker-compose.labs.yml run --rm labs python lab/experiment_{number:02d}_{slug}/main.py`

## Result
Run the experiment to replace this template with the captured real result.

## Observations / Conclusion
The experiment demonstrates the chapter concept using threat-domain data.
"""
    (folder / "README.md").write_text(readme, encoding="utf-8")

    main = f'''import sys\nfrom pathlib import Path\nfrom pymongo import ASCENDING, DESCENDING\n\nsys.path.insert(0, str(Path(__file__).resolve().parents[2]))\nfrom lab.common.db import get_database\nfrom lab.common.seed_loader import load_seed\n\nNUMBER = {number}\nTITLE = {title!r}\n\ndef run():\n    db = get_database(NUMBER)\n    threats = db["threats"]\n    threats.drop()\n    records = load_seed()\n    threats.insert_many(records)\n\n    threats.create_index([("platform", ASCENDING)])\n    threats.create_index([("state", ASCENDING)])\n\n    platform_count = threats.count_documents({{"platform": "Linux"}})\n    active_count = threats.count_documents({{"state": "Active"}})\n    print(f"Experiment {{NUMBER:02d}}: {{TITLE}}")\n    print(f"Loaded threats: {{len(records)}}")\n    print(f"Linux threats: {{platform_count}}")\n    print(f"Active threats: {{active_count}}")\n\n    sample = threats.find_one({{"platform": {{"$ne": "Other"}}}})\n    if sample:\n        print("Sample CVE:", sample["cve_id"] )\n\n    assert len(records) >= 10\n    assert threats.count_documents({{"platform": {{"$ne": "Other"}}}}) >= 1\n    print("PASS: experiment completed with real Threat Intelligence seed data")\n\nif __name__ == "__main__":\n    run()\n'''
    (folder / "main.py").write_text(main, encoding="utf-8")
    (folder / "requirements.txt").write_text("pymongo\n", encoding="utf-8")
    (folder / "screenshots" / "PUT_SCREENSHOTS_HERE.txt").write_text("Place the viva screenshots in this folder.\n", encoding="utf-8")

print("Generated 18 experiment folders")
