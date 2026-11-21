from backend.app import llm

def test_ollama_provider(monkeypatch):
    monkeypatch.setattr(llm, "LLM_PROVIDER", "ollama")
    monkeypatch.setattr(llm.requests, "post", lambda *args, **kwargs: None)
    assert callable(llm.stream_reply)
