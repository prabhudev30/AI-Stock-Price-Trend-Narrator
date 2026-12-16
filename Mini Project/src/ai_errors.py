from groq import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)


def format_ai_error(error: Exception) -> str:
    """Return a safe, actionable message without exposing provider details."""
    if isinstance(error, RateLimitError):
        return "The AI service rate limit was reached. Please wait briefly and retry."

    if isinstance(error, AuthenticationError):
        return "AI service authentication failed. Check the provider secret configuration."

    if isinstance(error, APITimeoutError):
        return "The AI request timed out. Please retry."

    if isinstance(error, APIConnectionError):
        return "Unable to connect to the AI service. Check your connection and retry."

    if isinstance(error, APIStatusError):
        return "The AI provider returned an error. Please retry later."

    return "An unexpected AI service error occurred. Please retry later."
