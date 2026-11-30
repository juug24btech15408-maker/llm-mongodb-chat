FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --timeout 300 --retries 10 --no-cache-dir -r /app/requirements.txt
COPY backend /app/backend
COPY data /app/data
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
