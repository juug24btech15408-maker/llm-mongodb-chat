FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir pymongo
COPY lab /app/lab
COPY data /app/data
CMD ["python", "lab/experiment_01_nosql_database_landscape/main.py"]
