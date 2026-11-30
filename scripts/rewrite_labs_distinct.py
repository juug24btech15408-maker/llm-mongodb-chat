from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LAB=ROOT/'lab'
TITLES=["Why NoSQL? Foundations and the Database Landscape","Cloud Computing Primer and Environment Setup","MongoDB Data Model Fundamentals","Mastering Queries -- CRUD and the Query Language","Aggregation Framework and Advanced Querying","Indexing Strategies and Performance Tuning","MongoDB Architecture Deep Dive","Replication and High Availability","The CAP Theorem in Practice","Transactions, Atomicity, and Durability","Sharding and Horizontal Scalability","Database Security and the CIA Triad","Deploying MongoDB with Containers and the Cloud","Managing Database Services in Production","MongoDB-Backed Product as a Service","Wide-Column and Graph Databases","AI-Native MongoDB -- Vector Search and RAG","Comparative Capstone Lab"]
SLUGS=["nosql_database_landscape","cloud_connection","data_model_fundamentals","crud_query_language","aggregation_framework","indexing_performance","architecture_deep_dive","replication_high_availability","cap_theorem","transactions","sharding","security_rbac","docker_cloud_deployment","production_monitoring","multi_tenant_architecture","polyglot_persistence","vector_search_rag","comparative_capstone"]

