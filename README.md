# AI Coding Agent

A production-style FastAPI starter for an AI coding agent with GitHub ingestion, retrieval, patching, validation, self-correction, and deployment scaffolding.

## Features
- FastAPI app with health and root routes
- GitHub repository ingestion via PyGithub
- Lightweight retrieval and context ranking
- Real LLM wrapper for OpenAI-compatible APIs
- Patch suggestion and safe file patch application
- Validation heuristics for suspicious or placeholder code
- Self-correction loop for patch-and-validate workflows
- Docker and CI scaffolding for deployment readiness

## Run locally
```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Environment variables
```bash
export OPENAI_API_KEY=your_key_here
export OPENAI_MODEL=gpt-4o-mini
```

## Test
```bash
python -m unittest discover -s tests -v
```

## Deployment notes
- Build the container with docker build -t ai-coding-agent .
- Run with docker compose up --build
- For cloud deployments, set the same environment variables in your hosting provider.
- The app entrypoint is [main.py](main.py), which exposes the FastAPI app for container and hosting startup.
