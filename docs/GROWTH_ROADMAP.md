# Growth roadmap — $0 → $10K → $100K/month

## Stage 1 · $0 → $1K MRR (weeks 0-8)

Goal: find 20 paying users who love the product.

- [ ] **Beachhead niche**: US solo / small-clinic primary care (loud pain, easy reach).
- [ ] **Direct outreach**: 30 clinics/week via LinkedIn + email. Book 2 demos/week.
- [ ] **Communities**: r/medicine, r/familymedicine, Doximity, private Slack groups.
- [ ] **Referral loop (already in app)**: 1 month free per new paying org.
- [ ] **Gather testimonials**: 5 video testimonials by week 8.

## Stage 2 · $1K → $10K MRR (months 2-6)

Goal: scale the channels that already paid off.

- [ ] **Programmatic SEO**: auto-generate 500+ landing pages (specialty × EHR × region):
      `/ai-scribe-for-family-medicine-epic`, `/soap-note-generator-athena`, etc.
      Use `ai/v1/blog` nightly via `worker/tasks/growth.py`.
- [ ] **Content flywheel**: 3 deep posts / week. Weekly YouTube demo of a new workflow.
- [ ] **Paid ads**: Google ads on "ai medical scribe" keywords ($2K/mo cap).
- [ ] **Partnerships**: locum agencies, EHR consultants, small MSP firms.
- [ ] **Affiliate program**: 30% revenue share for 12 months.

## Stage 3 · $10K → $100K MRR (months 6-18)

Goal: turn the product into an inbound machine.

- [ ] **Embed + API tier**: let EHR resellers bundle us ($99/clinic/mo white-label).
- [ ] **Vertical expansion**: psychiatry, urgent care, physiotherapy, veterinary.
- [ ] **Community edition**: open-source the CLI + self-host docs (top of funnel).
- [ ] **Compliance unlock**: complete HIPAA BAA + SOC2 Type I ⇒ unlocks multi-clinic groups.
- [ ] **Outbound SDR**: 1 SDR × 40 meetings/mo, $40K/mo pipeline target.
- [ ] **Launch integrations marketplace**: Zapier, Make, Epic App Orchard.

## Stage 4 · $100K+ MRR (month 18+)

- [ ] Hire Head of Growth, 2 engineers, 1 CSM.
- [ ] Paid acquisition budget >$25K/mo; LTV:CAC >5:1.
- [ ] Expand to UK (NHS private), AU, CA.
- [ ] Raise a strategic round or stay bootstrapped — optional.

## Always-on automation (already wired)

| Loop            | Where                                        | Cadence  |
| --------------- | -------------------------------------------- | -------- |
| Welcome email   | `worker/tasks/onboarding.send_welcome_email` | On signup|
| Activation nudge| `worker/tasks/onboarding.send_activation_nudge` | +48h  |
| Engagement drip | `worker/tasks/email.engagement_drip`         | Daily    |
| Churn risk scan | `worker/tasks/retention.churn_risk_scan`     | Daily    |
| SEO blog post   | `worker/tasks/growth.generate_seo_page`      | Daily    |
| Dunning email   | `worker/tasks/billing.send_dunning_email`    | On webhook |
| Referral reward | `api.routers.auth` on signup (`referred_by_id`) | Real-time |
