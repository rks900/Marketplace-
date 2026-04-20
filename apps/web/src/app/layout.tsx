import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ClariScribe — AI Medical Scribe that writes your SOAP notes",
  description:
    "Turn every patient conversation into a clean, EHR-ready SOAP note in seconds. Built on open-source local LLMs.",
  openGraph: {
    title: "ClariScribe — AI Medical Scribe",
    description: "SOAP notes in seconds. HIPAA-aware. Open-source LLM.",
    type: "website",
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
