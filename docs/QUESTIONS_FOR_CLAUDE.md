# Open Questions

## Q1. Docker Hub username
- Why it matters: Docker Hub URLs and image names cannot be finalized without the account name.
- Assumed: use `docker info` to detect the username and prepare push scripts until login is available.
- Options: Docker Hub login and public repositories / continue without publishing.

## Q2. Exact 18-experiment numbering
- Why it matters: the faculty repository has 18 chapter themes and 36 lab activities.
- Assumed: map Exercise 1–18 to Chapter 1–18, as documented in `docs/EXPERIMENTS_INVENTORY.md`.
- Options: chapter mapping / different assignment-page exercise numbering.

## Q3. Docker model distribution
- Why it matters: model weights are large and licensing may require redistribution review.
- Assumed: package Ollama with pre-trained models, keep a model license notice, and do not claim fine-tuning.
- Options: Docker Hub model image / Ollama model downloads at runtime.
