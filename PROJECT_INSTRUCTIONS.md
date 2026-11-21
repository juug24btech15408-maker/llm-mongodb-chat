# PROJECT_INSTRUCTIONS.md

> **For the AI coding agent (GitHub Copilot Agent mode in VS Code).**
> Read this whole file first, then execute it from top to bottom.

---

## 0. HOW YOU MUST BEHAVE (READ FIRST)

1. **Work autonomously.** Do NOT ask for permission, confirmation, or clarification. When something is ambiguous, pick the most sensible default from this file, note the decision in `docs/DECISIONS.md`, and continue.
2. **Run every terminal command yourself** (create folders, create venv, install packages, run tests, run git). Approve/continue your own steps.
3. **Fix your own errors.** If a command or test fails, read the error, fix it, retry. Try at least 3 different fixes before using a fallback listed in this file.
4. **Only stop and tell the user** for things that truly need a human: logging in to GitHub, signing up for an account, installing software that needs admin rights you do not have, or physical actions (printing, binding). For each such item, write exact click-by-click steps into `docs/MANUAL_STEPS.md` and keep going with everything else.
5. **The user is a beginner** in programming, GitHub and MongoDB. So:
   - Keep code simple, readable, and commented in plain English.
   - Prefer a few small files over clever abstractions.
   - Never use advanced patterns when a simple one works.
