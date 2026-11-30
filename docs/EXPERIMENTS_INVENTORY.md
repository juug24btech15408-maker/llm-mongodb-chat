# 18-Experiment Inventory

Name: Mohammed Faizan Mukheemulla | USN: 24BTRCL121
Course: 23CSE528 NoSQL Database using MongoDB | Faculty: Sujeet S Jagtap

Source: `https://github.com/sujeetjagtap/NoSQL-Databases-using-MongoDB`

The faculty repository provides 36 labs across 18 chapters. This project maps Exercise 1 through Exercise 18 to those chapter themes over the Threat Intelligence application.

| No. | Title | Source chapter/files | Threat-application task | MongoDB features | Infrastructure |
|---:|---|---|---|---|---|
| 1 | Why NoSQL? Foundations and the Database Landscape | `chapter-01/` | Classify threat stores and map threat, chat, and graph workloads | Document/database comparison | None |
| 2 | Cloud Computing Primer and Environment Setup | `chapter-02/` | Connect the app to local MongoDB and optional Atlas | PyMongo, CRUD, DBaaS | Docker or Atlas |
| 3 | MongoDB Data Model Fundamentals | `chapter-03/` | Model threats with embedded mitigations/references and linked incidents | Embedded/reference documents, BSON, validation | MongoDB |
| 4 | Mastering Queries -- CRUD and the Query Language | `chapter-04/` | Query, insert, update, and upsert threat records | CRUD, filters, bulk operations | MongoDB |
| 5 | Aggregation Framework and Advanced Querying | `chapter-05/` | Summarize threats by platform, state, month, and severity | `$group`, `$match`, `$lookup` | MongoDB |
| 6 | Indexing Strategies and Performance Tuning | `chapter-06/` | Index platform, state, CVE, severity, and text fields | Single/compound/text indexes, explain | MongoDB |
| 7 | MongoDB Architecture Deep Dive | `chapter-07/` | Inspect storage, working set, and the threat schema design | Collections, working set, schema architecture | MongoDB |
| 8 | Replication and High Availability | `chapter-08/` | Demonstrate local replica-set behavior for threat data | Replica set, failover concepts | Atlas Local or 3-node replica set |
| 9 | CAP Theorem in Practice | `chapter-09/` | Measure write concern and discuss availability/consistency trade-offs | Write concern, read preference | Replica set |
| 10 | Transactions, Atomicity, and Durability | `chapter-10/` | Atomically add an incident and update its matching threat | Multi-document transactions | Replica set |
| 11 | Sharding and Horizontal Scalability | `chapter-11/` | Evaluate platform/state shard-key choices for threat volume | Shard-key analysis, shard simulation | Optional sharded cluster |
| 12 | Database Security and the CIA Triad | `chapter-12/` | Use environment secrets, RBAC, TLS guidance, and field redaction | Users, roles, views, TLS | MongoDB auth/TLS |
| 13 | Deploying MongoDB with Containers and the Cloud | `chapter-13/` | Deploy the full Threat Intelligence stack in Docker Compose | Compose, healthchecks, volumes | Docker / optional Atlas |
| 14 | Managing Database Services in Production | `chapter-14/` | Capture health, latency, request/error metrics, and backup/restore | Server status, profiler, metrics | MongoDB and app |
| 15 | Designing and Architecting a MongoDB-Backed Product as a Service | `chapter-15/` | Separate users/sessions and demonstrate tenant isolation | Tenant/session fields, indexes | MongoDB |
| 16 | Wide-Column and Graph Databases -- Cassandra and Neo4j | `chapter-16/` | Compare alternative stores for threat analytics and relationships | MongoDB vs Cassandra/Neo4j architectural comparison | None or optional Neo4j |
| 17 | AI-Native MongoDB -- Vector Search and RAG Foundations | `chapter-17/` | Chunk, embed, vector-search, and retrieve threat passages | Embeddings, vector index, `$vectorSearch`, RAG | Ollama, Atlas Local |
| 18 | Comparative Capstone Lab | `chapter-18/` | Benchmark threat queries and produce a final comparative report | CRUD, aggregation, indexing, retrieval, Docker | MongoDB and Docker |
