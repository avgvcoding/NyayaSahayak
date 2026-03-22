import Link from "next/link";
import type { ReactNode } from "react";
import { BookOpenText, Scale, ShieldCheck } from "lucide-react";

interface SiteShellProps {
  children: ReactNode;
}

const navLinks = [
  { href: "/", label: "Home" },
  { href: "/chat", label: "Chat" },
  { href: "/about", label: "About" },
];

export function SiteShell({ children }: SiteShellProps) {
  return (
    <div className="relative min-h-screen">
      <div className="mx-auto max-w-7xl px-4 pb-10 pt-5 sm:px-6 lg:px-8">
        <header className="mb-8 rounded-full border border-[color:var(--line)] bg-[rgba(255,250,242,0.78)] px-4 py-3 backdrop-blur-xl">
          <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
            <Link href="/" className="flex items-center gap-3 text-ink">
              <span className="flex h-11 w-11 items-center justify-center rounded-full bg-ink text-paper">
                <Scale className="h-5 w-5" />
              </span>
              <span>
                <span className="block text-xs font-semibold uppercase tracking-[0.28em] text-slate">
                  Legal AI for India
                </span>
                <span className="text-2xl font-semibold tracking-tight">NyayaSahayak</span>
              </span>
            </Link>
            <nav className="flex flex-wrap items-center gap-2 text-sm font-semibold text-slate">
              {navLinks.map((item) => (
                <Link
                  key={item.href}
                  href={item.href as any}
                  className="rounded-full px-4 py-2 transition hover:bg-[color:var(--accent-soft)] hover:text-ink"
                >
                  {item.label}
                </Link>
              ))}
            </nav>
          </div>
        </header>

        <main>{children}</main>

        <footer className="mt-12 rounded-[2rem] border border-[color:var(--line)] bg-[rgba(255,250,242,0.72)] px-6 py-6 backdrop-blur">
          <div className="grid gap-4 md:grid-cols-3">
            <div className="flex gap-3">
              <ShieldCheck className="mt-1 h-5 w-5 text-brass" />
              <p className="text-sm text-slate">
                Answers are grounded with retrieved legal and public-policy sources when available.
              </p>
            </div>
            <div className="flex gap-3">
              <BookOpenText className="mt-1 h-5 w-5 text-brick" />
              <p className="text-sm text-slate">
                Built for plain-language public legal awareness, not final legal representation.
              </p>
            </div>
            <div className="rounded-2xl bg-[color:var(--accent-soft)] px-4 py-3 text-sm text-ink">
              This chatbot provides general legal information and is not a substitute for a professional lawyer.
            </div>
          </div>
        </footer>
      </div>
    </div>
  );
}
