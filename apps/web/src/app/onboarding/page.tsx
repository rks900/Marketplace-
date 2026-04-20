"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { apiFetch } from "@/lib/api";

const STEPS = ["Specialty", "Team", "Goals", "Done"] as const;

function getToken(): string | undefined {
  if (typeof document === "undefined") return;
  return document.cookie.split("; ").find((c) => c.startsWith("cs_token="))?.split("=")[1];
}

export default function Onboarding() {
  const router = useRouter();
  const [step, setStep] = useState(0);
  const [data, setData] = useState<{ specialty?: string; team_size?: number; goals?: string[] }>({});

  async function finish() {
    const token = getToken();
    await apiFetch("/v1/onboarding/profile", {
      method: "POST",
      body: JSON.stringify(data),
      token,
    });
    await apiFetch("/v1/onboarding/complete", { method: "POST", token });
    router.push("/dashboard");
  }

  return (
    <main className="mx-auto max-w-xl px-6 py-16">
      <div className="mb-6 text-sm text-slate-500">
        Step {step + 1} of {STEPS.length} · {STEPS[step]}
      </div>

      {step === 0 && (
        <div>
          <h2 className="text-2xl font-bold">What's your specialty?</h2>
          <div className="mt-4 grid grid-cols-2 gap-3">
            {["Family", "Urgent Care", "Psychiatry", "Pediatrics", "Internal Med", "Other"].map((s) => (
              <button
                key={s}
                onClick={() => {
                  setData({ ...data, specialty: s });
                  setStep(1);
                }}
                className="rounded border p-3 hover:border-brand-600"
              >
                {s}
              </button>
            ))}
          </div>
        </div>
      )}

      {step === 1 && (
        <div>
          <h2 className="text-2xl font-bold">How big is your team?</h2>
          <input
            type="number"
            min={1}
            defaultValue={1}
            className="mt-4 w-full rounded border px-3 py-2"
            onChange={(e) => setData({ ...data, team_size: parseInt(e.target.value, 10) })}
          />
          <button onClick={() => setStep(2)} className="mt-4 rounded bg-brand-600 px-4 py-2 text-white">
            Continue
          </button>
        </div>
      )}

      {step === 2 && (
        <div>
          <h2 className="text-2xl font-bold">What are your goals?</h2>
          <div className="mt-4 space-y-2">
            {["Save time on notes", "Reduce burnout", "Improve billing", "Standardize docs"].map((g) => (
              <label key={g} className="flex items-center gap-2">
                <input
                  type="checkbox"
                  onChange={(e) => {
                    const goals = new Set(data.goals ?? []);
                    e.target.checked ? goals.add(g) : goals.delete(g);
                    setData({ ...data, goals: Array.from(goals) });
                  }}
                />
                {g}
              </label>
            ))}
          </div>
          <button onClick={() => setStep(3)} className="mt-4 rounded bg-brand-600 px-4 py-2 text-white">
            Continue
          </button>
        </div>
      )}

      {step === 3 && (
        <div className="text-center">
          <h2 className="text-2xl font-bold">You're set!</h2>
          <p className="mt-2 text-slate-600">We'll prime your templates for {data.specialty || "your"} visits.</p>
          <button onClick={finish} className="mt-6 rounded bg-brand-600 px-5 py-3 text-white">
            Go to dashboard
          </button>
        </div>
      )}
    </main>
  );
}