6. **Never invent results.** All numbers in the report (latency, tokens/sec, etc.) must come from actually running the benchmark script on this machine. If something could not be run, say so in the report honestly.
7. **Never invent references.** Cite only the well-known sources listed in Section 9.
8. **Environment:** Windows, VS Code, PowerShell. Use PowerShell syntax and Windows-safe paths (`\` or `pathlib`). Do not use bash-only commands.
9. At the end, run the **Final Checklist (Section 12)** and report what is done and what is left for the user.

---

## 1. WHAT THE PROJECT IS

**Title:** *Building and Deploying an LLM/SLM-Backed Chat Application on MongoDB*

**Important:** We are **NOT training a language model from scratch.** We **use a pre-trained Small Language Model (SLM)**, run it locally, wrap it in a chat application, and **store all conversations in MongoDB**. "Deploying" means the app runs end-to-end on a machine (locally and via Docker Compose) and can be started with one command.

**What the finished product does:**
- A web chat page where the user types a message and gets a streamed reply from a local SLM.
- Every conversation and message is saved in MongoDB.
- The user can see past conversations in a sidebar, reopen them, start a new one, and delete one.
- The model gets the recent conversation history from MongoDB as context, so it "remembers" the chat.
- A benchmark script measures speed/quality and produces charts for the report.
- Two printable reports (lab report + mini project report) are generated as `.docx` files.

---

## 2. TECH STACK (USE EXACTLY THIS)

| Part | Choice | Why |
|---|---|---|
| Language | Python 3.11 or newer | Simple, beginner friendly |
| SLM runtime | **Ollama** (local, free) | Easiest way to run small models on Windows |
| Default model | `llama3.2:3b` | Small (an SLM), good quality, fast. The machine has an **NVIDIA RTX 4060 (8 GB VRAM)**, so Ollama will use the GPU automatically. If the 3B model errors, fall back to `llama3.2:1b` |
| Optional second provider | **GitHub Models** (hosted API, free tier) | The user has the GitHub Student plan. Used as a switchable alternative backend and as a "large hosted model" comparison. **Ollama stays the default** (see Section 5.8) |
| Database | **MongoDB** (Community, via Docker) | Required by the topic |
| DB driver | `pymongo` | Official, simple |
| Backend | **FastAPI** + `uvicorn` | Simple REST API with streaming |
| Frontend | **Streamlit** (`st.chat_message`, `st.chat_input`) | Chat UI in ~100 lines of Python, no JavaScript |
| Config | `.env` file via `python-dotenv` | Keeps settings out of code |
| Tests | `pytest` | Basic automated tests |
| Containers | Docker + Docker Compose | One-command deployment |
| Report files | `python-docx` + `matplotlib` | Pure Python, no extra binaries needed |

Pin nothing exotic. Use the latest stable versions available from PyPI and record them in `requirements.txt`.

---

## 3. PREREQUISITES: CHECK AND INSTALL

Run these checks yourself in the PowerShell terminal and install whatever is missing (use `winget` where possible):

```powershell
python --version
git --version
docker --version
ollama --version
```

- **Python missing:** `winget install Python.Python.3.12`
- **Git missing:** `winget install Git.Git`
- **Ollama missing:** `winget install Ollama.Ollama`
- **Docker:** already installed on this machine. Just make sure Docker Desktop is running (`docker info`); if it is not, start it with `Start-Process "C:\Program Files\Docker\Docker\Docker Desktop.exe"` and wait until `docker info` works
- **GitHub CLI (optional):** `winget install GitHub.cli`

After installing Ollama, pull the model:

```powershell
ollama pull llama3.2:3b
```

**MongoDB fallback order (use the first that works):**
1. Docker: `docker run -d --name mongo -p 27017:27017 -v mongo_data:/data/db mongo:7`
2. Local install: `winget install MongoDB.Server`
3. MongoDB Atlas free tier: write click-by-click signup steps into `docs/MANUAL_STEPS.md` and make the app read the connection string from `MONGODB_URI` in `.env`.

---

## 4. REPOSITORY STRUCTURE (CREATE EXACTLY THIS)

Create the project in the folder that is currently open in VS Code.

```
llm-mongodb-chat/
├── README.md                    # Main GitHub page (see Section 8)
├── PROJECT_INSTRUCTIONS.md      # This file (keep it in the repo)
├── .gitignore
├── .env.example                 # Template settings (committed)
├── .env                         # Real settings (NOT committed)
├── requirements.txt
├── docker-compose.yml
├── backend/
│   ├── Dockerfile
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app and routes
│   │   ├── config.py            # Reads .env
│   │   ├── db.py                # MongoDB connection and helper functions
│   │   ├── llm.py               # Talks to Ollama (streaming)
│   │   └── schemas.py           # Request/response models
│   └── tests/
│       ├── test_db.py
│       └── test_api.py
├── frontend/
│   ├── Dockerfile
│   └── app.py                   # Streamlit chat UI
├── benchmarks/
│   ├── prompts.json             # 10-15 test prompts
│   ├── run_benchmark.py         # Measures latency and tokens/sec
│   └── results/                 # Generated CSV, JSON, PNG charts
├── lab/
│   ├── README.md                # How the lab section is organised
│   ├── experiments.yaml         # List of lab experiments (see Section 7)
│   └── experiment_01/           # One folder per experiment (template only)
│       ├── README.md
│       └── main.py
├── scripts/
│   ├── make_diagrams.py         # Draws block diagrams as PNG
│   ├── build_mini_project_report.py
│   └── build_lab_report.py
├── docs/
│   ├── BEGINNER_GUIDE.md        # Plain-English explanation for the user
│   ├── VIVA_QA.md               # Likely presentation questions and answers
│   ├── DECISIONS.md             # Decisions you made on your own
│   ├── MANUAL_STEPS.md          # Things only the user can do
│   ├── GITHUB_STEPS.md          # Step-by-step GitHub guide
│   ├── report_config.yaml       # Front page details (placeholders)
│   ├── diagrams/                # Generated PNG diagrams
│   └── reports/                 # Generated .docx reports
```

---

## 5. BUILD THE APPLICATION

### 5.1 Environment setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and retry.

`requirements.txt` must contain at least: `fastapi`, `uvicorn[standard]`, `pymongo`, `python-dotenv`, `requests` (or `httpx`), `streamlit`, `pydantic`, `pytest`, `python-docx`, `matplotlib`, `pyyaml`, `pandas`.

`.env.example` (copy to `.env`):

```
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB=chatapp
OLLAMA_URL=http://localhost:11434
MODEL_NAME=llama3.2:3b
LLM_PROVIDER=ollama
GITHUB_TOKEN=
GITHUB_MODEL=openai/gpt-4.1-mini
GITHUB_MODELS_URL=https://models.github.ai/inference
HISTORY_MESSAGES=10
SYSTEM_PROMPT=You are a helpful, concise assistant.
BACKEND_URL=http://localhost:8000
```

### 5.2 MongoDB design

Database: `chatapp`. Two collections.

**`conversations`**
```
{ _id: ObjectId, title: str, created_at: datetime, updated_at: datetime }
```

**`messages`**
```
{ _id: ObjectId, conversation_id: ObjectId, role: "user" | "assistant",
  content: str, model: str, created_at: datetime,
  latency_ms: int | null, tokens_generated: int | null }
```

Indexes: `messages` on `(conversation_id, created_at)`; `conversations` on `updated_at` descending.

`db.py` must expose simple functions: `create_conversation()`, `list_conversations()`, `get_messages(conversation_id)`, `add_message(...)`, `rename_conversation(...)`, `delete_conversation(conversation_id)` (also deletes its messages).

### 5.3 Backend API (FastAPI)

| Method | Route | Purpose |
|---|---|---|
| GET | `/health` | Checks that MongoDB and Ollama are reachable |
| POST | `/conversations` | Create a new conversation |
| GET | `/conversations` | List conversations (newest first) |
| GET | `/conversations/{id}/messages` | All messages in a conversation |
| DELETE | `/conversations/{id}` | Delete conversation and messages |
| POST | `/conversations/{id}/chat` | Send a user message, **stream** the model reply, then save it |

**Chat flow (implement exactly):**
1. Save the user message to MongoDB.
2. Load the last `HISTORY_MESSAGES` messages from MongoDB.
3. Build the prompt: system prompt + history + new message.
4. Call Ollama `/api/chat` with `stream: true`. Stream tokens back to the client.
5. After the stream ends, save the full assistant reply with `latency_ms` and `tokens_generated`.
6. Auto-title a new conversation from the first user message (first ~40 characters).
7. Handle errors gracefully: if Ollama or MongoDB is down, return a clear JSON error, never crash.

### 5.4 Frontend (Streamlit)

`frontend/app.py`:
- Sidebar: "New chat" button, list of past conversations (click to open), delete button.
- Main area: chat history using `st.chat_message`, input with `st.chat_input`.
- Reply is shown token by token (streaming from the backend).
- Show a small footer with the model name and a green/red status for backend health.
- Friendly error message if the backend is not running.

### 5.5 Run and verify

Start everything and verify it works end to end, yourself:

```powershell
# Terminal 1
uvicorn backend.app.main:app --reload --port 8000
# Terminal 2
streamlit run frontend/app.py
```

Verification you must perform: create a conversation, send two messages, confirm the second answer uses context of the first, confirm both are stored in MongoDB, confirm deleting works. Fix anything broken.

### 5.6 Tests

- `test_db.py`: create/list/add/delete work (use a separate test database name such as `chatapp_test`, and clean it afterwards).
- `test_api.py`: `/health`, create, list, delete. Mock the Ollama call so tests run fast.
- Run `pytest` and make sure everything passes.

### 5.7 Docker Compose deployment

`docker-compose.yml` with three services: `mongo` (image `mongo:7`, named volume), `backend` (FastAPI), `frontend` (Streamlit). Ollama stays on the Windows host, so the backend container reaches it at `http://host.docker.internal:11434`. Use environment variables so the same code works locally and in Docker.

Goal: `docker compose up --build` starts the whole app, with the UI at `http://localhost:8501`. Test it. If Docker cannot be used on this machine, document that in `docs/DECISIONS.md` and `docs/MANUAL_STEPS.md`, and state in the README that the local run method is the primary one.

### 5.8 Switchable provider: Ollama (default) or GitHub Models (optional)

The user has the GitHub Student plan and may want to use GitHub's hosted models. **Keep Ollama as the default and primary provider** (it works offline, has no rate limits, runs on the user's RTX 4060, and is the real "SLM deployment" the topic asks for). Add GitHub Models as a second provider that is selected only by `LLM_PROVIDER=github` in `.env`.

