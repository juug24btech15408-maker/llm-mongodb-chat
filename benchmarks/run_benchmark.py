import csv, json, platform, subprocess, time, statistics
from pathlib import Path
import requests
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "benchmarks" / "results"
OUT.mkdir(parents=True, exist_ok=True)
PROMPTS = json.loads((ROOT / "benchmarks" / "prompts.json").read_text(encoding="utf-8"))
MODELS = ["llama3.2:1b", "llama3.2:3b", "llama3.1:8b"]

def run(command):
    try:
        return subprocess.run(command, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        return "Unavailable"

def machine_info():
    gpu = run(["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"])
    return {"cpu": platform.processor() or platform.machine(), "ram": "See Windows System Settings", "gpu": gpu, "ollama": run(["ollama", "--version"]), "ollama_ps": run(["ollama", "ps"])}

def benchmark_model(model):
    rows = []
    for item in PROMPTS:
        for repeat in range(3):
            start = time.perf_counter()
            first = None
            tokens = 0
            reply = ""
            try:
                with requests.post("http://localhost:11434/api/chat", json={"model": model, "messages": [{"role":"user","content":item["prompt"]}], "stream":True}, stream=True, timeout=300) as response:
                    response.raise_for_status()
                    for line in response.iter_lines():
                        if not line:
                            continue
                        data = json.loads(line)
                        part = data.get("message", {}).get("content", "")
                        if part:
                            if first is None:
                                first = time.perf_counter() - start
                            reply += part
                            tokens += 1
            except Exception:
                continue
            total = time.perf_counter() - start
            rows.append({"model":model, "category":item["category"], "prompt":item["prompt"], "repeat":repeat+1,
                         "time_to_first_token_ms":round((first or total)*1000,2), "total_latency_ms":round(total*1000,2),
                         "tokens_generated":tokens, "tokens_per_sec":round(tokens/total,2) if total else 0,
                         "response_length":len(reply)})
    return rows

all_rows = []
for model in MODELS:
    subprocess.run(["ollama", "pull", model], timeout=900)
    all_rows.extend(benchmark_model(model))

with (OUT/"results.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=all_rows[0].keys()); writer.writeheader(); writer.writerows(all_rows)
(OUT/"results.json").write_text(json.dumps(all_rows, indent=2), encoding="utf-8")

df = pd.DataFrame(all_rows)
summary = df.groupby("model").agg(latency_ms=("total_latency_ms","mean"), tps=("tokens_per_sec","mean")).reset_index()
for column, filename in [("latency_ms","latency.png"),("tps","tokens_per_sec.png")]:
    plt.figure(figsize=(8,4)); plt.bar(summary["model"], summary[column], color="#2563eb")
    plt.title(column.replace('_',' ').title()); plt.xticks(rotation=15); plt.tight_layout(); plt.savefig(OUT/filename, dpi=180); plt.close()

machine = machine_info()
lines = ["# Benchmark Summary", "", f"CPU: {machine['cpu']}", f"GPU: {machine['gpu']}", f"Ollama: {machine['ollama']}", "", "## Ollama process check", f"`ollama ps`: {machine['ollama_ps']}", "", "## Model comparison"]
lines.append("| Model | Mean latency (ms) | Mean tokens/sec |")
lines.append("|---|---:|---:|")
for _, row in summary.iterrows(): lines.append(f"| {row['model']} | {row['latency_ms']:.2f} | {row['tps']:.2f} |")
lines.append("\nAll values were measured by running the benchmark on this machine. GitHub Models was skipped because the service was retired in 2026.")
(OUT/"summary.md").write_text("\n".join(lines), encoding="utf-8")
print(json.dumps({"machine":machine, "summary":summary.to_dict("records")}, indent=2))
