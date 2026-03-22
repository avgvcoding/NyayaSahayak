import Link from "next/link";
import { ArrowRight, BadgeCheck, BotMessageSquare, FileSearch, Languages, LibraryBig, PenSquare, Shield } from "lucide-react";

import { ArtSlot } from "@/components/art-slot";
import { HeroArt } from "@/components/hero-art";
import { SiteShell } from "@/components/site-shell";

const featureCards = [
  {
    icon: Languages,
    title: "English and Hindi",
    body: "Switch between English, Hindi, or bilingual output for plain-language legal explanations.",
  },
  {
    icon: FileSearch,
    title: "RAG grounded",
    body: "Answers pull from legal and government sources, then surface the supporting documents inside the chat.",
  },
  {
    icon: BotMessageSquare,
    title: "Local-first models",
    body: "Runs on a quantized open model locally through Ollama, tuned for an RTX 3050 class machine.",
  },
];

const topicTags = [
  "FIR and police procedure",
  "Family law",
  "Property and civil disputes",
  "Consumer complaints",
  "Employment rights",
  "Cyber law",
  "Government schemes",
  "Legal drafting",
];

export default function HomePage() {
  return (
    <SiteShell>
      <section className="grid items-center gap-8 lg:grid-cols-[1.02fr_0.98fr]">
        <div>
          <p className="text-sm font-semibold uppercase tracking-[0.3em] text-brick">AI Legal Assistance for India</p>
          <h1 className="mt-4 max-w-3xl text-5xl leading-tight text-ink md:text-7xl">
            Legal guidance that feels readable, grounded, and public-facing.
          </h1>
          <p className="mt-6 max-w-2xl text-lg leading-8 text-slate">
            NyayaSahayak combines a local open-source model, hybrid legal retrieval, and a carefully structured interface
            to explain rights, procedures, schemes, and complaint pathways in simple language.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link
              href="/chat"
              className="inline-flex items-center gap-2 rounded-full bg-ink px-6 py-3 text-sm font-semibold text-paper transition hover:bg-brick"
            >
              Open Chat
              <ArrowRight className="h-4 w-4" />
            </Link>
            <Link
              href="/about"
              className="inline-flex items-center gap-2 rounded-full border border-[color:var(--line)] bg-white/70 px-6 py-3 text-sm font-semibold text-ink transition hover:border-brass"
            >
              See Architecture
            </Link>
          </div>
          <div className="mt-10 flex flex-wrap gap-3">
            {topicTags.map((tag) => (
              <span
                key={tag}
                className="rounded-full border border-[color:var(--line)] bg-[color:var(--accent-soft)] px-4 py-2 text-sm text-ink"
              >
                {tag}
              </span>
            ))}
          </div>
          <div className="mt-10 grid gap-4 sm:grid-cols-2">
            <div className="rounded-[1.6rem] border border-[color:var(--line)] bg-white/70 p-5">
              <p className="text-xs font-semibold uppercase tracking-[0.28em] text-slate">Trust Layer</p>
              <p className="mt-3 text-sm leading-7 text-slate">
                Source-aware retrieval, plain-language answers, and a legal disclaimer in every response.
              </p>
            </div>
            <div className="rounded-[1.6rem] border border-[color:var(--line)] bg-[rgba(24,21,26,0.92)] p-5 text-paper">
              <p className="text-xs font-semibold uppercase tracking-[0.28em] text-paper/60">Draft Support</p>
              <p className="mt-3 text-sm leading-7 text-paper/80">
                Complaint letters, FIR applications, and legal notice scaffolds for first-pass drafting.
              </p>
            </div>
          </div>
        </div>
        <HeroArt />
      </section>

      <section className="mt-12 grid gap-5 md:grid-cols-3">
        {featureCards.map(({ icon: Icon, title, body }) => (
          <article key={title} className="card-surface rounded-[2rem] p-6">
            <Icon className="h-8 w-8 text-brass" />
            <h2 className="mt-5 text-3xl">{title}</h2>
            <p className="mt-3 text-sm leading-7 text-slate">{body}</p>
          </article>
        ))}
      </section>

      <section className="mt-12 grid gap-6 lg:grid-cols-[1.08fr_0.92fr]">
        <article className="card-surface rounded-[2rem] p-6">
          <p className="text-sm font-semibold uppercase tracking-[0.26em] text-slate">Why this stack</p>
          <h2 className="mt-3 text-4xl leading-tight">Built for constrained local hardware, not cloud-only demos.</h2>
          <div className="mt-6 grid gap-4 md:grid-cols-2">
            <div className="rounded-[1.5rem] bg-white/70 p-5">
              <BadgeCheck className="h-6 w-6 text-moss" />
              <p className="mt-3 text-sm leading-7 text-slate">
                Default local model: <strong>Qwen2.5 1.5B</strong> through Ollama with Q4_K_M quantization for a 986MB footprint
                selected for stable 4GB VRAM operation.
              </p>
            </div>
            <div className="rounded-[1.5rem] bg-white/70 p-5">
              <Shield className="h-6 w-6 text-brick" />
              <p className="mt-3 text-sm leading-7 text-slate">
                Every answer is forced to include a legal disclaimer and avoid case-specific final legal advice.
              </p>
            </div>
          </div>
        </article>

        <article className="card-surface rounded-[2rem] p-6">
          <p className="text-sm font-semibold uppercase tracking-[0.26em] text-slate">RAG Flow</p>
          <ol className="mt-4 space-y-4 text-sm leading-7 text-slate">
            <li>1. Crawl Indian legal and public-policy sources into a local corpus.</li>
            <li>2. Clean and chunk the material into retrieval-ready passages.</li>
            <li>3. Store dense vectors in Chroma and rank with dense + keyword fusion.</li>
            <li>4. Inject source-grounded context into the chat model before generation.</li>
          </ol>
        </article>
      </section>

      <section className="mt-12 grid gap-6 lg:grid-cols-[0.95fr_1.05fr]">
        <article className="card-surface rounded-[2rem] p-6">
          <p className="text-sm font-semibold uppercase tracking-[0.26em] text-brick">Empowering Citizens</p>
          <h2 className="mt-3 text-4xl leading-tight">Accessible legal knowledge for everyone.</h2>
          <p className="mt-4 text-sm leading-7 text-slate">
            Navigate complex Indian legal procedures with confidence. From understanding your constitutional rights to 
            drafting formal complaints, our AI assistant provides clear, actionable guidance in plain language.
          </p>
        </article>
        <div className="grid gap-4 sm:grid-cols-2">
          <ArtSlot
            icon={LibraryBig}
            eyebrow="Artwork Slot"
            title="Rights and awareness"
            description="Use this block for a public legal awareness illustration near constitutional rights, legal aid, or citizen protection themes."
            className="aspect-square w-full"
            imageSrc="/images/rights_awareness.png"
            imageSizes="(min-width: 1280px) 18vw, (min-width: 640px) 28vw, 100vw"
          />
          <ArtSlot
            icon={PenSquare}
            eyebrow="Artwork Slot"
            title="Drafting and procedure"
            description="Use this block for complaint-writing, filing steps, notices, petitions, or administrative process art."
            className="aspect-square w-full"
            imageSrc="/images/drafting_procedure.png"
            imageSizes="(min-width: 1280px) 18vw, (min-width: 640px) 28vw, 100vw"
          />
        </div>
      </section>
    </SiteShell>
  );
}
