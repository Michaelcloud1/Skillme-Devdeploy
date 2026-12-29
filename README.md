# DevDeploy - Notes API

A lightweight Flask REST API built as part of the SkillMe DevOps Internship Week 1 assignment.

## Features

- Welcome endpoint
- In-memory notes collection
- Health-check endpoint
- Docker containerization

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