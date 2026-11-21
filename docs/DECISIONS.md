# Decisions

- Ollama is the default provider.
- GitHub Models was checked on 2026-11-21 and found to be retired as of 2026-07-30. The provider code remains switchable for compatibility, but no GitHub benchmark or token instructions should imply that the service is available.
- Docker Desktop could not be launched in the first automatic attempt if its executable was missing or the daemon was unavailable; local Docker mode remains the fallback.
