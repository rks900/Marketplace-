"use client";
import { useEffect, useState } from "react";
import { apiFetch } from "@/lib/api";

type Usage = {
  period_start: string;
  period_end: string;
  notes_generated: number;
  minutes_processed: number;
  api_calls: number;
};
type Me = { email: string; full_name?: string; referral_code?: string };

function getToken(): string | undefined {
  return document.cookie.split("; ").find((c) => c.startsWith("cs_token="))?.split("=")[1];
}

export default function Overview() {
  const [usage, setUsage] = useState<Usage | null>(null);
  const [me, setMe] = useState<Me | null>(null);

  useEffect(() => {
    const token = getToken();
    apiFetch<Usage>("/v1/usage/summary", { token }).then(setUsage).catch(() => {});
    apiFetch<Me>("/v1/users/me", { token }).then(setMe).catch(() => {});
  }, []);

  return (
    <section className="mx-auto max-w-5xl p-8">
      <h1 className="text-2xl font-bold">Welcome{me?.full_name ? `, ${me.full_name}` : ""}</h1>

      <div className="mt-8 grid gap-4 sm:grid-cols-3">
        <Stat label="Notes generated (30d)" value={usage?.notes_generated ?? "—"} />
        <Stat label="Minutes processed (30d)" value={usage?.minutes_processed?.toFixed(1) ?? "—"} />
        <Stat label="API calls (30d)" value={usage?.api_calls ?? "—"} />
      </div>

      {me?.referral_code && (
        <div className="mt-8 rounded-lg border bg-brand-50 p-4 text-sm">
          <strong>Refer & earn:</strong> share{" "}
          <code className="rounded bg-white px-2 py-0.5">
            https://clariscribe.app/signup?ref={me.referral_code}
          </code>{" "}
          — earn 1 month free for each team that subscribes.
        </div>
      )}

      <div className="mt-10">
        <a
          href="/dashboard/notes"
          className="inline-block rounded bg-brand-600 px-5 py-3 font-medium text-white hover:bg-brand-700"
        >
          Generate a SOAP note →
        </a>
      </div>
    </section>
  );
}

function Stat({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="rounded-lg border p-4">
      <div className="text-xs uppercase tracking-wide text-slate-500">{label}</div>
      <div className="mt-2 text-3xl font-bold">{value}</div>
    </div>
  );
}
