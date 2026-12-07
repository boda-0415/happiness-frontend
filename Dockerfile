
FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .

RUN python -m pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY api_client.py .
COPY dashboard.py .

EXPOSE 8501

ENTRYPOINT ["python", "-m", "streamlit", "run", "app.py"]

CMD ["--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]
