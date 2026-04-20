"use client";
import { useEffect, useState } from "react";
import { apiFetch } from "@/lib/api";

function getToken(): string | undefined {
  return document.cookie.split("; ").find((c) => c.startsWith("cs_token="))?.split("=")[1];
}

export default function Settings() {
  const [me, setMe] = useState<Record<string, unknown> | null>(null);
  useEffect(() => {
    apiFetch<Record<string, unknown>>("/v1/users/me", { token: getToken() }).then(setMe);
  }, []);
  return (
    <section className="mx-auto max-w-3xl p-8">
      <h1 className="text-2xl font-bold">Settings</h1>
      <pre className="mt-6 rounded bg-slate-50 p-4 text-xs">{JSON.stringify(me, null, 2)}</pre>
    </section>
  );
}
