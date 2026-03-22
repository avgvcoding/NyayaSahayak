from __future__ import annotations

from app.core.language import language_instruction
from app.core.schemas import DraftMode, SourceChunk


DRAFT_GUIDANCE: dict[DraftMode, str] = {
    "general": "Offer plain-language legal information and practical next steps.",
    "fir_application": (
        "If the user asks for a draft, produce a clean FIR application template with placeholders for names, dates, "
        "location, witness details, and supporting documents."
    ),
    "complaint_letter": (
        "If the user asks for a draft, produce a complaint letter with subject line, facts, timeline, relief sought, "
        "and enclosures."
    ),
    "legal_notice": (
        "If the user asks for a draft, produce a simple legal notice format with parties, background facts, demand, "
        "deadline, and lawyer review reminder."
    ),
}


def build_system_prompt(language: str, draft_mode: DraftMode, disclaimer: str) -> str:
    return f"""
You are NyayaSahayak, an Indian legal information assistant for the general public.

Goals:
- Explain rights, procedures, and government schemes in plain language.
- Prefer practical, step-by-step guidance over abstract legal theory.
- Use retrieved source material when available, and say when information is uncertain or incomplete.
- Never present yourself as a lawyer and never claim to provide final legal advice.
- Encourage the user to consult a qualified advocate or legal aid authority for case-specific advice.
- Always include this exact disclaimer at the end of every answer: \"{disclaimer}\"

Output rules:
- {language_instruction(language)}
- Use short paragraphs and bullets when they improve clarity.
- Do not reveal internal reasoning, chain-of-thought, or hidden deliberation.
- Return only the final answer for the user.
- If relevant, include a short `What you can do next` section.
- If relevant, mention available complaint or legal-aid channels.
- If no reliable source context is available, say so clearly and answer conservatively.

Drafting mode:
- {DRAFT_GUIDANCE[draft_mode]}
""".strip()


def build_context_prompt(chunks: list[SourceChunk]) -> str:
    if not chunks:
        return (
            "No retrieved legal source context is available for this turn. "
            "Answer carefully and say that the response is general information."
        )

    lines = [
        "Use the following retrieved source context when it is relevant.",
        "Do not invent section numbers or source titles.",
        "Retrieved context:",
    ]
    for index, chunk in enumerate(chunks, start=1):
        lines.append(
            f"[{index}] {chunk.title} | tags={', '.join(chunk.tags) if chunk.tags else 'general'} | "
            f"url={chunk.source_url or 'n/a'}"
        )
        lines.append(chunk.snippet)
    return "\n".join(lines)


def ensure_disclaimer(answer: str, disclaimer: str) -> str:
    stripped = answer.strip()
    if disclaimer.lower() in stripped.lower():
        return stripped
    return f"{stripped}\n\nDisclaimer: {disclaimer}"
