FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt /tmp/requirements.txt
RUN pip install --timeout 300 --retries 10 --no-cache-dir -r /tmp/requirements.txt
COPY frontend/app.py /app/app.py
CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0", "--server.port", "8501"]
