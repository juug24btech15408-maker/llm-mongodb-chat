from pathlib import Path
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[1] / "docs" / "diagrams"
OUT.mkdir(parents=True, exist_ok=True)

def save(boxes, title, filename, arrows=True):
    fig, ax = plt.subplots(figsize=(12, 3.8))
    ax.set_xlim(0, len(boxes)); ax.set_ylim(0, 1); ax.axis('off')
    for i, text in enumerate(boxes):
        ax.text(i + 0.5, 0.5, text, ha='center', va='center', bbox=dict(boxstyle='round,pad=0.5', fc='#dbeafe', ec='#2563eb'), fontsize=10)
        if arrows and i < len(boxes)-1:
            ax.annotate('', xy=(i+0.95,0.5), xytext=(i+0.58,0.5), arrowprops=dict(arrowstyle='->', lw=2, color='#334155'))
    fig.suptitle(title)
    fig.tight_layout(); fig.savefig(OUT/filename, dpi=180, bbox_inches='tight'); plt.close(fig)

save(["User", "Streamlit UI", "FastAPI", "MongoDB", "Ollama / SLM"], "System Architecture", "architecture.png")
save(["Save user message", "Load history", "Build prompt", "Stream Ollama reply", "Save assistant reply", "Auto-title chat", "Return tokens"], "Chat Request Flow", "chat_flow.png")
save(["Tokens", "Embedding", "Positional info", "Self-attention", "Feed-forward", "Repeat × N", "Softmax", "Next token"], "Transformer Generation", "transformer_block.png")
save(["conversations\n_id, title, times", "One-to-many relationship", "messages\nconversation_id, role, content, model"], "MongoDB Schema", "mongodb_schema.png")
save(["Docker Compose", "MongoDB service", "FastAPI service", "Streamlit service", "Ollama host"], "Docker Deployment", "deployment.png")
save(["Predict token", "Append token", "Repeat until stop", "Display stream"], "Autoregressive Generation Loop", "generation_loop.png")
print(f"Created diagrams in {OUT}")
