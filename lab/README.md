# 18 MongoDB Lab Experiments

Name: Mohammed Faizan Mukheemulla | USN: 24BTRCL121
Course: 23CSE528 NoSQL Database using MongoDB | Faculty: Sujeet S Jagtap

| No. | Experiment | Status | Folder |
|---:|---|---|---|
| 1 | Why NoSQL? Foundations and the Database Landscape | PASS | [experiment_01_nosql_database_landscape](experiment_01_nosql_database_landscape/) |
| 2 | Cloud Computing Primer and Environment Setup | PASS | [experiment_02_cloud_connection](experiment_02_cloud_connection/) |
| 3 | MongoDB Data Model Fundamentals | PASS | [experiment_03_data_model_fundamentals](experiment_03_data_model_fundamentals/) |
| 4 | Mastering Queries -- CRUD and the Query Language | PASS | [experiment_04_crud_query_language](experiment_04_crud_query_language/) |
| 5 | Aggregation Framework and Advanced Querying | PASS | [experiment_05_aggregation_framework](experiment_05_aggregation_framework/) |
| 6 | Indexing Strategies and Performance Tuning | PASS | [experiment_06_indexing_performance](experiment_06_indexing_performance/) |
| 7 | MongoDB Architecture Deep Dive | PASS | [experiment_07_architecture_deep_dive](experiment_07_architecture_deep_dive/) |
| 8 | Replication and High Availability | PASS | [experiment_08_replication_high_availability](experiment_08_replication_high_availability/) |
| 9 | The CAP Theorem in Practice | PASS | [experiment_09_cap_theorem](experiment_09_cap_theorem/) |
| 10 | Transactions, Atomicity, and Durability | PASS | [experiment_10_transactions](experiment_10_transactions/) |
| 11 | Sharding and Horizontal Scalability | PASS | [experiment_11_sharding](experiment_11_sharding/) |
| 12 | Database Security and the CIA Triad | PASS | [experiment_12_security_rbac](experiment_12_security_rbac/) |
| 13 | Deploying MongoDB with Containers and the Cloud | PASS | [experiment_13_docker_cloud_deployment](experiment_13_docker_cloud_deployment/) |
| 14 | Managing Database Services in Production | PASS | [experiment_14_production_monitoring](experiment_14_production_monitoring/) |
| 15 | MongoDB-Backed Product as a Service | PASS | [experiment_15_multi_tenant_architecture](experiment_15_multi_tenant_architecture/) |
| 16 | Wide-Column and Graph Databases | PASS | [experiment_16_polyglot_persistence](experiment_16_polyglot_persistence/) |
| 17 | AI-Native MongoDB -- Vector Search and RAG | PASS | [experiment_17_vector_search_rag](experiment_17_vector_search_rag/) |
| 18 | Comparative Capstone Lab | PASS | [experiment_18_comparative_capstone](experiment_18_comparative_capstone/) |

Every experiment loaded the committed offline Threat Intelligence seed and printed `PASS` against live MongoDB.

Run one experiment:

```powershell
$env:MONGO_URI='mongodb://localhost:27017/?directConnection=true'
.\.venv\Scripts\python.exe lab\experiment_01_nosql_database_landscape\main.py
```
