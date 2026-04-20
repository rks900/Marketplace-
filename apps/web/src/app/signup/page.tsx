"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { apiFetch } from "@/lib/api";

export default function Signup() {
  const router = useRouter();
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function onSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setBusy(true);
    setErr(null);
    const fd = new FormData(e.currentTarget);
    try {
      const tok = await apiFetch<{ access_token: string; refresh_token: string }>(
        "/v1/auth/signup",
        {
          method: "POST",
          body: JSON.stringify({
            email: fd.get("email"),
            password: fd.get("password"),
            full_name: fd.get("full_name"),
            org_name: fd.get("org_name"),
          }),
        },
      );
      document.cookie = `cs_token=${tok.access_token}; path=/; SameSite=Lax`;
      router.push("/onboarding");
    } catch (e: unknown) {
      setErr(e instanceof Error ? e.message : "Signup failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="mx-auto max-w-md px-6 py-16">
      <h1 className="text-3xl font-bold">Create your account</h1>
      <p className="mt-2 text-sm text-slate-600">14-day Pro trial · no credit card</p>
      <form onSubmit={onSubmit} className="mt-8 space-y-4">
        <input name="full_name" placeholder="Your name" className="w-full rounded border px-3 py-2" />
        <input name="org_name" placeholder="Clinic / organization" className="w-full rounded border px-3 py-2" />
        <input name="email" type="email" required placeholder="you@clinic.com" className="w-full rounded border px-3 py-2" />
        <input name="password" type="password" required minLength={8} placeholder="Password (8+ chars)" className="w-full rounded border px-3 py-2" />
        <button
          disabled={busy}
          className="w-full rounded bg-brand-600 py-2 font-medium text-white hover:bg-brand-700 disabled:opacity-60"
        >
          {busy ? "Creating…" : "Start free trial"}
        </button>
        {err && <p className="text-sm text-red-600">{err}</p>}
      </form>
    </main>
  );
}
