# Architecture

```
            ┌─────────────────┐
 User ───▶  │  Next.js (web)  │  ── NextAuth / JWT ──▶ /v1/auth/*
            └────────┬────────┘
                     │ fetch (JSON)
                     ▼
            ┌─────────────────┐      ┌──────────────┐
            │  FastAPI (api)  │────▶ │  Postgres    │
            │  · auth · RBAC  │      └──────────────┘
            │  · billing      │      ┌──────────────┐
            │  · usage/notes  │────▶ │  Redis       │◀── Celery (worker)
            │  · webhooks     │      └──────────────┘     · onboarding email
            └──┬──────────┬───┘                           · dunning
               │          │                               · churn risk
               │          │                               · SEO content gen
               │          └──────────────┐
               │                          ▼
               │                ┌─────────────────┐      ┌──────────────┐
               └──────────────▶ │  FastAPI (ai)   │────▶ │  Ollama LLM  │
                                │  /v1/soap       │      └──────────────┘
                                │  /v1/blog       │      ┌──────────────┐
                                │  /v1/memory     │────▶ │  Chroma      │
                                └─────────────────┘      └──────────────┘

 Stripe  ─── webhooks ──▶ /v1/webhooks/stripe
 Prometheus ──▶ scrapes /metrics on api + ai
 Grafana  ──▶ dashboards (datasource: Prometheus)
```

## Service boundaries

| Service | Responsibility                                           | Stateful?                |
| ------- | -------------------------------------------------------- | ------------------------ |
| web     | UI, SEO, NextAuth, client-side API calls                 | no                       |
| api     | Auth, users, orgs, billing, notes CRUD, usage, webhooks  | Postgres                 |
| worker  | Async tasks: onboarding, email, dunning, SEO, retention  | Redis queue              |
| ai      | LLM prompting, SOAP parsing, blog gen, vector memory     | Chroma, Ollama           |

## Data flow: SOAP generation

1. User posts `POST /v1/notes` with `{ transcript }`.
2. `api` enforces plan quota, writes a `Note(status=processing)`.
3. `api` calls `ai.POST /v1/soap`, which formats `SOAP_PROMPT` and hits Ollama.
4. Response parsed into S/O/A/P and stored on the `Note`.
5. `UsageEvent(kind="note.generated")` and `minute.processed` rows are written.
6. UI polls `/v1/notes/:id` (or is returned the final record synchronously).

## Data flow: billing

1. User clicks "Upgrade" on `/dashboard/billing`.
2. `api.POST /v1/billing/checkout` creates/looks up Stripe customer, opens Checkout.
3. On success, Stripe fires `customer.subscription.created` → `/v1/webhooks/stripe`.
4. Webhook upserts `Subscription`, updates `Organization.plan` (free → pro/enterprise).
5. Nightly `report_usage_to_stripe` task pushes metered minutes for usage-based pricing.
6. `invoice.payment_failed` → worker sends dunning email, marks org `past_due`.

## Security model

- JWT access + refresh (HS256 by default; swap to RS256 + JWKS for enterprise).
- Per-request rate limiting (`slowapi`) on public auth endpoints.
- Organization-scoped queries: every `Note` / `UsageEvent` filtered by `organization_id`.
- Roles: `owner`, `admin`, `member` — enforced with `require_role()` dependency.
- Secrets all via env; never committed.
- Metrics endpoint exposed only in-cluster (`/metrics` not routed through nginx).
