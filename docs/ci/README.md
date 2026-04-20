# CI / CD setup

These workflows are shipped as `.example` files because the initial commit was
pushed via an OAuth token without the `workflow` scope. After the PR is merged,
an admin (with `workflow` scope on the repo) should copy them into
`.github/workflows/` to activate GitHub Actions:

```bash
mkdir -p .github/workflows
cp docs/ci/ci.yml.example     .github/workflows/ci.yml
cp docs/ci/deploy.yml.example .github/workflows/deploy.yml
git add .github/workflows && git commit -m "ci: enable workflows" && git push
```

## What `ci.yml` does

- **api** — installs `apps/api` deps, runs `ruff check` + `pytest`.
- **worker** — installs deps, runs `ruff check`, loads Celery config.
- **ai** — installs deps, runs `ruff check`, smoke-tests SOAP parser.
- **web** — `npm ci`, `tsc --noEmit`, `next build`.
- **docker** — builds all service images via `docker compose build`.

## What `deploy.yml` does

- Triggers on push to `main` + manual `workflow_dispatch`.
- SSHes into `vars.DEPLOY_HOST` as `vars.DEPLOY_USER` with
  `secrets.DEPLOY_SSH_KEY`, pulls latest, rebuilds, runs migrations.
- No-op when `vars.DEPLOY_HOST` is empty — safe to enable before servers exist.

## Required repo secrets / vars

| Kind    | Name                    | Purpose                   |
| ------- | ----------------------- | ------------------------- |
| var     | `DEPLOY_HOST`           | Production server hostname |
| var     | `DEPLOY_USER`           | SSH user (e.g. `clariscribe`) |
| secret  | `DEPLOY_SSH_KEY`        | Private SSH key           |
