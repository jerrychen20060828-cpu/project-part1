FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt pipeline.py ./
COPY data/ data/
COPY expected/ expected/
COPY tests/ tests/
CMD ["python", "pipeline.py"]
