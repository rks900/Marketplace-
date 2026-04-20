# ClariScribe — AI-Powered Medical Scribe SaaS

A fully automated, scalable SaaS platform that turns clinician–patient conversations
into structured SOAP notes, discharge summaries, and billing-ready documentation
using **open-source** local LLMs. Built for near-zero daily operator involvement.

> Product name is a placeholder — swap globally by running
> `./scripts/rename.sh ClariScribe YourName`.

## What's in the box

| Layer          | Tech                                                |
| -------------- | --------------------------------------------------- |
| Frontend       | Next.js 14 (App Router), Tailwind, NextAuth         |
| Backend API    | FastAPI + SQLModel + Alembic                        |
| Worker         | Celery + Redis                                      |
| AI engine      | Ollama (local LLM) + Chroma (vector DB)             |
| Database       | PostgreSQL 16                                       |
| Cache / Queue  | Redis 7                                             |
| Payments       | Stripe (subs + usage-based + webhooks + dunning)    |
| Observability  | Prometheus + Grafana, structured JSON logs          |
| CI/CD          | GitHub Actions                                      |
| Local dev      | Docker Compose (one command)                        |
| Deploy targets | Hetzner / Railway / AWS / Fly.io                    |

## Quickstart (local dev)

```bash
cp .env.example .env
docker compose up --build
# web:        http://localhost:3000
# api:        http://localhost:8000/docs
# ai:         http://localhost:8001/docs
# prometheus: http://localhost:9090
# grafana:    http://localhost:3001  (admin / admin)
```

Then pull a model into Ollama once:

```bash
docker compose exec ollama ollama pull llama3.1:8b-instruct
```

## Repo layout

```
apps/
  web/       Next.js 14 app (landing, auth, dashboard, onboarding, billing)
  api/       FastAPI backend (users, subs, usage, RBAC, Stripe webhooks)
  worker/    Celery worker (onboarding, email, report, content generation)
  ai/        FastAPI AI service wrapping Ollama + Chroma
infra/
  nginx/        reverse proxy config
  prometheus/   scrape config
  grafana/      pre-provisioned dashboards
docs/
  ARCHITECTURE.md
  DEPLOYMENT.md
  LAUNCH_PLAN.md
  MONETIZATION.md
  GROWTH_ROADMAP.md
  SECURITY.md
.github/workflows/    CI + deploy pipelines
scripts/              utility scripts (rename, seed, backup)
```

## Docs

- [Architecture](docs/ARCHITECTURE.md)
- [Deployment](docs/DEPLOYMENT.md)
- [Launch plan](docs/LAUNCH_PLAN.md)
- [Monetization](docs/MONETIZATION.md)
- [Growth roadmap 0 → $10K → $100K/mo](docs/GROWTH_ROADMAP.md)
- [Security & compliance](docs/SECURITY.md)

## Automation target

The system is designed to run with **< 5 hours/week** of human oversight:

- **Acquire** — programmatic SEO pages, blog generator, referral loop
- **Convert** — auto-generated onboarding funnel, email drip
- **Deliver** — AI engine produces SOAP notes / summaries on-demand
- **Collect** — Stripe subs + usage metering + dunning
- **Retain** — usage nudges, feature adoption emails, churn-risk scoring

## License

MIT. See [LICENSE](LICENSE).
