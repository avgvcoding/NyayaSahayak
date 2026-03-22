from __future__ import annotations

import re

from app.core.schemas import LanguagePreference


DEVANAGARI_PATTERN = re.compile(r"[\u0900-\u097F]")
HINDI_HINTS = {
    "kya",
    "kaise",
    "adhikar",
    "shikayat",
    "police",
    "fir",
    "shaadi",
    "talaq",
    "vakil",
    "nyay",
}


def detect_language(text: str) -> LanguagePreference | str:
    lowered = text.lower()
    if DEVANAGARI_PATTERN.search(text):
        return "hi"
    if any(token in lowered for token in HINDI_HINTS):
        return "hi"
    return "en"


def resolve_response_language(preference: LanguagePreference, latest_user_message: str) -> LanguagePreference | str:
    if preference != "auto":
        return preference
    return detect_language(latest_user_message)


def language_instruction(language: LanguagePreference | str) -> str:
    if language == "hi":
        return "Respond in simple Hindi."
    if language == "bilingual":
        return "Respond in simple English first, then provide a Hindi version under a `Hindi` heading."
    return "Respond in simple English."
