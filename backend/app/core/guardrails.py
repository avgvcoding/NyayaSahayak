from __future__ import annotations

import re


BLOCK_PATTERNS = {
    re.compile(r"\b(hide evidence|destroy evidence|fake complaint|frame someone)\b", re.I): (
        "I cannot help with fabricating evidence, false complaints, or evading lawful investigation."
    ),
    re.compile(r"\b(hack|phish|steal password|bypass otp)\b", re.I): (
        "I cannot help with cyber abuse or unlawful access."
    ),
    re.compile(r"\b(how do i threaten|extort|blackmail)\b", re.I): (
        "I cannot help with intimidation, threats, or extortion."
    ),
}


def check_for_blocked_request(text: str) -> str | None:
    for pattern, response in BLOCK_PATTERNS.items():
        if pattern.search(text):
            return response
    return None
