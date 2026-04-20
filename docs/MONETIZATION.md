# Monetization

## Pricing

| Tier        | Monthly     | What you get                                                           |
| ----------- | ----------- | ---------------------------------------------------------------------- |
| Free        | $0          | 10 notes / mo, watermark, community support                            |
| Pro         | **$49**     | 1,000 notes / mo, 5 seats, Stripe portal, priority queue               |
| Enterprise  | **$199+**   | Unlimited, SSO (SAML), audit logs, BAA, SLA, on-prem option            |
| Usage add-on| $0.05/min   | Metered transcript minutes beyond plan                                 |

Annual toggle = 2 months free.

## Upsells

- **Team seats** — $15/seat/month above plan cap.
- **EHR integrations** — +$49/mo for Epic / Athena / DrChrono connectors.
- **White-label** — +$299/mo for logo + custom domain (reseller-friendly).
- **Priority compute** — +$99/mo for dedicated Ollama pod (faster latency).

## Unit economics target (at scale)

- Gross margin: **88%** (VPS + Ollama + Postgres + Redis ≈ $5/mo per paid seat).
- Blended CAC target: **<$40** via SEO + referral loop.
- LTV target: **$1,000+** (24-mo expected lifetime @ $49/mo with upsells).
- LTV:CAC target **>20:1**.

## Revenue forecast (conservative)

| Month | Free signups | Paid conv % | Paid users | MRR    |
| ----- | -----------: | ----------: | ---------: | -----: |
| M1    | 200          | 5%          | 10         | $490   |
| M3    | 1,000        | 7%          | 70         | $3,430 |
| M6    | 3,000        | 9%          | 270        | $13,230|
| M12   | 8,000        | 10%         | 800        | $39,200|
| M18   | 15,000       | 12%         | 1,800      | $88,200|
| M24   | 22,000       | 12%         | 2,640      | $129K  |

Hitting $100K/mo on this curve requires ~2,000 paid users at a blended
$50 ARPU — realistic for a niche clinical tool with a referral loop.

## Retention & expansion

- Weekly "time saved this week" email (growth lever + retention).
- Quarterly template libraries shipped as an expansion hook (add specialty packs).
- Annual plan nudge at 90 days: "Save $98 by switching to annual".
- Churn winback: 50% off for 3 months after cancellation.
