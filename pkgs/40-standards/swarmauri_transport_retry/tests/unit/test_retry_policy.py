from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from importlib.metadata import distribution

import httpx
import pytest
from swarmauri_transport_retry import (
    ExponentialBackoffRetryPolicy,
    RetryingHttpClient,
)


class Response:
    status_code = 429
    headers = {"Retry-After": "7"}


def test_policy_respects_method_attempt_and_retry_after():
    policy = ExponentialBackoffRetryPolicy(max_attempts=3)
    response = Response()

    assert policy.should_retry(method="GET", attempt=1, response=response)
    assert not policy.should_retry(method="POST", attempt=1, response=response)
    assert not policy.should_retry(method="GET", attempt=3, response=response)
    assert policy.delay_seconds(attempt=1, response=response) == 7


class FakeResponse:
    status_code = 429

    def __init__(self, headers):
        self.headers = headers


@pytest.mark.parametrize("name", ["Retry-After", "retry-after", "ReTrY-AfTeR"])
def test_retry_after_header_name_is_case_insensitive(name):
    policy = ExponentialBackoffRetryPolicy(jitter_ratio=0.0)
    response = FakeResponse({name: "7"})

    assert policy.delay_seconds(attempt=1, response=response) == 7


def test_retry_after_supports_case_insensitive_header_objects():
    headers = httpx.Headers({"retry-after": "7"})
    policy = ExponentialBackoffRetryPolicy(jitter_ratio=0.0)

    assert policy.delay_seconds(attempt=1, response=FakeResponse(headers)) == 7


def test_retry_after_keeps_maximum_delay_and_http_dates():
    policy = ExponentialBackoffRetryPolicy(jitter_ratio=0.0, maximum_delay=5.0)
    capped = FakeResponse({"retry-after": "60"})
    future = format_datetime(
        datetime.now(timezone.utc) + timedelta(seconds=3600), usegmt=True
    )
    dated = FakeResponse({"retry-after": future})

    assert policy.delay_seconds(attempt=1, response=capped) == 5.0
    assert policy.delay_seconds(attempt=1, response=dated) == 5.0


@pytest.mark.parametrize("headers", [{}, {"retry-after": "soon"}])
def test_retry_after_missing_or_malformed_uses_backoff(headers):
    policy = ExponentialBackoffRetryPolicy(jitter_ratio=0.0)

    assert policy.delay_seconds(
        attempt=1, response=FakeResponse(headers)
    ) == policy.delay_seconds(attempt=1)


def test_retry_after_ignored_when_disabled():
    policy = ExponentialBackoffRetryPolicy(
        jitter_ratio=0.0, respect_retry_after=False
    )
    response = FakeResponse({"retry-after": "7"})

    assert policy.delay_seconds(attempt=1, response=response) == (
        policy.delay_seconds(attempt=1)
    )


def test_policy_validates_configuration():
    try:
        ExponentialBackoffRetryPolicy(max_attempts=0)
    except ValueError as error:
        assert "max_attempts" in str(error)
    else:
        raise AssertionError("invalid max_attempts was accepted")


def test_package_metadata_and_entry_point():
    transport_entries = {
        entry.name: entry
        for entry in distribution("swarmauri_transport_retry").entry_points
        if entry.group == "swarmauri.transports"
    }
    assert transport_entries["RetryingHttpClient"].load() is RetryingHttpClient
