import { ChatShell } from "@/components/chat-shell";
import { SiteShell } from "@/components/site-shell";

export default function ChatPage() {
  return (
    <SiteShell>
      <section className="mb-8 card-surface rounded-[2rem] p-6 md:p-8">
        <p className="text-sm font-semibold uppercase tracking-[0.3em] text-brick">Interactive Assistant</p>
        <h1 className="mt-4 text-5xl leading-tight md:text-6xl">Ask a legal question in ordinary language.</h1>
        <p className="mt-4 max-w-3xl text-lg leading-8 text-slate">
          Use the chat to understand procedures, rights, and complaint channels. You can switch language, request a draft,
          and inspect the sources retrieved for the answer.
        </p>
      </section>
      <ChatShell />
    </SiteShell>
  );
}
