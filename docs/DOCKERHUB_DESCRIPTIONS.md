# Docker Hub Descriptions

Name: Mohammed Faizan Mukheemulla | USN: 24BTRCL121
Course: 23CSE528: NoSQL Database using MongoDB | Faculty: Sujeet S Jagtap

## threat-intel-ollama

A Docker-packaged pre-trained Ollama server containing llama3.2:3b and nomic-embed-text. It is not trained or fine-tuned by the student. The application uses a custom Threat Intelligence system prompt and MongoDB RAG pipeline.

Run:

```powershell
docker compose -f docker-compose.hub.yml up
```

## threat-intel-backend

FastAPI backend for Threat Intelligence RAG, streaming chat, MongoDB session memory, metrics, health, and rate limiting.

## threat-intel-frontend

Streamlit chat frontend with platform and threat-state filters, quick questions, source records, and monitoring details.

## threat-intel-labs

Python runtime containing the 18 MongoDB Threat Intelligence lab experiments.