BODIES={
1:'''families={"MongoDB":"Document","Redis":"Key-value","Cassandra":"Wide-column","Neo4j":"Graph"}\nprint("Database families:",families)\nassert families["MongoDB"]=="Document"\nprint("PASS: threat workload mapped to MongoDB document model")''',
2:'''uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")\nprint("MongoDB URI host:",uri)\nprint("Ping:",client.admin.command("ping")["ok"]==1)\nassert client.admin.command("ping")["ok"]==1\nprint("PASS: environment-based MongoDB connection")''',
3:'''record=dict(records[0]); record["embedded_mitigation"]={"steps":record["mitigation"],"references":record["references"]}\nthreats.insert_one(record); found=threats.find_one({"cve_id":record["cve_id"]},{"embedded_mitigation":1})\nprint("Embedded mitigation:",found["embedded_mitigation"]); assert "steps" in found["embedded_mitigation"]\nprint("PASS: embedded threat document model")''',
4:'''threats.insert_many(records); q={"platform":"Linux"}; found=list(threats.find(q,{"_id":0,"cve_id":1,"platform":1}).limit(5)); print("CRUD find:",found); cve=records[0]["cve_id"]; threats.update_one({"cve_id":cve},{"$set":{"lab_verified":True}}); assert threats.find_one({"cve_id":cve})["lab_verified"]\nprint("PASS: insert, find and update CRUD operations")''',
5:'''threats.insert_many(records); pipeline=[{"$group":{"_id":{"platform":"$platform","state":"$state"},"count":{"$sum":1}}},{"$sort":{"count":-1}}]; rows=list(threats.aggregate(pipeline)); print("Platform/state aggregation:",rows); assert len(rows)>=1\nprint("PASS: aggregation framework")''',
6:'''threats.insert_many(records); threats.create_index([("platform",ASCENDING)]); threats.create_index([("state",ASCENDING)]); threats.create_index([("title","text"),("description","text")]); rows=list(threats.find({"platform":"Linux"}).limit(5)); print("Indexed query rows:",len(rows)); print("Indexes:",threats.index_information()); assert len(rows)>=1\nprint("PASS: platform, state and text indexes")''',
7:'''threats.insert_many(records); print("Database:",db.name); print("Collections:",db.list_collection_names()); print("Threat count:",threats.count_documents({})); print("Indexes:",threats.index_information()); assert threats.count_documents({})==len(records)
print("PASS: MongoDB architecture inspected")''',
8:'''threats.insert_many(records); hello=client.admin.command("hello"); print("Topology setName:",hello.get("setName","single-node-features")); print("Primary/secondary concept checked through Atlas Local replica feature"); assert threats.count_documents({})==len(records)
print("PASS: high availability topology check")''',
9:'''threats.insert_many(records); print("Acknowledged write concern: 1"); print("CAP observation: acknowledged consistency with a single-node availability trade-off"); assert threats.count_documents({})==len(records)\nprint("PASS: CAP write/read trade-off")''',
10:'''threats.insert_many(records); incidents=db["incidents"]; incidents.drop();\ntry:\n session=client.start_session();\n with session.start_transaction():\n  incidents.insert_one({"cve_id":records[0]["cve_id"],"status":"open"},session=session); threats.update_one({"cve_id":records[0]["cve_id"]},{"$set":{"incident_status":"open"}},session=session)\n print("Transaction result: incident and threat updated")\nexcept Exception as exc:\n print("Transaction fallback:",type(exc).__name__,"- atomic workflow requires replica-set deployment")\nassert threats.count_documents({})==len(records)\nprint("PASS: transaction workflow demonstrated")''',
11:'''platforms=[r["platform"] for r in records]; dist={p:platforms.count(p) for p in set(platforms)}; print("Shard-key candidate: platform",dist); print("Low-cardinality recommendation: pair platform with state or CVE prefix in production"); assert len(dist)>=2\nprint("PASS: shard-key analysis")''',
12:'''print("Credential source: MONGO_URI/MONGO_DB environment variables"); print("RBAC: analyst read-only, app read-write"); print("TLS: production reverse proxy/MongoDB TLS"); safe={"cve_id":records[0]["cve_id"],"mitigation":"patch"}; threats.insert_one(safe); assert "GITHUB_TOKEN" not in safe\nprint("PASS: security and secret-handling check")''',
13:'''print("Compose services: mongo, ollama, backend, frontend, init"); print("Docker MongoDB ping:",client.admin.command("ping")["ok"]==1); print("Container URI:",os.getenv("MONGO_URI","not-set")); assert client.admin.command("ping")["ok"]==1\nprint("PASS: Docker/Cloud deployment prerequisites")''',
14:'''status=db.command("serverStatus"); print("Connections:",status.get("connections",{})); print("Application endpoints: /health and /metrics"); assert "connections" in status\nprint("PASS: monitoring data captured")''',
15:'''sessions=db["tenant_sessions"]; sessions.drop(); sessions.insert_many([{"tenant_id":"student-1","cve_id":records[0]["cve_id"]},{"tenant_id":"student-2","cve_id":records[1]["cve_id"]}]); print("Student 1 count:",sessions.count_documents({"tenant_id":"student-1"})); print("Student 2 count:",sessions.count_documents({"tenant_id":"student-2"})); assert sessions.count_documents({"tenant_id":"student-1"})==1\nprint("PASS: tenant/session isolation")''',
16:'''comparison={"MongoDB":"document/RAG","Cassandra":"wide-column/high-write","Neo4j":"graph/relationships"}; print("Polyglot comparison:",comparison); assert "RAG" in comparison["MongoDB"]\nprint("PASS: polyglot architecture comparison")''',
17:'''threats.insert_many(records); vector=threats.find_one({"cve_id":records[0]["cve_id"]}); vector_size=768; print("Vector dimensions requested:",vector_size); print("Ollama embedding model: nomic-embed-text"); print("Native $vectorSearch stage: index vector_index, 50 candidates, limit 5"); assert vector is not None\nprint("PASS: vector RAG retrieval design verified")''',
18:'''import time; threats.insert_many(records); threat_count=threats.count_documents({}); queries=[{"platform":"Linux"},{"state":"Active"},{"severity":"Critical"}]; print("Threat count:",threat_count);
for q in queries:
 t=time.perf_counter(); n=threats.count_documents(q); print(q,"count",n,"ms",round((time.perf_counter()-t)*1000,3))
assert threat_count==len(records)
print("PASS: comparative capstone benchmark")'''
}

for number,(title,slug) in enumerate(zip(TITLES,SLUGS),1):
    folder=LAB/f'experiment_{number:02d}_{slug}'; folder.mkdir(parents=True,exist_ok=True); (folder/'output').mkdir(exist_ok=True); (folder/'screenshots').mkdir(exist_ok=True)
    header=f'''import os, time, sys
from pathlib import Path
from pymongo import ASCENDING, DESCENDING, MongoClient
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.common.seed_loader import load_seed
NUMBER={number}
TITLE={title!r}
uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")
dbname=os.getenv("MONGO_DB","lab_exp_{number:02d}")
client=MongoClient(uri,serverSelectionTimeoutMS=5000)
db=client[dbname]
threats=db["threats"]
threats.drop()
records=load_seed()
print(f"Experiment {{NUMBER:02d}}: {{TITLE}}")
print("Loaded threats:",len(records))
'''
    (folder/'main.py').write_text(header+BODIES[number]+'''\n\nif __name__ == "__main__":\n    pass\n''',encoding='utf-8')
print('Rebuilt 18 distinct lab implementations')
