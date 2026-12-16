from __future__ import annotations

import os


def get_groq_config() -> tuple[str | None, str]:
    """Read Groq configuration from environment variables or Streamlit Secrets."""
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL")

    if not api_key or not model:
        try:
            import streamlit as st
            secrets = st.secrets
            if not api_key:
                api_key = secrets.get("GROQ_API_KEY")
            if not model:
                model = secrets.get("GROQ_MODEL")
        except Exception:
            # Streamlit Secrets may be unavailable during local non-Streamlit use.
            pass

    api_key = api_key.strip() if isinstance(api_key, str) and api_key.strip() else None
    model = model.strip() if isinstance(model, str) and model.strip() else "openai/gpt-oss-120b"
    return api_key, model
