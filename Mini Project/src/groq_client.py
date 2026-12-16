from __future__ import annotations
from groq import Groq
from src.groq_config import get_groq_config

SYSTEM_PROMPT = """You are a cautious financial-data educator.
Explain only historical observations in the supplied data.
Never recommend buying, selling, or holding any security.
Never predict future prices or imply guaranteed outcomes.
Do not introduce numbers absent from the supplied statistics.
Use plain language, distinguish observation from interpretation,
and mention limitations when the sample is small.
Explain volatility as a historical measure of variation. Do not derive
additional ratios or comparisons that are not explicitly supplied.
Return concise paragraphs with no trading instructions."""

def generate_narrative(stats: dict, symbol: str, model: str | None = None) -> str:
    api_key, configured_model = get_groq_config()
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured. Add it to .env or Streamlit Secrets.")
    model = model or configured_model
    client = Groq(api_key=api_key, timeout=25.0, max_retries=1)
    user_content = (
        f"Explain the historical data for symbol {symbol}. "
        f"Use only these calculated statistics: {stats}. "
        "Do not give investment advice or future predictions."
    )
    response = client.chat.completions.create(
        model=model,
        temperature=0.2,
        max_tokens=450,
        timeout=25.0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ],
    )
    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("The AI provider returned an empty response.")
    return content


def generate_comparison(stats_a: dict, symbol_a: str, stats_b: dict, symbol_b: str) -> str:
    api_key, configured_model = get_groq_config()
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured. Add it to .env or Streamlit Secrets.")
    client = Groq(api_key=api_key, timeout=25.0, max_retries=1)
    prompt = (
        f"Compare historical observations for {symbol_a}: {stats_a} and "
        f"{symbol_b}: {stats_b}. Use only these statistics. Explain similarities "
        "and differences neutrally. Do not rank them as investments, recommend either, "
        "or predict future prices. Do not invent numbers."
    )
    response = client.chat.completions.create(
        model=configured_model,
        temperature=0.2, max_tokens=450, timeout=25.0,
        messages=[{"role":"system", "content":SYSTEM_PROMPT}, {"role":"user", "content":prompt}],
    )
    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("The AI provider returned an empty response.")
    return content

def generate_term_explanation(term: str) -> str:
    api_key, configured_model = get_groq_config()
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured. Add it to .env or Streamlit Secrets.")
    client = Groq(api_key=api_key, timeout=25.0, max_retries=1)
    response = client.chat.completions.create(
        model=configured_model,
        temperature=0.2, max_tokens=220, timeout=25.0,
        messages=[{"role":"system", "content":SYSTEM_PROMPT},
                  {"role":"user", "content":f"Explain {term} simply for a beginner. Keep it educational and historical-data focused. No investment advice or predictions."}],
    )
    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("The AI provider returned an empty response.")
    return content
