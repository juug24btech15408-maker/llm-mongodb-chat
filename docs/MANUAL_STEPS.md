# Manual Steps

## GitHub Models token (optional)
GitHub Models was retired on July 30, 2026. Do not add a token unless GitHub releases a replacement service and the endpoint is updated.

## Screenshots
Save these images in `docs/screenshots/`:
1. Chat UI screenshot.
2. Sidebar showing saved conversations.
3. MongoDB Compass view of `chatapp.messages`.

## Ollama model fallback
If `llama3.2:3b` fails, set `MODEL_NAME=llama3.2:1b` in `.env` and run `ollama pull llama3.2:1b`.

## Docker Desktop
If Docker Desktop is not running, open Docker Desktop from the Start menu and wait until the engine reports it is running.
