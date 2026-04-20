"use client";
import { useEffect, useState } from "react";
import { apiFetch } from "@/lib/api";

type Note = {
  id: number;
  patient_ref?: string;
  status: string;
  soap_subjective?: string;
  soap_objective?: string;
  soap_assessment?: string;
  soap_plan?: string;
  created_at: string;
};

function getToken(): string | undefined {
  return document.cookie.split("; ").find((c) => c.startsWith("cs_token="))?.split("=")[1];
}

export default function Notes() {
  const [notes, setNotes] = useState<Note[]>([]);
  const [transcript, setTranscript] = useState("");
  const [patient, setPatient] = useState("");
  const [busy, setBusy] = useState(false);
  const [active, setActive] = useState<Note | null>(null);

  async function load() {
    const token = getToken();
    setNotes(await apiFetch<Note[]>("/v1/notes", { token }));
  }

  useEffect(() => { load(); }, []);

  async function generate() {
    setBusy(true);
    const token = getToken();
    try {
      const n = await apiFetch<Note>("/v1/notes", {
        method: "POST",
        token,
        body: JSON.stringify({ transcript, patient_ref: patient }),
      });
      setActive(n);
      setTranscript("");
      setPatient("");
      await load();
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="mx-auto grid max-w-6xl gap-6 p-8 md:grid-cols-2">
      <div>
        <h1 className="text-2xl font-bold">Generate a SOAP note</h1>
        <input
          className="mt-4 w-full rounded border px-3 py-2"
          placeholder="Patient reference (e.g. MRN-1234)"
          value={patient}
          onChange={(e) => setPatient(e.target.value)}
        />
        <textarea
          className="mt-3 h-64 w-full rounded border p-3 font-mono text-sm"
          placeholder="Paste the visit transcript here…"
          value={transcript}
          onChange={(e) => setTranscript(e.target.value)}
        />
        <button
          onClick={generate}
          disabled={busy || !transcript}
          className="mt-3 rounded bg-brand-600 px-4 py-2 font-medium text-white hover:bg-brand-700 disabled:opacity-60"
        >
          {busy ? "Generating…" : "Generate SOAP"}
        </button>

        <h2 className="mt-10 font-semibold">Recent</h2>
        <ul className="mt-3 space-y-1 text-sm">
          {notes.map((n) => (
            <li key={n.id}>
              <button onClick={() => setActive(n)} className="text-left hover:text-brand-700">
                #{n.id} · {n.patient_ref || "—"} · {n.status} ·{" "}
                {new Date(n.created_at).toLocaleString()}
              </button>
            </li>
          ))}
        </ul>
      </div>

      <div className="rounded-lg border bg-slate-50 p-5 text-sm">
        {!active && <p className="text-slate-500">Generated note will appear here.</p>}
        {active && (
          <>
            <h3 className="font-semibold">Subjective</h3>
            <p className="whitespace-pre-wrap">{active.soap_subjective}</p>
            <h3 className="mt-4 font-semibold">Objective</h3>
            <p className="whitespace-pre-wrap">{active.soap_objective}</p>
            <h3 className="mt-4 font-semibold">Assessment</h3>
            <p className="whitespace-pre-wrap">{active.soap_assessment}</p>
            <h3 className="mt-4 font-semibold">Plan</h3>
            <p className="whitespace-pre-wrap">{active.soap_plan}</p>
          </>
        )}
      </div>
    </section>
  );
}
