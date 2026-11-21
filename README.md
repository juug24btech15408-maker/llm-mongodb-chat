# Building and Deploying an LLM/SLM-Backed Chat Application on MongoDB

This project provides a local chat application powered by an Ollama SLM and MongoDB conversation memory. A Streamlit page sends messages through FastAPI, streamed replies are shown in the browser, and every conversation is stored for later use.

## Features

- Streamed local model replies
- MongoDB conversation history and deletion
- Multi-turn conversation context
- Ollama provider with an optional compatibility provider switch
- Docker Compose deployment
- Benchmarks, diagrams, tests, and printable reports

## Architecture

![Architecture](docs/diagrams/architecture.png)

## Technology Stack

Python, FastAPI, Uvicorn, Streamlit, PyMongo, MongoDB, Ollama, Docker Compose, pytest, python-docx, and Matplotlib.

## Windows Setup

1. Install Python 3.12, Git, Docker Desktop, and Ollama.
2. Open the project folder in PowerShell.
3. Run `python -m venv .venv`.
4. Run `Set-ExecutionPolicy -Scope Process Bypass` if activation is blocked.
5. Run `.\.venv\Scripts\Activate.ps1`.
6. Run `pip install -r requirements.txt`.
7. Copy `.env.example` to `.env`.
8. Run `docker run -d --name mongo -p 27017:27017 -v mongo_data:/data/db mongo:7`.
9. Run `ollama pull llama3.2:3b`.

## Run Locally

Terminal 1: `uvicorn backend.app.main:app --reload --port 8000`

Terminal 2: `streamlit run frontend/app.py`

Open `http://localhost:8501`.

## Run with Docker Compose

Run `docker compose up --build`, then open `http://localhost:8501`. Ollama remains on the Windows host.

## Switch Providers

Set `LLM_PROVIDER=ollama` for the local default. GitHub Models was retired in July 2026, so hosted benchmarking is unavailable unless an official replacement endpoint is configured.

## Tests and Benchmarks

- `pytest -q backend/tests`
- `python scripts/make_diagrams.py`
- `python benchmarks/run_benchmark.py`
- `python scripts/build_lab_report.py`
- `python scripts/build_mini_project_report.py`

## Results

See `benchmarks/results/summary.md` after a real benchmark run.

## Lab Section

The `lab/` folder is a template. Fill in `lab/experiments.yaml` with college-approved experiment details.

## Limitations and Future Work

This is a local single-user prototype. Future work can add login, MongoDB Vector Search, retrieval-augmented generation, larger deployments, and more providers.

## Licence

MIT
