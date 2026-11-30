from pathlib import Path
from dotenv import load_dotenv
import os

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

MONGODB_URI = os.getenv("MONGODB_URI", os.getenv("MONGO_URI", "mongodb://localhost:27017/?directConnection=true"))
MONGODB_DB = os.getenv("MONGODB_DB", "chatapp")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODEL_NAME = os.getenv("MODEL_NAME", "llama3.2:3b")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama").lower()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
GITHUB_MODEL = os.getenv("GITHUB_MODEL", "openai/gpt-4.1-mini")
GITHUB_MODELS_URL = os.getenv("GITHUB_MODELS_URL", "https://models.github.ai/inference")
HISTORY_MESSAGES = int(os.getenv("HISTORY_MESSAGES", "10"))
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "You are a cautious threat-intelligence analyst. Answer only from the supplied threat records, provide the state, severity, platform, source and date, include mitigation steps and reference links, and say when no data is available. Never invent CVE IDs.")
