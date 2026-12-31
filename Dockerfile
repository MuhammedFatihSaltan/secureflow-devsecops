# DEMO-2: Trivy Konteyner Zafiyet Testi (Sunum sonrasi geri alinacak)
FROM python:3.8-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    SECUREFLOW_HOST=0.0.0.0 \
    SECUREFLOW_PORT=8080
# NOSONAR

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --only-binary=:all: --require-hashes -r requirements.txt

COPY src/ ./src/
ENV PYTHONPATH=/app/src

USER root  # NOSONAR

EXPOSE 8080

CMD ["python", "-m", "secureflow.server"]
