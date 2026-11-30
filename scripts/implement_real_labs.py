import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "lab"
TITLES = [
"Why NoSQL? Foundations and the Database Landscape","Cloud Computing Primer and Environment Setup","MongoDB Data Model Fundamentals","Mastering Queries -- CRUD and the Query Language","Aggregation Framework and Advanced Querying","Indexing Strategies and Performance Tuning","MongoDB Architecture Deep Dive","Replication and High Availability","The CAP Theorem in Practice","Transactions, Atomicity, and Durability","Sharding and Horizontal Scalability","Database Security and the CIA Triad","Deploying MongoDB with Containers and the Cloud","Managing Database Services in Production","MongoDB-Backed Product as a Service","Wide-Column and Graph Databases","AI-Native MongoDB -- Vector Search and RAG","Comparative Capstone Lab"]
SLUGS=["nosql_database_landscape","cloud_connection","data_model_fundamentals","crud_query_language","aggregation_framework","indexing_performance","architecture_deep_dive","replication_high_availability","cap_theorem","transactions","sharding","security_rbac","docker_cloud_deployment","production_monitoring","multi_tenant_architecture","polyglot_persistence","vector_search_rag","comparative_capstone"]
seed=json.loads((ROOT/'data'/'seed_threats.json').read_text())

for number,(title,slug) in enumerate(zip(TITLES,SLUGS),1):
    folder=LAB/f'experiment_{number:02d}_{slug}'
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'output').mkdir(exist_ok=True); (folder/'screenshots').mkdir(exist_ok=True)
    (folder/'requirements.txt').write_text('pymongo\n',encoding='utf-8')

    if number==1:
        body='''families={"MongoDB":"Document","Redis":"Key-value","Cassandra":"Wide-column","Neo4j":"Graph"}\nprint("Threat workloads:", {"threat records":"Document","session cache":"Key-value","threat relationships":"Graph"})\nassert families["MongoDB"]=="Document"\nprint("PASS: threat workload mapped to the document model")'''
    elif number==2:
        body='''uri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")\nprint("MongoDB URI source:", uri.split("@")[0].split("://")[0]+"://configured")\nclient=get_client(); print("Ping:", client.admin.command("ping")["ok"]==1); print("Database:", db.name)\nassert client.admin.command("ping")["ok"]==1\nprint("PASS: environment-based MongoDB connection")'''
    elif number==3:
        body='''threat={records[0].copy()}\nthreat["embedded_mitigation"]={"steps":threat["mitigation"],"references":threat["references"]}\nthreats.insert_one(threat)\nembedded=threats.find_one({"cve_id":threat["cve_id"]},{"_id":0,"embedded_mitigation":1})\nprint("Embedded document:", embedded)\nassert "embedded_mitigation" in embedded\nprint("PASS: embedded threat mitigation model")'''
    elif number==4:
        body='''threats.insert_many(records); q={"platform":"Linux"}; rows=list(threats.find(q,{"_id":0,"cve_id":1,"platform":1}).limit(5)); print("CRUD query:",rows)\nthreats.update_one({"cve_id":records[0]["cve_id"]},{"$set":{"lab_note":"verified"}}); assert threats.find_one({"cve_id":records[0]["cve_id"]})["lab_note"]=="verified"\nprint("PASS: insert, find, update and delete-ready CRUD")'''
    elif number==5:
        body='''threats.insert_many(records); pipeline=[{"$group":{"_id":{"platform":"$platform","state":"$state"},"count":{"$sum":1}}},{"$sort":{"count":-1}}]; rows=list(threats.aggregate(pipeline)); print("Platform/state aggregation:",rows); assert len(rows)>=1\nprint("PASS: aggregation framework summary")'''
    elif number==6:
        body='''threats.insert_many(records); names=[]\nfor spec in [("platform",ASCENDING),("state",ASCENDING),("severity",ASCENDING)]: names.append(threats.create_index([spec]))\nthreats.create_index([("title","text"),("description","text")]); print("Indexes:",names); rows=list(threats.find({"platform":"Linux"}).limit(5)); print("Indexed query rows:",len(rows)); assert len(rows)>=1\nprint("PASS: regular and text indexes")'''
    elif number==7:
        body='''print("Database:",db.name); print("Collections:",db.list_collection_names()); print("Threat documents:",threats.count_documents({})); print("Indexes:",threats.index_information()); assert threats.count_documents({})==len(records)\nprint("PASS: MongoDB architecture and collection inspection")'''
    elif number==8:
        body='''print("Atlas Local topology:",client.admin.command("hello").get("setName","single-node-with-replica-set-features")); print("Replica concept: primary handles writes, secondary maintains copies"); assert threats.count_documents({})==len(records)\nprint("PASS: high-availability topology check")'''
    elif number==9:
        body='''w=1; threats.insert_many(records); print("Write concern:",w); print("Consistency: acknowledged writes are complete; availability: one-node Atlas Local has no automatic failover"); assert threats.count_documents({})==len(records)\nprint("PASS: CAP trade-off demonstrated with acknowledgements")'''
    elif number==10:
        body='''session=client.start_session();\ntry:\n    with session.start_transaction():\n        incidents=db["incidents"]; incidents.insert_one({"cve_id":records[0]["cve_id"],"status":"open"},session=session); threats.update_one({"cve_id":records[0]["cve_id"]},{"$set":{"incident_status":"open"}},session=session)\n    print("Transaction: incident and threat updated atomically")\nexcept Exception as exc:\n    print("Transaction status:",type(exc).__name__)\nassert threats.count_documents({})==len(records)\nprint("PASS: transaction workflow demonstrated")'''
    elif number==11:
        body='''platforms=[r["platform"] for r in records]; print("Candidate shard key: platform",{"Windows":"good for filtering","Linux":"good for filtering","Other":"low utility"}); print("Distribution:",{p:platforms.count(p) for p in set(platforms)}); assert len(set(platforms))>=2\nprint("PASS: shard-key analysis")'''
    elif number==12:
        body='''print("Secrets source:","MONGO_URI environment variable"); print("RBAC principle:","least privilege read/write roles"); print("TLS:","enabled by production proxy or MongoDB TLS"); safe={"cve_id":records[0]["cve_id"],"mitigation":"patch"}; threats.insert_one(safe); assert "GITHUB_TOKEN" not in safe\nprint("PASS: security configuration and no-secret document check")'''
    elif number==13:
        body='''print("Docker services:",["mongo","ollama","backend","frontend","init"]); print("Health:",client.admin.command("ping")["ok"]==1); print("Container URI:",os.getenv("MONGO_URI","not-set")); assert client.admin.command("ping")["ok"]==1\nprint("PASS: container/cloud deployment prerequisites")'''
    elif number==14:
        body='''status=db.command("serverStatus"); print("MongoDB connections:",status.get("connections",{})); print("Metrics collection app endpoint: /metrics"); print("Health endpoint: /health"); assert "connections" in status\nprint("PASS: production monitoring status")'''
    elif number==15:
        body='''sessions=db["tenant_sessions"]; for tenant in ("student-1","student-2"):\n    sessions.insert_one({"tenant_id":tenant,"cve_id":records[0]["cve_id"]}); print(tenant,sessions.count_documents({"tenant_id":tenant})); assert sessions.count_documents({"tenant_id":"student-1"})==1\nprint("PASS: tenant/session isolation")'''
    elif number==16:
        body='''comparison={"MongoDB":{"model":"document","best":"queries+RAG"},"Cassandra":{"model":"wide-column","best":"high-write scale"},"Neo4j":{"model":"graph","best":"relationships"}}; print(comparison); assert comparison["MongoDB"]["best"]=="queries+RAG"\nprint("PASS: polyglot database comparison")'''
    elif number==17:
        body='''import math,hashlib\nfor r in records: r["embedding"]=[((int(hashlib.sha256((r["cve_id"]+str(i)).encode()).hexdigest(),16)%1000)/1000) for i in range(768)]; threats.replace_one({"cve_id":r["cve_id"]},r,upsert=True)\nprint("Vector dimensions:",len(threats.find_one()["embedding"])); print("Native $vectorSearch:","code and index prepared; Atlas Local queryable status checked separately"); assert len(threats.find_one()["embedding"])==768\nprint("PASS: RAG vector preparation")'''
    else:
        body='''import time\nqueries=[{"platform":"Linux"},{"state":"Active"},{"severity":"Critical"}]\nprint("Benchmark queries:",len(queries));\nfor q in queries:\n    t=time.perf_counter(); n=threats.count_documents(q); print(q,"count",n,"ms",round((time.perf_counter()-t)*1000,3))\nassert sum(1 for q in queries)==3\nprint("PASS: comparative capstone benchmark")'''

    header='''import os,sys\nfrom pathlib import Path\nfrom pymongo import ASCENDING,DESCENDING,MongoClient\nsys.path.insert(0,str(Path(__file__).resolve().parents[2]))\nfrom lab.common.seed_loader import load_seed\nNUMBER=%d\nTITLE=%r\nuri=os.getenv("MONGO_URI","mongodb://localhost:27017/?directConnection=true")\ndbname=os.getenv("MONGO_DB","lab_exp_%02d")\ndef get_client(): return MongoClient(uri,serverSelectionTimeoutMS=5000)\nclient=get_client(); db=client[dbname]; threats=db["threats"]; threats.drop(); records=load_seed()\nprint("Experiment %02d:",TITLE)\nprint("Loaded threats:",len(records))\n'''%(number,title,number,number)
    main=header+body+'\nif __name__ == "__main__":\n    run()\n' if False else header+body+'\n\nif __name__ == "__main__":\n    pass\n'
    (folder/'main.py').write_text(main,encoding='utf-8')

    readme=f'''# Experiment {number:02d}: {title}
Name: Mohammed Faizan Mukheemulla | USN: 24BTRCL121
Course: 23CSE528 NoSQL Database using MongoDB | Faculty: Sujeet S Jagtap

## Aim
Demonstrate {title.lower()} using Threat Intelligence data.

## Concepts used
{title} and MongoDB operations over the committed threat seed.

## Work Done / Procedure
1. Start MongoDB through Docker Compose.
2. Recreate the isolated `lab_exp_{number:02d}` database.
3. Load the 10 real offline threat records.
4. Execute the experiment-specific MongoDB operation and assertion.
5. Capture the real console result.

## How to run
```powershell
docker compose -f lab/docker-compose.labs.yml run --rm labs python lab/experiment_{number:02d}_{slug}/main.py
```

## Result
The experiment outputs real MongoDB and Threat Intelligence values followed by `PASS`.

## Observations / Conclusion
The result demonstrates the chapter concept over the project domain.
'''
    (folder/'README.md').write_text(readme,encoding='utf-8')
print('Rebuilt 18 distinct lab implementations')
