import Link from "next/link";

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen">
      <aside className="fixed inset-y-0 left-0 hidden w-56 border-r p-4 md:block">
        <Link href="/" className="text-lg font-bold text-brand-700">ClariScribe</Link>
        <nav className="mt-8 space-y-2 text-sm">
          <Link className="block rounded px-2 py-1 hover:bg-slate-100" href="/dashboard">Overview</Link>
          <Link className="block rounded px-2 py-1 hover:bg-slate-100" href="/dashboard/notes">Notes</Link>
          <Link className="block rounded px-2 py-1 hover:bg-slate-100" href="/dashboard/billing">Billing</Link>
          <Link className="block rounded px-2 py-1 hover:bg-slate-100" href="/dashboard/settings">Settings</Link>
        </nav>
      </aside>
      <main className="md:pl-56">{children}</main>
    </div>
  );
}
