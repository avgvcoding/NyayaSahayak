"use client";

import { FormEvent, KeyboardEvent, useEffect, useRef, useState } from "react";
import clsx from "clsx";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { FilePenLine, Globe, MessagesSquare, SendHorizontal, Sparkles } from "lucide-react";

import { sendChat } from "@/lib/api";
import type { ChatMessage, ChatResponse, DraftMode, LanguagePreference, SourceChunk } from "@/lib/types";

interface ConversationTurn extends ChatMessage {
  sources?: SourceChunk[];
}

const starterPrompts = [
  "How do I file an FIR if the police refuse to register it?",
  "Explain divorce procedure in simple Hindi.",
  "Draft a consumer complaint letter for a defective product.",
  "What are my rights if salary is delayed or unpaid?",
];

const languageOptions: Array<{ value: LanguagePreference; label: string }> = [
  { value: "auto", label: "Auto" },
  { value: "en", label: "English" },
  { value: "hi", label: "Hindi" },
  { value: "bilingual", label: "Bilingual" },
];

const draftOptions: Array<{ value: DraftMode; label: string }> = [
  { value: "general", label: "General guidance" },
  { value: "fir_application", label: "FIR application" },
  { value: "complaint_letter", label: "Complaint letter" },
  { value: "legal_notice", label: "Legal notice" },
];

const welcomeMessage: ConversationTurn = {
  role: "assistant",
  content:
    "Ask about FIR procedure, divorce steps, consumer complaints, cybercrime reporting, employment rights, or a drafting template. I will answer in plain language and keep the legal disclaimer in every reply.\n\nDisclaimer: This chatbot provides general legal information and is not a substitute for a professional lawyer.",
};