Implementation rules:
- `llm.py` has one function, `stream_reply(messages)`, that picks the provider from `LLM_PROVIDER`. Nothing else in the app (database, API, UI) may know which provider is used.
- The GitHub provider calls the OpenAI-compatible chat completions endpoint under `GITHUB_MODELS_URL` (default `https://models.github.ai/inference`, path `/chat/completions`) with `Authorization: Bearer <GITHUB_TOKEN>`, `stream: true`, and model IDs in the `publisher/name` format (e.g. `openai/gpt-4.1-mini`). Before coding it, check the current GitHub Models documentation or catalog to confirm the endpoint and an available low-tier model ID, and use what is current if it differs from this file. Record this in `docs/DECISIONS.md`.
- Free usage is **rate limited** (per minute and per day, and per-request token caps). Handle HTTP 429 and 403 gracefully: show a clear message in the UI ("hosted model limit reached, switch to local"), never crash. Optionally fall back to Ollama automatically.
- The token is a **secret**: read only from `.env`, never log it, never commit it, never put it in docker-compose.yml directly (pass it via `env_file`). If `GITHUB_TOKEN` is empty, the app must work normally with Ollama.
- Store the provider and model name in each message document (`model` field already exists; use `"github:<model>"` or `"ollama:<model>"`).
- In `docs/MANUAL_STEPS.md`, write beginner steps for the user to create the token: GitHub, Settings, Developer settings, Personal access tokens, Fine-grained tokens, new token, with the **Models: Read-only** permission, then paste it into `.env` as `GITHUB_TOKEN=`. Note that the token must never be shared or pushed to GitHub.
- Add one test for the provider switch (mocked HTTP), and mention in the README how to switch providers.

