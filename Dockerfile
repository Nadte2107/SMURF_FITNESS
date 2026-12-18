FROM python:3.11-slim
ENV PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY deployment/requirements.txt /app/deployment/requirements.txt
RUN pip install --no-cache-dir -r deployment/requirements.txt
COPY analysis /app/analysis
COPY camera /app/camera
COPY core /app/core
COPY deployment /app/deployment
RUN python deployment/restore_assets.py
EXPOSE 10000
CMD ["sh", "-c", "uvicorn deployment.remote_app:app --host 0.0.0.0 --port ${PORT:-10000}"]
