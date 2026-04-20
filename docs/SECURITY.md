# Security & compliance

## Authentication

- Email + password (bcrypt, cost 12) and Google OAuth (via NextAuth).
- JWT access (60 min) + refresh (30 day) tokens, HS256 in dev / RS256 in prod.
- Refresh rotation: each refresh call issues a new pair; old refresh invalidated.

## Authorization

- Org-scoped queries on every resource (Notes, UsageEvents).
- RBAC roles: `owner`, `admin`, `member` via `require_role()` dependency.
- API keys (forthcoming) scoped per-org with prefix `cs_live_…`.

## Data protection

- Postgres volume encrypted at rest (LUKS or cloud-provider KMS).
- TLS terminated at edge proxy (Caddy / ALB / Cloudflare).
- No third-party LLM provider — all inference via local Ollama.
- Audit trail (upgrade): every `Note` and `UsageEvent` is append-only.
- PII minimization: patient identifiers stored as free-text `patient_ref` only,
  never linked to EHR record numbers unless customer opts in via secure field.

## Rate limiting & abuse

- `slowapi`: 200 req/min default + per-endpoint limits on auth.
- Cloudflare in front of web + api recommended for bot mitigation.
- Password-reset endpoints: CAPTCHA on >3 attempts/hour.

## GDPR / HIPAA posture

- Free/Pro tiers: **not a HIPAA BA** unless BAA signed (Enterprise only).
- Data export endpoint (upgrade): `/v1/users/me/export` — returns tarball.
- Data deletion endpoint (upgrade): `/v1/users/me` DELETE — cascades on org.
- DPA + BAA templates available at `/security` (add to repo `docs/legal/`).

## Secrets

- Runtime via `.env` / SSM / Secrets Manager.
- Never committed. Never logged. Redacted in structured logs (`structlog`).

## Responsible disclosure

- `security@clariscribe.app` — 90-day disclosure window.