---

## 6. BENCHMARK (REAL RESULTS FOR THE REPORT)

Create `benchmarks/prompts.json` with 10-15 prompts across categories: general knowledge, summarisation, reasoning, simple coding, and a multi-turn follow-up.

`benchmarks/run_benchmark.py` must, for each prompt, run the model through the real backend and record: time to first token, total latency, tokens generated, tokens per second, and response length. Run each prompt 3 times. Save:
- `benchmarks/results/results.csv` and `results.json`
- `benchmarks/results/latency.png` (bar chart) and `tokens_per_sec.png` (bar chart)
- A short `benchmarks/results/summary.md` with mean and standard deviation, plus the machine details (CPU, RAM, GPU if detectable, model name, Ollama version).

**Model comparison (do this, the GPU can handle it):** run the same benchmark for three models and add a comparison chart and table: `llama3.2:1b`, `llama3.2:3b` (default) and `llama3.1:8b` (a 4-bit 8B model fits in 8 GB VRAM; it is the "larger model" reference, the 1B and 3B are the SLMs). Pull them automatically; do not ask. **If `GITHUB_TOKEN` is set in `.env`, also benchmark the GitHub-hosted model** (keep to the free limits: run it once per prompt, with pauses between requests, and handle 429 errors by waiting and retrying) and add it to the comparison as a "hosted large model" row, with a note that its latency includes network time. If no token is set, skip it silently and do not mention it as missing in the report. Run `nvidia-smi` before the benchmark and record the GPU name, VRAM and driver version in `summary.md`. Also confirm the model is actually running on the GPU (`ollama ps` should show GPU) and note it in the report.

Also capture **MongoDB measurements**: average time to insert a message and to load the last 10 messages (run 100 times). Save as `benchmarks/results/db_timing.json`.

Take **no screenshots yourself**; list in `docs/MANUAL_STEPS.md` which screenshots the user should take and where to put them (`docs/screenshots/`): chat UI, sidebar with history, MongoDB Compass view of stored messages.

---

## 7. LAB EXPERIMENTS (TEMPLATE ONLY)

The assignment says the lab report must contain, for each experiment, headings including **Work Done / Procedure** and **Result** (the full heading list is in the college instructions; the user will add the exact experiments).

**Do not invent lab experiments.** Instead:
1. Create `lab/experiments.yaml` with this template (the user or a later instruction will fill it):

```yaml
experiments:
  - number: 1
    title: "TO BE FILLED"
    aim: ""
    work_done: ""
    result: ""
```

2. Create `lab/experiment_01/` with a `README.md` and `main.py` placeholder, and a `lab/README.md` explaining how to add more experiment folders.
3. Write `scripts/build_lab_report.py` so that it reads `lab/experiments.yaml` and the front page details, and builds `docs/reports/Lab_Report.docx` with: front page, index, then one section per experiment with headings **Aim, Work Done / Procedure, Result** (and any extra heading listed in the YAML). **No code inside the report**; only text, diagrams and illustrations.
4. Run it once on the template to confirm it works.

---

## 8. GITHUB

### 8.1 README.md (main page of the repo)

Include: project title, one-paragraph summary, features, architecture diagram (embed `docs/diagrams/architecture.png`), tech stack, prerequisites, **step-by-step setup for Windows**, how to run (local and Docker), project structure, how to run tests and benchmarks, results summary (link to `benchmarks/results/summary.md`), lab section pointer, limitations, future work, and licence (MIT).

