"use client";
import { apiFetch } from "@/lib/api";

function getToken(): string | undefined {
  return document.cookie.split("; ").find((c) => c.startsWith("cs_token="))?.split("=")[1];
}

async function goCheckout(plan: "pro" | "enterprise") {
  const token = getToken();
  const { url } = await apiFetch<{ url: string }>("/v1/billing/checkout", {
    method: "POST",
    token,
    body: JSON.stringify({
      plan,
      success_url: window.location.origin + "/dashboard?upgraded=1",
      cancel_url: window.location.origin + "/dashboard/billing",
    }),
  });
  window.location.href = url;
}

async function goPortal() {
  const token = getToken();
  const { url } = await apiFetch<{ url: string }>("/v1/billing/portal", { method: "POST", token });
  window.location.href = url;
}

export default function Billing() {
  return (
    <section className="mx-auto max-w-4xl p-8">
      <h1 className="text-2xl font-bold">Billing</h1>
      <div className="mt-6 grid gap-4 sm:grid-cols-2">
        <button onClick={() => goCheckout("pro")} className="rounded-lg border p-6 text-left hover:border-brand-600">
          <div className="text-lg font-semibold">Upgrade to Pro</div>
          <div className="mt-1 text-slate-600">$49 / mo · 1,000 notes · 5 seats</div>
        </button>
        <button onClick={() => goCheckout("enterprise")} className="rounded-lg border p-6 text-left hover:border-brand-600">
          <div className="text-lg font-semibold">Upgrade to Enterprise</div>
          <div className="mt-1 text-slate-600">$199+ / mo · unlimited · SSO · SLA</div>
        </button>
      </div>
      <div className="mt-10">
        <button onClick={goPortal} className="rounded border px-4 py-2 hover:border-brand-600">
          Manage subscription (Stripe portal)
        </button>
      </div>
    </section>
  );
}
