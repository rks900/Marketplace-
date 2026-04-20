# Quickstart

## 1. Local dev

```bash
cp .env.example .env
docker compose up --build
```

Services:
- Web: http://localhost:3000
- API docs: http://localhost:8000/docs
- AI docs: http://localhost:8001/docs
- Grafana: http://localhost:3001 (admin/admin)

## 2. Pull a model (one-time)

```bash
docker compose exec ollama ollama pull llama3.1:8b-instruct
```

## 3. Seed demo data

```bash
docker compose exec api python /app/../scripts/seed.py
# or:
python scripts/seed.py
```

Login with: `demo@clariscribe.app` / `demodemo`

## 4. Generate your first SOAP note

- Sign up at http://localhost:3000/signup
- Walk through onboarding
- Go to `/dashboard/notes`
- Paste any doctor-patient transcript, click **Generate SOAP**

## 5. Common ops

```bash
# new migration
docker compose exec api alembic revision --autogenerate -m "change"

# tail worker logs
docker compose logs -f worker

# run tests
docker compose exec api pytest
docker compose exec ai pytest

# lint everything
docker compose exec api ruff check app
```
