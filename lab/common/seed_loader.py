import json
from pathlib import Path


def load_seed():
    """Load the committed offline Threat Intelligence seed data."""
    path = Path(__file__).resolve().parents[2] / "data" / "seed_threats.json"
    return json.loads(path.read_text(encoding="utf-8"))
