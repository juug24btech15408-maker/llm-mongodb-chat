# Docker for Beginners

Docker is a shipping container for software. It packages the app, its libraries, database, and model so it can run consistently.

- **Image:** recipe for a running application.
- **Container:** a running instance made from an image.
- **Volume:** persistent storage, such as a USB stick for MongoDB data.
- **Compose:** one file that starts several containers together.

## Six commands

```powershell
docker compose up --build
docker compose down
docker compose down -v
docker compose logs -f backend
docker ps
docker compose -f lab/docker-compose.labs.yml run --rm labs python lab/experiment_01_name/main.py
```

Use `down -v` only when you intentionally want to delete saved MongoDB data.
