import { DatabaseZap, FolderKanban, Gavel, ImageIcon, SearchCode } from "lucide-react";

import { ArtSlot } from "@/components/art-slot";
import { SiteShell } from "@/components/site-shell";

const modelRows = [
  ["Default chat model", "Qwen2.5 1.5B via Ollama", "Apache-2.0, multilingual, 986MB Q4_K_M, selected for stable RAG on 4GB VRAM"],
  ["Embedding model", "nomic-embed-text-v2-moe", "Multilingual retrieval with local Ollama embedding support"],
  ["Vector store", "ChromaDB", "Local persistent store with lower Windows friction than FAISS"],
  ["Fallback families evaluated", "Mistral, Llama, Phi, Gemma", "Retained as alternatives but not selected as the default fit for this hardware and licensing profile"],
];

const datasetRows = [
  ["Primary acts", "India Code API", "Core corpus for central acts and statutory laws"],
  ["Legal aid", "NALSA", "Guidelines and procedures for free legal services"],
  ["Consumer law", "Dept of Consumer Affairs", "Dispute resolution and consumer rights frameworks"],
  ["Cyber safety", "National Cyber Crime Portal", "Reporting mechanisms and digital fraud prevention"],
];

const architectureCards = [
  {
    icon: SearchCode,
    title: "Research-led model selection",
    body: "The stack is anchored on a smaller quantized multilingual model because it proved more stable than larger options on an RTX 3050 with 4GB VRAM.",
  },
  {
    icon: FolderKanban,
    title: "Corpus ingestion",
    body: "Source seeds target India Code, Department of Justice, NALSA, Consumer Affairs, and the cybercrime portal, with HTML extraction plus PDF fallback.",
  },
  {
    icon: DatabaseZap,
    title: "Hybrid retrieval",
    body: "Dense embeddings and BM25 are fused together so both plain-language questions and section-style queries perform better.",
  },
  {
    icon: Gavel,
    title: "Legal safeguards",
    body: "The backend appends a mandatory disclaimer and blocks requests aimed at deception, cyber abuse, or evidence tampering.",
  },
  {
    icon: ImageIcon,
    title: "Reserved art system",
    body: "The frontend now uses intentional image placeholders so future visuals can be dropped in without redesigning the layout.",
  },
];

export default function AboutPage() {
  return (
    <SiteShell>
      <section className="card-surface rounded-[2rem] p-6 md:p-8">
        <p className="text-sm font-semibold uppercase tracking-[0.3em] text-brick">System Overview</p>
        <h1 className="mt-4 max-w-4xl text-5xl leading-tight md:text-6xl">
          A full-stack legal assistant with local inference, hybrid RAG, and public-facing guardrails.
        </h1>
        <p className="mt-5 max-w-3xl text-lg leading-8 text-slate">
          This project is organized as a FastAPI backend plus a Next.js frontend. The backend ingests legal sources,
          indexes them into Chroma, retrieves relevant passages, and sends them to a local Ollama-served model.
        </p>
      </section>

      <section className="mt-12 grid gap-5 md:grid-cols-2 xl:grid-cols-3">
        {architectureCards.map(({ icon: Icon, title, body }) => (
          <article key={title} className="card-surface rounded-[2rem] p-6">
            <Icon className="h-8 w-8 text-brass" />
            <h2 className="mt-5 text-3xl">{title}</h2>
            <p className="mt-3 text-sm leading-7 text-slate">{body}</p>
          </article>
        ))}
      </section>

      <section className="mt-12 grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
        <div className="flex flex-col gap-6">
          <section className="card-surface rounded-[2rem] p-6 md:p-8">
            <p className="text-sm font-semibold uppercase tracking-[0.3em] text-slate">Current Defaults</p>
            <div className="mt-5 overflow-hidden rounded-[1.5rem] border border-[color:var(--line)]">
              <table className="min-w-full divide-y divide-[color:var(--line)] text-left text-sm">
                <thead className="bg-white/70 text-slate">
                  <tr>
                    <th className="px-4 py-3 font-semibold">Layer</th>
                    <th className="px-4 py-3 font-semibold">Choice</th>
                    <th className="px-4 py-3 font-semibold">Why</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[color:var(--line)] bg-white/45 text-ink">
                  {modelRows.map((row) => (
                    <tr key={row[0]}>
                      {row.map((cell) => (
                        <td key={cell} className="px-4 py-4 align-top leading-7">
                          {cell}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <section className="card-surface rounded-[2rem] p-6 md:p-8">
            <p className="text-sm font-semibold uppercase tracking-[0.3em] text-slate">Dataset Sources</p>
            <div className="mt-5 overflow-hidden rounded-[1.5rem] border border-[color:var(--line)]">
              <table className="min-w-full divide-y divide-[color:var(--line)] text-left text-sm">
                <thead className="bg-white/70 text-slate">
                  <tr>
                    <th className="px-4 py-3 font-semibold">Domain</th>
                    <th className="px-4 py-3 font-semibold">Source</th>
                    <th className="px-4 py-3 font-semibold">Focus</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[color:var(--line)] bg-white/45 text-ink">
                  {datasetRows.map((row) => (
                    <tr key={row[0]}>
                      {row.map((cell) => (
                        <td key={cell} className="px-4 py-4 align-top leading-7">
                          {cell}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
        </div>

        <div className="grid gap-4">
          <ArtSlot
            icon={ImageIcon}
            eyebrow="Artwork Slot"
            title="Architecture explainer image"
            description="Reserve this for an isometric or editorial visual that explains ingestion, retrieval, and generation in one composition."
            className="aspect-square w-full"
            imageSrc="/images/architecture_explainer.png"
            imageSizes="(min-width: 1280px) 24vw, (min-width: 1024px) 28vw, 100vw"
          />
          <ArtSlot
            icon={Gavel}
            eyebrow="Artwork Slot"
            title="Trust and safety image"
            description="Reserve this for a visual tied to public legal awareness, responsible use, and guidance limits."
            className="aspect-square w-full"
            imageSrc="/images/trust_safety.png"
            imageSizes="(min-width: 1280px) 24vw, (min-width: 1024px) 28vw, 100vw"
          />
        </div>
      </section>
    </SiteShell>
  );
}
