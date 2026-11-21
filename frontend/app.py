import os
import requests
import streamlit as st

BACKEND = os.getenv("BACKEND_URL", "http://localhost:8000")
st.set_page_config(page_title="MongoDB Chat", page_icon="💬", layout="wide")

st.sidebar.title("Chats")
if st.sidebar.button("➕ New chat", use_container_width=True):
    response = requests.post(f"{BACKEND}/conversations", timeout=5)
    response.raise_for_status()
    st.session_state.conversation_id = response.json()["id"]
    st.session_state.messages = []

try:
    conversations = requests.get(f"{BACKEND}/conversations", timeout=5).json()
except requests.RequestException:
    conversations = []
    st.error("Backend is not running. Start it on http://localhost:8000.")

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None

for conversation in conversations:
    label = conversation["title"][:35]
    if st.sidebar.button(label, key=conversation["_id"], use_container_width=True):
        st.session_state.conversation_id = conversation["_id"]
        st.session_state.messages = requests.get(f"{BACKEND}/conversations/{conversation['_id']}/messages", timeout=5).json()

if st.session_state.conversation_id:
    if st.sidebar.button("🗑️ Delete current chat", use_container_width=True):
        requests.delete(f"{BACKEND}/conversations/{st.session_state.conversation_id}", timeout=5)
        st.session_state.conversation_id = None
        st.session_state.messages = []

st.title("LLM / SLM Chat")
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask something...")
if prompt:
    if not st.session_state.conversation_id:
        created = requests.post(f"{BACKEND}/conversations", timeout=5).json()
        st.session_state.conversation_id = created["id"]
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        box = st.empty()
        reply = ""
        try:
            with requests.post(f"{BACKEND}/conversations/{st.session_state.conversation_id}/chat",
                               json={"message": prompt}, stream=True, timeout=300) as response:
                response.raise_for_status()
                for chunk in response.iter_content(chunk_size=None):
                    if chunk:
                        text = chunk.decode("utf-8", errors="replace")
                        reply += text
                        box.write(reply)
        except requests.RequestException:
            reply = "Could not reach the backend or the model."
            box.error(reply)
    st.session_state.messages = requests.get(f"{BACKEND}/conversations/{st.session_state.conversation_id}/messages", timeout=5).json()

try:
    health = requests.get(f"{BACKEND}/health", timeout=2).json()
    status = "🟢 Backend healthy" if health.get("mongodb") else "🔴 MongoDB unavailable"
except requests.RequestException:
    status = "🔴 Backend offline"
st.caption(f"{status}  |  Ollama: llama3.2:3b")
