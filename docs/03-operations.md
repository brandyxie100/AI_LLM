# Operations Guide

## Environment Variables

Copy `.env.example` to `.env` at repo root and in `backend/` if running backend separately.

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | Optional. Empty = mock LLM demo mode |
| `DATABASE_URL` | Default SQLite for local dev |
| `JWT_SECRET` | Change in production |
| `NEXT_PUBLIC_API_URL` | Frontend → backend URL |

## Local Development

```bash
make install
make backend    # :8000
make frontend   # :3000
make test
make lint
make seed
```

## API Endpoints

- `GET /health`
- `GET /api/v1/lessons`
- `POST /api/v1/ai/naming-master`
- `POST /api/v1/ai/rag/query`
- `POST /api/v1/learning/attempts`
- `GET /api/v1/learning/teacher/dashboard`

Headers: `X-Tenant-Id`, `X-User-Role` (teacher for dashboard).

## Deployment (MVP)

1. Build frontend: `cd frontend && npm run build`
2. Run backend with uvicorn/gunicorn behind reverse proxy
3. Set `CORS_ORIGINS` to production frontend URL
4. Use PostgreSQL for production (`DATABASE_URL`)
5. Configure `OPENAI_API_KEY` for live LLM

## Safety

- Banned-topic filter on input/output
- Kid-appropriate system prompts
- Mock mode when no API key (safe for classrooms)
