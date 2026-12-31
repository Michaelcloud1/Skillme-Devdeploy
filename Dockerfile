
# Stage 1: Install application dependencies
FROM python:3.12-slim AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# Stage 2: Production image
FROM python:3.12-slim AS production

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy installed application dependencies only
COPY --from=builder /install /usr/local

# Copy application code
COPY app.py .

EXPOSE 8000

CMD ["python", "app.py"]