import json
import requests
from .config import *

def stream_reply(messages):
    """Stream a reply. Ollama is the default; GitHub Models is optional but was retired in July 2026."""
    if LLM_PROVIDER == "github":
        if not GITHUB_TOKEN:
            yield "Hosted model is not configured. Add GITHUB_TOKEN and switch LLM_PROVIDER=github, or use Ollama."
            return
        return _stream_github(messages)
    yield from _stream_ollama(messages)

def _stream_ollama(messages):
    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/chat",
            json={"model": MODEL_NAME, "messages": messages, "stream": True},
            stream=True,
            timeout=(10, 300),
        )
        response.raise_for_status()
        for line in response.iter_lines():
            if not line:
                continue
            try:
                data = json.loads(line)
                part = data.get("message", {}).get("content", "")
                if part:
                    yield part
            except json.JSONDecodeError:
                continue
    except requests.RequestException as exc:
        yield "Local model error: Ollama is unavailable or could not load the model."

def _stream_github(messages):
    """Kept for compatibility, but GitHub Models is retired and is not currently reachable."""
    url = GITHUB_MODELS_URL.rstrip("/") + "/chat/completions"
    headers = {"Authorization": f"Bearer {GITHUB_TOKEN}", "Content-Type": "application/json"}
    payload = {"model": GITHUB_MODEL, "messages": messages, "stream": True}
    try:
        response = requests.post(url, headers=headers, json=payload, stream=True, timeout=(10, 300))
        if response.status_code in (429, 403):
            yield "Hosted model limit reached. Please switch to Ollama in .env."
            return
        response.raise_for_status()
        for line in response.iter_lines():
            if not line:
                continue
            text = line.decode("utf-8")
            if text.startswith("data:"):
                text = text[5:].strip()
            if text in ("", "[DONE]"):
                continue
            try:
                choice = json.loads(text)["choices"][0]
                delta = choice.get("delta", {})
                part = delta.get("content", "")
                if part:
                    yield part
            except (json.JSONDecodeError, KeyError, IndexError):
                continue
    except requests.RequestException:
        yield "Hosted model error: the service is unavailable. Switch to Ollama."