### 8.2 .gitignore

Must ignore: `.venv/`, `__pycache__/`, `.env`, `*.pyc`, `.pytest_cache/`, `*.log`, `.DS_Store`. **Keep** `docs/reports/*.docx`, `docs/diagrams/*.png` and `benchmarks/results/*` committed. **Never commit `.env`** or any secret.

### 8.3 Git commands (do these yourself)

```powershell
git init
git branch -M main
git add .
git commit -m "Initial project structure"
```

Make **small, meaningful commits** as you finish each stage (e.g. "Add MongoDB layer", "Add FastAPI backend", "Add Streamlit UI", "Add benchmarks", "Add reports"). Do not make one giant commit.

### 8.4 Pushing to GitHub

- If `gh` (GitHub CLI) is installed and logged in (`gh auth status`): run `gh repo create llm-mongodb-chat --public --source=. --remote=origin --push`.
- Otherwise: do **not** get stuck. Finish all local commits and write `docs/GITHUB_STEPS.md` with beginner-level click-by-click steps: create a GitHub account, create an empty public repo called `llm-mongodb-chat`, then the exact commands:
  ```powershell
  git remote add origin https://github.com/<USERNAME>/llm-mongodb-chat.git
  git push -u origin main
  ```
  including how to log in when prompted (browser sign-in via Git Credential Manager), and how to fix the common errors ("remote origin already exists", "authentication failed").
- After a successful push, put the repo link into `docs/report_config.yaml` under `github_link`.

---

## 9. MINI PROJECT REPORT

Generate `docs/reports/Mini_Project_Report.docx` using `scripts/build_mini_project_report.py` (python-docx). **Rules from the college (must follow):**
- **NO programming code anywhere in the report.** Only written explanation, descriptions, diagrams and illustrations.
- A proper **front page** with: Student Name, Faculty Name, Subject Name, Report Title, GitHub link (if applicable). Read these from `docs/report_config.yaml` (create with placeholders):

```yaml
student_name: "YOUR NAME HERE"
faculty_name: "FACULTY NAME HERE"
subject_name: "SUBJECT NAME HERE"
report_title: "Building and Deploying an LLM/SLM-Backed Chat Application on MongoDB"
github_link: "GITHUB LINK HERE"
```

- The document must look print-ready for **spiral binding**: A4, left margin 3.5 cm (extra space for the binding), other margins 2.5 cm, Times New Roman 12 pt, 1.5 line spacing, justified body text, page numbers in the footer, numbered headings, figure captions ("Figure 1: ..."), table captions.
- Write it in clear, simple, academic English, about 12-18 pages including figures.

**Required sections, in this order:**
1. Front page
2. Table of contents
3. Abstract (150-200 words)
4. Introduction (background on LLMs and SLMs, why local SLMs, why a database for chat memory, problem statement)
5. Literature Review (see references below; compare LLMs vs SLMs, cloud vs local deployment, SQL vs NoSQL for chat data)
6. Objectives (4-6 clear bullet points)
7. Proposed Methodology / Implementation (system architecture, tech stack and why each was chosen, MongoDB schema explained in words and a table, chat request flow, how context/history is built, how streaming works, how the SLM works: tokenization, transformer attention, next-token prediction, quantization, all explained in plain words, deployment with containers)
8. Results (real benchmark numbers from `benchmarks/results/`, tables and charts, observations about speed, quality and database timing, and a short test-case table showing functional tests passed)
9. Conclusion
10. Future Work (e.g. retrieval-augmented generation over documents, user login, larger models and GPU deployment, fine-tuning, multi-user scaling, MongoDB Atlas Vector Search)
11. References

**Relevant LLM/SLM algorithm descriptions and block diagrams** (required by the assignment). Generate as PNG with `scripts/make_diagrams.py` using matplotlib (boxes and arrows, clean, labelled), save into `docs/diagrams/`, and insert into the report:
1. `architecture.png`: User → Streamlit UI → FastAPI → (MongoDB, Ollama/SLM)
2. `chat_flow.png`: the 7-step chat flow from Section 5.3
3. `transformer_block.png`: tokens → embedding → positional info → (self-attention → feed-forward) × N → softmax → next token
4. `mongodb_schema.png`: the two collections and their relationship
5. `deployment.png`: Docker Compose services and the Ollama host connection
6. `generation_loop.png`: autoregressive generation (predict token → append → repeat until stop)

