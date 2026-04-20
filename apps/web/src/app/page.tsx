import Link from "next/link";

export default function Landing() {
  return (
    <main className="min-h-screen">
      <nav className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
        <Link href="/" className="text-xl font-bold text-brand-700">
          ClariScribe
        </Link>
        <div className="flex items-center gap-4 text-sm">
          <Link href="/#pricing" className="hover:text-brand-700">Pricing</Link>
          <Link href="/blog" className="hover:text-brand-700">Blog</Link>
          <Link href="/login" className="hover:text-brand-700">Log in</Link>
          <Link
            href="/signup"
            className="rounded-md bg-brand-600 px-3 py-1.5 font-medium text-white hover:bg-brand-700"
          >
            Start free trial
          </Link>
        </div>
      </nav>

      <section className="mx-auto max-w-6xl px-6 py-20 text-center">
        <h1 className="text-5xl font-extrabold tracking-tight sm:text-6xl">
          SOAP notes in <span className="text-brand-600">seconds</span>, not hours.
        </h1>
        <p className="mx-auto mt-6 max-w-2xl text-lg text-slate-600">
          ClariScribe turns every patient conversation into clean, EHR-ready clinical
          documentation — powered by open-source local LLMs, so your data stays yours.
        </p>
        <div className="mt-10 flex items-center justify-center gap-4">
          <Link
            href="/signup"
            className="rounded-md bg-brand-600 px-5 py-3 font-medium text-white hover:bg-brand-700"
          >
            Start 14-day free trial
          </Link>
          <Link
            href="/demo"
            className="rounded-md border border-slate-300 px-5 py-3 font-medium hover:border-brand-600 hover:text-brand-700"
          >
            Watch 60s demo
          </Link>
        </div>
        <p className="mt-4 text-xs text-slate-500">
          No credit card required · Cancel anytime · SOC2 roadmap Q3
        </p>
      </section>

      <section className="mx-auto max-w-6xl px-6 py-16">
        <div className="grid gap-6 sm:grid-cols-3">
          {[
            {
              h: "Paste or record",
              p: "Drop a transcript or stream audio. We detect the patient, clinician, and clinical signals automatically.",
            },
            {
              h: "Structured SOAP",
              p: "Subjective, Objective, Assessment, Plan — always in the format your EHR expects.",
            },
            {
              h: "Zero-touch billing",
              p: "Usage metered in minutes. Upgrade, downgrade, cancel — all from Stripe's customer portal.",
            },
          ].map((c) => (
            <div key={c.h} className="rounded-xl border p-6">
              <h3 className="font-semibold text-brand-700">{c.h}</h3>
              <p className="mt-2 text-sm text-slate-600">{c.p}</p>
            </div>
          ))}
        </div>
      </section>

      <section id="pricing" className="mx-auto max-w-6xl px-6 py-16">
        <h2 className="text-center text-3xl font-bold">Simple, honest pricing</h2>
        <div className="mt-10 grid gap-6 sm:grid-cols-3">
          {[
            { plan: "Free", price: "$0", bullets: ["10 notes / mo", "Community support", "Local-only models"] },
            {
              plan: "Pro",
              price: "$49",
              bullets: ["1,000 notes / mo", "Priority queue", "Team of 5", "Stripe billing portal"],
              highlighted: true,
            },
            {
              plan: "Enterprise",
              price: "$199+",
              bullets: ["Unlimited notes", "SSO + audit logs", "Dedicated SLA", "On-prem deploy"],
            },
          ].map((t) => (
            <div
              key={t.plan}
              className={`rounded-xl border p-6 ${t.highlighted ? "border-brand-600 ring-2 ring-brand-200" : ""}`}
            >
              <h3 className="font-semibold">{t.plan}</h3>
              <p className="mt-2 text-3xl font-bold">
                {t.price}
                <span className="text-sm font-normal text-slate-500">/mo</span>
              </p>
              <ul className="mt-4 space-y-1 text-sm text-slate-600">
                {t.bullets.map((b) => <li key={b}>· {b}</li>)}
              </ul>
              <Link
                href="/signup"
                className="mt-6 block rounded-md bg-brand-600 py-2 text-center font-medium text-white hover:bg-brand-700"
              >
                Start free trial
              </Link>
            </div>
          ))}
        </div>
      </section>

      <footer className="border-t py-10 text-center text-sm text-slate-500">
        © {new Date().getFullYear()} ClariScribe · <Link href="/privacy">Privacy</Link> ·{" "}
        <Link href="/terms">Terms</Link> · <Link href="/security">Security</Link>
      </footer>
    </main>
  );
}
