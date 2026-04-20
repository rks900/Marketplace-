# Launch plan

## Phase 0 — Setup (week 0)

- [ ] Domain: `clariscribe.app` (Porkbun / Cloudflare).
- [ ] Branding: logotype + favicon + OG image (Figma or Midjourney).
- [ ] Stripe account, tax (Stripe Tax), products + prices.
- [ ] Google OAuth client + SMTP (Mailgun / Postmark) accounts.
- [ ] Hetzner / Railway deploy (see DEPLOYMENT.md).
- [ ] Postmark / ConvertKit for email sequences.
- [ ] Plausible or PostHog for analytics.

## Phase 1 — Waitlist (week 1)

- [ ] Redirect `clariscribe.app` to our landing page (already in-repo).
- [ ] Swap the signup CTA to "Join waitlist" with an email-only form
      backed by `/v1/auth/signup` (dummy password + `is_verified=false`).
- [ ] Share on: Reddit r/medicine, r/familymedicine, r/EmergencyMed,
      Hacker News "Show HN", LinkedIn, Doximity DMs.
- [ ] Cold outreach: scrape 500 small US clinics (ethical, public data),
      personalized intro, link to a 60s Loom demo.

## Phase 2 — Beta (week 2-4)

- [ ] Invite top 25 waitlist signups. Give 90-day Pro free.
- [ ] Weekly feedback interview + in-app intercom-style chat.
- [ ] Ship fast: bug fixes in <24h, feature requests via GitHub issues.
- [ ] Publish case studies (names anonymized).

## Phase 3 — Public launch (week 5)

- [ ] Product Hunt launch (Tuesday, 12:01 AM PT).
- [ ] HN "Show HN: ClariScribe — open-source local-LLM medical scribe".
- [ ] Write 3 pillar blog posts (auto-generated then hand-polished).
- [ ] Start Google Ads for "ai medical scribe" keywords ($20/day cap).
- [ ] Offer lifetime deal on AppSumo ($99 for 3 yrs of Pro).

## Demo script (60s)

1. (0:00) "Here's a 2-minute patient transcript."
2. (0:05) Paste it into ClariScribe.
3. (0:10) "This is what happens on *your* infra — no data leaves your server."
4. (0:25) SOAP note appears: Subjective, Objective, Assessment, Plan.
5. (0:45) One-click copy into the EHR template (Athena / Epic shown).
6. (0:55) "Start free at clariscribe.app — 10 notes free, no card."

## Launch week ad copy

> "Cut your charting from 2 hours/day to 15 minutes. ClariScribe turns your
> patient conversations into EHR-ready SOAP notes — on your server, not in
> a vendor cloud. Free trial, no credit card."