**References: use ONLY these (do not add others, do not fabricate):**
- Vaswani et al., "Attention Is All You Need", NeurIPS 2017.
- Brown et al., "Language Models are Few-Shot Learners" (GPT-3), NeurIPS 2020.
- Touvron et al., "LLaMA: Open and Efficient Foundation Language Models", 2023.
- Touvron et al., "Llama 2: Open Foundation and Fine-Tuned Chat Models", 2023.
- Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", NeurIPS 2020.
- Abdin et al., "Phi-3 Technical Report", Microsoft, 2024.
- Official documentation: MongoDB Manual; FastAPI; Streamlit; Ollama; Docker.

Format references in a consistent style (IEEE-like) with the documentation entries as "Accessed: <today's date>" with their official site names (no made-up URLs; only the main official domains: mongodb.com, fastapi.tiangolo.com, streamlit.io, ollama.com, docker.com).

After generating, **open the .docx structure programmatically to verify**: no code blocks, all six figures present, front page fields present, page margins correct. Fix problems.

---

## 10. BEGINNER DOCUMENTS (FOR THE USER)

The user has never used GitHub or MongoDB and is not strong at programming and must present this project. So write these, in very simple English with analogies:

**`docs/BEGINNER_GUIDE.md`** covering:
- What an LLM and an SLM are (and that we did not train one, we used one)
- What Ollama does
- What MongoDB is, what a database/collection/document is, with an analogy, and a screenshot-free guide to viewing data with MongoDB Compass (install steps via `winget install MongoDB.Compass.Full`)
- What an API is, what FastAPI does, what Streamlit does
- What Git and GitHub are (save points vs online storage), and the 5 commands used (`add`, `commit`, `push`, `pull`, `status`)
- What Docker is in two paragraphs
- How to start and stop the app, every command, one per line
- A "what to do if something breaks" table (Ollama not running, MongoDB not running, port already in use, model not found)
- A file-by-file explanation of what each code file does (3-4 lines each)

**`docs/VIVA_QA.md`**: at least 30 likely questions and short answers a faculty member might ask in the project presentation, grouped by: LLM/SLM basics, the architecture, MongoDB, FastAPI/Streamlit, deployment, results, limitations, and "why did you choose X over Y".

---

## 11. CODE QUALITY RULES

- Every function gets a one-line docstring in plain English.
- Handle errors with clear messages; no bare `except:`.
- No hard-coded secrets or URLs in code; everything comes from `.env`.
- Keep each file under ~250 lines.
- Use type hints where they help readability.
- Run `python -m compileall backend frontend benchmarks scripts` at the end to catch syntax errors.

---

## 12. FINAL CHECKLIST (VERIFY, THEN REPORT)

Verify each item yourself and fix failures before finishing:

- [ ] Ollama running with the model pulled; a reply can be generated
- [ ] MongoDB running; data visible in `chatapp.messages`
- [ ] Backend starts; `/health` returns OK
- [ ] Streamlit UI works: new chat, streaming reply, history sidebar, delete
- [ ] Conversation context works across turns
- [ ] `pytest` passes
- [ ] `docker compose up --build` works (or fallback documented)
- [ ] Benchmark ran; CSV, JSON, charts and `summary.md` exist; DB timing saved
- [ ] All six diagrams exist in `docs/diagrams/`
- [ ] `Mini_Project_Report.docx` built, with all sections, no code, spiral-bind margins
- [ ] `Lab_Report.docx` template builds
- [ ] `README.md`, `BEGINNER_GUIDE.md`, `VIVA_QA.md`, `DECISIONS.md`, `MANUAL_STEPS.md`, `GITHUB_STEPS.md` written
- [ ] `.env` is NOT tracked by git (`git ls-files | Select-String ".env"` shows only `.env.example`)
- [ ] Git commits made in stages; push done, or steps documented

**Final message to the user must list:**
1. What was built and how to start it (exact commands).
2. What the user still has to do by hand (from `docs/MANUAL_STEPS.md`): fill name/faculty/subject/GitHub link in `docs/report_config.yaml` and re-run the report scripts, fill lab experiments, take screenshots, push to GitHub if not done, print and spiral-bind both reports.
3. Any decisions or fallbacks used.
