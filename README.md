# AI Agent App

Minimal FastAPI application for an AI agent.

## Run locally

```bash
python -m uvicorn backend.main:app --reload
```

Then open <http://127.0.0.1:8000/docs> for the interactive API docs.

## Endpoints

- `GET /health` — application health check.
- `POST /chat` — accepts `{"message": "..."}` and returns a placeholder agent reply.

Run tests with:

```bash
python -m pytest
```
