# AI Coding Agent

AI Coding Agent is a FastAPI-based application that ingests GitHub repositories, builds a lightweight retrieval context, and can answer questions, suggest patches, and validate code changes. It is designed as a practical starter for building an AI coding assistant that can be run locally or deployed to a cloud platform.

## What it does
- Ingests repository content from GitHub URLs
- Builds a simple retrieval index over the repository text
- Answers repository-specific questions using the indexed context
- Suggests and applies simple code patches
- Validates code heuristics for placeholder or suspicious patterns
- Supports an LLM-backed chat flow when an API key is configured
- Includes Docker and CI scaffolding for deployment readiness

## Project structure
- app/main.py: FastAPI application entrypoint
- app/api/routes.py: API routes for health, ingest, ask, patch, validate, retrieve, and chat
- app/services: domain services for GitHub ingestion, retrieval, QA, patching, validation, and LLM calls
- app/models/schemas.py: request and response schemas
- tests/: regression tests for core services

## Prerequisites
- Python 3.11+
- pip
- Optional: Docker

## Local setup
1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

4. Create a local environment file

```bash
copy .env.example .env
```

5. Set the required environment variables in .env

```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4o-mini
```

6. Start the app

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

The API will be available at:
- http://127.0.0.1:8000/docs for Swagger UI
- http://127.0.0.1:8000/health for the health check

## Running tests
```bash
python -m unittest discover -s tests -v
```

## API overview
- GET /health: health status
- POST /api/v1/upload-repo: ingest a GitHub repository
- POST /api/v1/ask: answer a question from provided repository files
- POST /api/v1/agent: run the agent-style workflow
- POST /api/v1/patch: suggest or apply a patch
- POST /api/v1/validate: validate code text for common issues
- POST /api/v1/retrieve: retrieve relevant context
- POST /api/v1/chat: generate a chat-style answer using the LLM

## Docker
Build and run locally with Docker:

```bash
docker build -t ai-coding-agent .
docker run -p 8000:8000 --env-file .env ai-coding-agent
```

Or with Docker Compose:

```bash
docker compose up --build
```

## Deployment on Railway
Railway is a good fit because this app is already a FastAPI service with a simple container entrypoint.

### Steps
1. Push this repository to GitHub.
2. Create a new Railway project and connect the GitHub repository.
3. Set the following environment variables in Railway:
   - OPENAI_API_KEY
   - OPENAI_MODEL=gpt-4o-mini
4. Railway will build from the Dockerfile automatically.
5. The service port should be set to 8000.

### Recommended environment variables
```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4o-mini
```

## Alternative deployment options
- Render: good for containerized FastAPI services
- Fly.io: strong for simple Python services
- Heroku: possible but less preferred for new deployments

## Notes
- If no API key is configured, the app still runs and returns fallback responses.
- For production, consider replacing the in-memory retrieval layer with a persistent vector database later.
