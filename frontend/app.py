import os
import uuid
import requests
import streamlit as st

BACKEND = os.getenv("BACKEND_URL", "http://localhost:8000")
st.set_page_config(page_title="Threat Intelligence Chat Assistant", page_icon="🛡️", layout="wide")

st.sidebar.title("Threat filters")
platform = st.sidebar.selectbox("Platform", ["All", "Windows", "Linux", "macOS", "Android", "iOS"])
state = st.sidebar.selectbox("Threat state", ["All", "Anticipated", "Active", "Evolving", "Resolved"])

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("New conversation"):
    st.session_state.session_id = str(uuid.uuid4())
    st.session_state.messages = []

st.sidebar.subheader("Quick questions")
quick = None
if st.sidebar.button("Show active threats"):
    quick = f"What are the active threats for {platform if platform != 'All' else 'all platforms'}?"
if st.sidebar.button("What should I patch first?"):
    quick = "What should I patch first? Give severity and mitigation steps."
if st.sidebar.button("How do I mitigate Log4Shell?"):
    quick = "How do I mitigate CVE-2021-44228 Log4Shell?"

try:
    health = requests.get(f"{BACKEND}/health", timeout=3).json()
except requests.RequestException:
    health = {"mongodb": False, "llm": False}

st.title("Threat Intelligence Chat Assistant")
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message.get("sources"):
            with st.expander("Sources"):
                for source in message["sources"]:
                    st.write(f"{source['cve_id']} — {source['title']} — {source['state']}")

prompt = st.chat_input("Ask about a platform threat") or quick
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        box = st.empty()
        reply = ""
        sources = []
        try:
            with requests.post(f"{BACKEND}/chat", json={"session_id": st.session_state.session_id,
                "message": prompt, "platform": platform, "state": state}, stream=True, timeout=300) as response:
                if response.status_code == 429:
                    box.error("Rate limit reached. Wait one minute before trying again.")
                else:
                    response.raise_for_status()
                    for chunk in response.iter_content(chunk_size=None):
                        if chunk:
                            reply += chunk.decode("utf-8", errors="replace")
                            box.write(reply)
        except requests.RequestException:
            box.error("The backend or local Ollama model is unavailable.")
        if reply:
            st.session_state.messages.append({"role": "assistant", "content": reply, "sources": sources})

try:
    metrics = requests.get(f"{BACKEND}/metrics", timeout=3).json()
    stats = requests.get(f"{BACKEND}/stats", timeout=3).json()
except requests.RequestException:
    metrics = {"request_count": 0, "error_rate": 0}
    stats = {"by_platform_state": [], "top_active": []}

st.sidebar.markdown("### Monitoring")
st.sidebar.write(f"Requests: {metrics.get('request_count', 0)}")
st.sidebar.write(f"Error rate: {metrics.get('error_rate', 0)}")
st.sidebar.write(f"P95 latency: {metrics.get('p95_latency_ms', 0)} ms")
st.sidebar.write(f"Tokens: {metrics.get('total_tokens', 0)}")
if health.get("mongodb"):
    st.sidebar.success("MongoDB healthy")
else:
    st.sidebar.error("MongoDB unavailable")
if health.get("llm"):
    st.sidebar.success("Ollama reachable")
else:
    st.sidebar.error("Ollama unavailable")
