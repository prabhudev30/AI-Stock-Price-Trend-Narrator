from groq import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)

from src.ai_errors import format_ai_error


class FakeRateLimitError(RateLimitError):
    def __init__(self):
        Exception.__init__(self, "private provider detail")


class FakeAuthenticationError(AuthenticationError):
    def __init__(self):
        Exception.__init__(self, "private provider detail")


class FakeTimeoutError(APITimeoutError):
    def __init__(self):
        Exception.__init__(self, "private provider detail")


class FakeConnectionError(APIConnectionError):
    def __init__(self):
        Exception.__init__(self, "private provider detail")


class FakeStatusError(APIStatusError):
    def __init__(self):
        Exception.__init__(self, "private provider detail")


def test_rate_limit_message():
    result = format_ai_error(FakeRateLimitError())
    assert "rate limit" in result.lower()


def test_authentication_message():
    result = format_ai_error(FakeAuthenticationError())
    assert "authentication" in result.lower()


def test_timeout_message():
    result = format_ai_error(FakeTimeoutError())
    assert "timed out" in result.lower()


def test_connection_message():
    result = format_ai_error(FakeConnectionError())
    assert "connect" in result.lower()


def test_provider_status_message():
    result = format_ai_error(FakeStatusError())
    assert "provider returned an error" in result.lower()


def test_unknown_error_message():
    result = format_ai_error(RuntimeError("private provider detail"))
    assert "unexpected ai service error" in result.lower()


def test_provider_details_are_not_exposed():
    result = format_ai_error(RuntimeError("secret-detail-must-not-appear"))
    assert "secret-detail-must-not-appear" not in result
