# DevDeploy - Notes API

A Flask REST API developed as part of the SkillMe DevOps Internship, progressing from a basic Dockerized application in Week 1 to a PostgreSQL-backed application managed with Docker Compose in Week 2.

## Features

- Flask REST API
- Create and retrieve notes
- PostgreSQL database integration
- Persistent data storage using Docker volumes
- Docker containerization
- Multi-container orchestration with Docker Compose
- Database health checks and connection retries
- Environment-based configuration

## Technology Stack

- Python 3.14
- Flask 3.1
- Docker
- Git and GitHub

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/notes` | Returns all notes |
| GET | `/health` | Returns application health |

## Run Locally

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the application

```bash
python app.py
```

Visit http://localhost:8000.

## Run with Docker

### Build the image

```bash
docker build -t devdeploy .
```

### Start the container

```bash
docker run -d --name devdeploy-app -p 8000:8000 devdeploy
```

### Test the endpoints

```bash
curl http://localhost:8000/
curl http://localhost:8000/notes
curl http://localhost:8000/health
```

### View logs

```bash
docker logs devdeploy-app
```

### Check running containers

```bash
docker ps
```

### Stop and remove the container

```bash
docker stop devdeploy-app
docker rm devdeploy-app
```

## Project Structure

```text
Skillme DevDeploy/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Notes

The notes are stored in memory and reset when the application restarts. No database is configured.

## Learning Outcomes

- Git version control and commits
- Flask REST API development
- Docker image creation
- Docker container deployment
- Port mapping
- Container logging

---

Built as part of the SkillMe DevOps Internship - Week 1.

## Week 2: Flask + PostgreSQL with Docker Compose

### Overview

The DevDeploy Notes API now uses PostgreSQL to persist notes instead of storing them temporarily in application memory.

Docker Compose manages two services:

- **app:** Flask REST API running on port `8000`.
- **db:** PostgreSQL 16 database with persistent storage.

### Technologies

- Python and Flask
- PostgreSQL 16
- Psycopg 3
- Docker
- Docker Compose

### Environment Setup

Create your local environment file from the example:

```bash
cp .env.example .env
```

Update `.env` with your local database credentials if necessary.

**Never commit `.env` to GitHub.**

### Run the Application

Build and start both services:

```bash
docker compose up --build -d
```

Check service status:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs app
```

Stop the services:

```bash
docker compose down
```

The PostgreSQL named volume is preserved when running `docker compose down`. Notes remain available when the services are started again.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Application health status |
| GET | `/notes` | Retrieve all saved notes |
| POST | `/notes` | Create a new note |

### Create a Note

Example request:

```bash
curl -X POST http://localhost:8000/notes \
-H "Content-Type: application/json" \
-d '{"content":"My first persistent note"}'
```

Retrieve notes:

```bash
curl http://localhost:8000/notes
```

### Database Persistence

PostgreSQL data is stored in a Docker named volume called `postgres_data`.

This allows notes to survive container removal and recreation, provided the volume is not deleted.

### Database Startup and Health Checks

Docker Compose uses a PostgreSQL health check with `pg_isready`.

The Flask application depends on the database becoming healthy before starting and also includes connection retry logic during database initialization.

### Security

Database credentials are loaded through environment variables.

The local `.env` file is excluded from Git, while `.env.example` provides a safe configuration template for other developers.


## Week 3: Automated Testing & CI with GitHub Actions

This week, DevDeploy was upgraded with automated testing, code quality checks, and a multi-stage Docker build.

### What was implemented

- Added automated API tests using pytest.
- Added input validation to reject empty and invalid notes with HTTP 400.
- Configured Ruff for Python linting.
- Created a GitHub Actions CI workflow.
- Configured CI to run on every push and pull request.
- Added automated Docker image building to the CI pipeline.
- Converted the Dockerfile to a multi-stage build.

### Running tests locally

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run automated tests:

```bash
python -m pytest -v
```

Run lint checks:

```bash
python -m ruff check .
```

### Docker

Build the application image:

```bash
docker build -t devdeploy-optimized .
```

Start the application and PostgreSQL:

```bash
docker compose up -d
```

### CI Status

[![DevDeploy CI](https://github.com/Michaelcloud1/Skillme-Devdeploy/actions/workflows/ci.yml/badge.svg)](https://github.com/Michaelcloud1/Skillme-Devdeploy/actions/workflows/ci.yml)

### Docker Image Comparison

| Build | Content size | Disk usage |
|---|---:|---:|
| Original single-stage | 50.1 MB | 205 MB |
| Optimized multi-stage | 50.1 MB | 205 MB |

The multi-stage build separates dependency installation from the production image. In this project, the measured image size remained the same.

### Technologies

Python · Flask · PostgreSQL · Docker · Docker Compose · Pytest · Ruff · GitHub Actions