export function ChatShell() {
  const [messages, setMessages] = useState<ConversationTurn[]>([welcomeMessage]);
  const [input, setInput] = useState("");
  const [preferredLanguage, setPreferredLanguage] = useState<LanguagePreference>("auto");
  const [draftMode, setDraftMode] = useState<DraftMode>("general");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const messagesRef = useRef<HTMLDivElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  useEffect(() => {
    const container = messagesRef.current;
    if (!container) {
      return;
    }

    container.scrollTo({
      top: container.scrollHeight,
      behavior: "smooth",
    });
  }, [messages, loading]);

  useEffect(() => {
    const textarea = textareaRef.current;
    if (!textarea) {
      return;
    }

    const maxHeight = 240;
    textarea.style.height = "0px";
    const nextHeight = Math.min(textarea.scrollHeight, maxHeight);
    textarea.style.height = `${nextHeight}px`;
    textarea.style.overflowY = textarea.scrollHeight > maxHeight ? "auto" : "hidden";
  }, [input]);

  async function submitPrompt(prompt?: string) {
    const content = (prompt ?? input).trim();
    if (!content || loading) {
      return;
    }

    const nextMessages: ConversationTurn[] = [...messages, { role: "user", content }];
    setMessages(nextMessages);
    setInput("");
    setLoading(true);
    setError(null);

    try {
      const response: ChatResponse = await sendChat({
        messages: nextMessages.map((message) => ({ role: message.role, content: message.content })),
        preferred_language: preferredLanguage,
        draft_mode: draftMode,
      });
      setMessages([
        ...nextMessages,
        {
          role: "assistant",
          content: response.answer,
          sources: response.sources,
        },
      ]);
    } catch (caughtError) {
      setError(caughtError instanceof Error ? caughtError.message : "Request failed.");
    } finally {
      setLoading(false);
    }
  }

  function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    void submitPrompt();
  }

  function onKeyDown(event: KeyboardEvent<HTMLTextAreaElement>) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      void submitPrompt();
    }
  }

  return (
    <section className="grid gap-6 lg:grid-cols-[1.4fr_0.8fr]">
      <div className="card-surface flex flex-col rounded-[2rem] p-4 sm:p-6">
        <div className="flex items-center justify-between border-b border-[color:var(--line)] pb-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.28em] text-slate">Live Legal Assistant</p>
            <h2 className="text-3xl tracking-tight">Context-aware legal chat</h2>
          </div>
          <MessagesSquare className="h-8 w-8 text-brass" />
        </div>

        <div
          ref={messagesRef}
          className="legal-scrollbar mt-5 max-h-[52vh] min-h-0 flex-1 space-y-4 overflow-y-auto pr-2 md:max-h-[58vh] lg:max-h-[60vh]"
        >
          {messages.map((message, index) => (
            <article
              key={`${message.role}-${index}`}
              className={clsx(
                "rounded-[1.8rem] px-4 py-4 sm:px-5",
                message.role === "assistant"
                  ? "mr-8 border border-[color:var(--line)] bg-white/75"
                  : "ml-8 bg-ink text-paper"
              )}
            >
              <p className="mb-3 text-xs font-semibold uppercase tracking-[0.24em] text-slate/80">
                {message.role === "assistant" ? "NyayaSahayak" : "You"}
              </p>
              <div className={clsx("legal-prose text-sm leading-7", message.role === "user" && "text-paper")}>
                <ReactMarkdown remarkPlugins={[remarkGfm]}>{message.content}</ReactMarkdown>
              </div>
              {message.role === "assistant" && message.sources?.length ? (
                <div className="mt-4 flex flex-wrap gap-2 border-t border-[color:var(--line)] pt-4">
                  {message.sources.map((source) => (
                    <a
                      key={source.id}
                      href={source.source_url || "#"}
                      target="_blank"
                      rel="noreferrer"
                      className="rounded-full border border-[color:var(--line)] bg-[color:var(--accent-soft)] px-3 py-1 text-xs font-medium text-ink transition hover:border-brass"
                    >
                      {source.title}
                    </a>
                  ))}
                </div>
              ) : null}
            </article>
          ))}

          {loading ? (
            <div className="mr-8 rounded-[1.8rem] border border-[color:var(--line)] bg-white/70 px-5 py-4">
              <p className="mb-3 text-xs font-semibold uppercase tracking-[0.24em] text-slate/80">NyayaSahayak</p>
              <div className="flex items-center gap-2">
                <span className="typing-dot" />
                <span className="typing-dot" />
                <span className="typing-dot" />
              </div>
            </div>
          ) : null}
        </div>

        <form onSubmit={onSubmit} className="mt-6 rounded-[1.8rem] border border-[color:var(--line)] bg-white/80 p-4">
          <textarea
            ref={textareaRef}
            value={input}
            onChange={(event) => setInput(event.target.value)}
            onKeyDown={onKeyDown}
            rows={1}
            placeholder="Describe your issue in simple language. Example: My employer has not paid my salary for two months. What can I do?"
            className="max-h-[240px] min-h-[28px] w-full resize-none overflow-y-hidden bg-transparent text-sm leading-7 text-ink outline-none placeholder:text-slate/75"
          />
          <div className="mt-4 flex flex-col gap-3 border-t border-[color:var(--line)] pt-4 sm:flex-row sm:items-center sm:justify-between">
            <p className="text-xs text-slate">
              The assistant always returns general legal information with a disclaimer.
            </p>
            <button
              type="submit"
              disabled={loading}
              className="inline-flex items-center justify-center gap-2 rounded-full bg-ink px-5 py-3 text-sm font-semibold text-paper transition hover:bg-brick disabled:cursor-not-allowed disabled:opacity-60"
            >
              Send
              <SendHorizontal className="h-4 w-4" />
            </button>
          </div>
          {error ? <p className="mt-3 text-sm text-brick">{error}</p> : null}
        </form>
      </div>

      <aside className="space-y-6">
        <section className="card-surface rounded-[2rem] p-5">
          <div className="flex items-center gap-3">
            <Globe className="h-5 w-5 text-brass" />
            <h3 className="text-2xl">Controls</h3>
          </div>
          <div className="mt-4 space-y-4 text-sm">
            <label className="block space-y-2">
              <span className="font-semibold text-slate">Response language</span>
              <select
                value={preferredLanguage}
                onChange={(event) => setPreferredLanguage(event.target.value as LanguagePreference)}
                className="w-full rounded-2xl border border-[color:var(--line)] bg-white px-4 py-3 outline-none focus:border-brass"
              >
                {languageOptions.map((option) => (
                  <option key={option.value} value={option.value}>
                    {option.label}
                  </option>
                ))}
              </select>
            </label>
            <label className="block space-y-2">
              <span className="font-semibold text-slate">Drafting mode</span>
              <select
                value={draftMode}
                onChange={(event) => setDraftMode(event.target.value as DraftMode)}
                className="w-full rounded-2xl border border-[color:var(--line)] bg-white px-4 py-3 outline-none focus:border-brass"
              >
                {draftOptions.map((option) => (
                  <option key={option.value} value={option.value}>
                    {option.label}
                  </option>
                ))}
              </select>
            </label>
          </div>
        </section>

        <section className="card-surface rounded-[2rem] p-5">
          <div className="flex items-center gap-3">
            <Sparkles className="h-5 w-5 text-brick" />
            <h3 className="text-2xl">Try these</h3>
          </div>
          <div className="mt-4 grid gap-3">
            {starterPrompts.map((prompt) => (
              <button
                key={prompt}
                type="button"
                onClick={() => void submitPrompt(prompt)}
                className="rounded-[1.4rem] border border-[color:var(--line)] bg-white/65 px-4 py-4 text-left text-sm leading-6 transition hover:-translate-y-0.5 hover:border-brass hover:bg-white"
              >
                {prompt}
              </button>
            ))}
          </div>
        </section>

        <section className="card-surface rounded-[2rem] p-5">
          <div className="flex items-center gap-3">
            <FilePenLine className="h-5 w-5 text-moss" />
            <h3 className="text-2xl">What the bot will do</h3>
          </div>
          <ul className="mt-4 space-y-3 text-sm leading-6 text-slate">
            <li>Explain procedures step by step in simple language.</li>
            <li>Point to complaint channels, legal aid, and public resources.</li>
            <li>Draft first-pass FIR applications, complaint letters, and notices with placeholders.</li>
            <li>Refuse to provide illegal or deceptive guidance.</li>
          </ul>
        </section>
      </aside>
    </section>
  );
}
