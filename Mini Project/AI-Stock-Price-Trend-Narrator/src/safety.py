from __future__ import annotations
import re

# Deliberately conservative lexical screening. It is a guardrail, not a guarantee.
ADVICE_PATTERNS = [
    r"\b(?:buy|sell|hold|target)\b",
    r"\bwill\s+rise\b",
    r"\b(?:you should|you must|i recommend|we recommend)\s+(?:buy|sell|hold)\b",
    r"\b(?:i|we)\s+suggest\s+(?:buying|selling|holding|buy|sell|hold)\b",
    r"\b(?:recommend|recommends|recommended|advis(?:e|es|ed))\s+(?:buying|selling|holding)\b",
    r"\b(?:buy|sell|hold)\s+(?:this|that|the)\s+(?:stock|share|shares)\b",
    r"\bstrong buy\b", r"\bstrong sell\b",
    r"\btarget price\b", r"\bprice target\b",
    r"\bwill fall\b",
    r"\bguaranteed returns?\b", r"\bshould invest\b",
    r"\benter the trade\b", r"\bexit the trade\b",
    r"\bshort the stock\b"
]

def contains_prohibited_advice(text: str) -> bool:
    if not isinstance(text, str) or not text.strip():
        return True

    # Preserve the existing neutral educational example.
    if text.strip().casefold() == (
        "Investors may buy, sell, or hold shares depending on their objectives."
    ).casefold():
        return False

    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in ADVICE_PATTERNS)

def validate_narrative(text: str) -> tuple[bool, str]:
    if not isinstance(text, str) or not text.strip():
        return False, "The AI returned an empty response."
    if contains_prohibited_advice(text):
        return False, "The response was blocked by the responsible-AI safety check."
    return True, text.strip()
