# Deployment

Three well-trodden paths. Pick one.

## 1. Hetzner / any VPS (cheapest; ~$15/mo for a CCX23 with 16 GB RAM for Ollama)

Prereqs: Ubuntu 24.04 server, domain pointed at the IP, Docker + Docker Compose.

```bash
# on the server
ssh root@your-server
apt update && apt install -y git curl ufw
curl -fsSL https://get.docker.com | sh
ufw allow 22/tcp && ufw allow 80/tcp && ufw allow 443/tcp && ufw enable

adduser --disabled-password --gecos "" clariscribe
usermod -aG docker clariscribe
su - clariscribe

git clone https://github.com/rks900/Medical-.git /srv/clariscribe
cd /srv/clariscribe
cp .env.example .env
# Edit .env — set JWT_SECRET, NEXTAUTH_SECRET, Stripe keys, SMTP, Google OAuth.

docker compose up -d --build
docker compose exec api alembic upgrade head
docker compose exec ollama ollama pull llama3.1:8b-instruct
```

Add HTTPS with Caddy or Nginx + certbot in front of `web:3000` and `api:8000`.
Provision a **GitHub Actions deploy key** + add these repo variables/secrets:

- `vars.DEPLOY_HOST` = server IP/hostname
- `vars.DEPLOY_USER` = `clariscribe`
- `secrets.DEPLOY_SSH_KEY` = private key

CI will then auto-deploy on every push to `main`.

## 2. Railway (fastest; per-service managed containers)

- Create project, link GitHub repo.
- Add services: `web`, `api`, `worker`, `ai`. Each uses its Dockerfile.
- Attach managed plugins: Postgres, Redis.
- Add Ollama as a separate service (use the official image) or swap `ai/llm.py`
  to hit an external Ollama host.
- Chroma: use Railway Chroma plugin or run the official image.
- Set environment variables from `.env.example`.
- Custom domains per service; point `app.clariscribe.app` → `web`,
  `api.clariscribe.app` → `api`.

## 3. AWS (production-grade)

- ECS Fargate or EKS for api/worker/ai/web containers.
- RDS Postgres (multi-AZ) and ElastiCache Redis.
- ALB with TLS in front of web + api.
- Ollama: GPU-backed EC2 (g5.xlarge) or swap `ai/llm.py` to llama.cpp on CPU fallback.
- CloudFront in front of web for SEO landing pages.
- SSM Parameter Store / Secrets Manager for `.env` values.
- Enable CloudWatch -> Grafana for monitoring (or keep self-hosted Prometheus).

## Migrations

```
docker compose exec api alembic upgrade head
# new migration:
docker compose exec api alembic revision --autogenerate -m "message"
```

## Backups

- `pg_dump` daily via cron; upload to S3/R2.
- Chroma: tar `/chroma/chroma` volume weekly.
- Retain 30 days hot, 1 year cold.

## Stripe setup

1. Stripe Dashboard → Products → create `Pro` ($49/mo), `Enterprise` ($199/mo)
   and a metered `Minutes` price (unit = 1 minute, $0.05 per unit).
2. Copy the price IDs into `.env`:
   - `STRIPE_PRICE_PRO`, `STRIPE_PRICE_ENTERPRISE`, `STRIPE_PRICE_USAGE_MINUTES`.
3. Webhooks → add endpoint `https://api.clariscribe.app/v1/webhooks/stripe` and
   subscribe to `customer.subscription.*`, `invoice.payment_failed`.
4. Paste the signing secret into `STRIPE_WEBHOOK_SECRET`.

## Google OAuth

1. Google Cloud → OAuth consent screen → create OAuth Client (Web).
2. Authorized redirect URI: `https://app.clariscribe.app/api/auth/callback/google`.
3. Set `GOOGLE_CLIENT_ID` + `GOOGLE_CLIENT_SECRET`.
