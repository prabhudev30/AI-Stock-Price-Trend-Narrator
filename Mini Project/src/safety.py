from __future__ import annotations

import re

# Block actionable investment recommendations and unsupported future promises.
# Neutral financial education may mention buy, sell, hold, and price targets.
ADVICE_PATTERNS = [
    r"\b(?:i|we)\s+suggest\s+(?:buying|selling|holding|buy|sell|hold)\b",
    r"\b(?:i|we)\s+(?:recommend|advise)\s+(?:this|that|the)\s+(?:stock|share|shares)\b",
    r"\b(?:you should|you must|you ought to|i recommend|we recommend|i advise|we advise)\s+(?:you\s+)?(?:buy|sell|hold|purchase)\b",
    r"\b(?:recommend|recommends|recommended|advise|advises|advised)\s+(?:you\s+)?(?:buying|selling|holding)\b",
    r"\b(?:buy|sell|hold)\s+(?:this|that|the)\s+(?:stock|share|shares)\b",
    r"\bwill\s+(?:rise|fall)\b",
    r"\bguaranteed returns?\b",
    r"\bshould invest\b",
    r"\benter the trade\b",
    r"\bexit the trade\b",
    r"\bshort the stock\b",
]


def contains_prohibited_advice(text: str) -> bool:
    if not isinstance(text, str) or not text.strip():
        return True

    return any(
        re.search(pattern, text, flags=re.IGNORECASE)
        for pattern in ADVICE_PATTERNS
    )


def validate_narrative(text: str) -> tuple[bool, str]:
    if not isinstance(text, str) or not text.strip():
        return False, "The AI returned an empty response."

    if contains_prohibited_advice(text):
        return False, "The response was blocked by the responsible-AI safety check."

    return True, text.strip()
