FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
RUN mkdir -p /app/output
ENV PYTHONPATH=/app
COPY pipeline.py ./
COPY data/ data/
COPY expected/ expected/
COPY tests/ tests/
CMD ["python", "pipeline.py"]
