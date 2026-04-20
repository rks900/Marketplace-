import Link from "next/link";

const seed = [
  { slug: "ai-medical-scribe-family-medicine", title: "AI medical scribe for family medicine" },
  { slug: "automate-soap-notes-urgent-care", title: "How to automate SOAP notes for urgent care" },
  { slug: "ehr-ready-documentation-telehealth", title: "EHR-ready documentation for telehealth" },
];

export default function Blog() {
  return (
    <main className="mx-auto max-w-3xl px-6 py-16">
      <h1 className="text-3xl font-bold">ClariScribe blog</h1>
      <ul className="mt-6 space-y-3">
        {seed.map((p) => (
          <li key={p.slug}>
            <Link href={`/blog/${p.slug}`} className="text-brand-700 hover:underline">
              {p.title}
            </Link>
          </li>
        ))}
      </ul>
      <p className="mt-10 text-xs text-slate-500">
        Posts auto-generated nightly by the worker's growth task.
      </p>
    </main>
  );
}
