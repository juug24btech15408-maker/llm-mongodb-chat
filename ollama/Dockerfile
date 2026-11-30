FROM ollama/ollama:latest
RUN ollama serve >/tmp/ollama.log 2>&1 & \
    for i in $(seq 1 60); do ollama list >/dev/null 2>&1 && break; sleep 2; done; \
    ollama pull llama3.2:3b; \
    ollama pull nomic-embed-text
COPY MODEL_LICENSE_NOTICE.md /MODEL_LICENSE_NOTICE.md
COPY Modelfile /Modelfile
EXPOSE 11434
