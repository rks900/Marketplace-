export default function Security() {
  return (
    <main className="mx-auto max-w-3xl px-6 py-16 prose">
      <h1>Security</h1>
      <ul>
        <li>Open-source local LLM inference (Ollama) — PHI never leaves your infrastructure.</li>
        <li>Encryption at rest (Postgres) + TLS in transit.</li>
        <li>Row-level org isolation, RBAC, audit logs.</li>
        <li>HIPAA-aware workflows · SOC2 roadmap Q3.</li>
        <li>BAA available on Enterprise plan.</li>
      </ul>
    </main>
  );
}
