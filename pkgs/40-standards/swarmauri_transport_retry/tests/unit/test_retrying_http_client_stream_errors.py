"""Regression tests for error handling in RetryingHttpClient streaming paths.

A caller-side ``HttpRequestError`` raised while consuming an already-yielded
stream response must propagate unchanged: the response has already been
handed over, so retrying would duplicate the upstream request and the
attempted re-yield from a context manager that received an exception can
only fail with ``RuntimeError``, masking the original error.
"""

from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager, contextmanager

import pytest

from swarmauri_core.transports.http_errors import HttpRequestError
from swarmauri_transport_retry.ExponentialBackoffRetryPolicy import (
    ExponentialBackoffRetryPolicy,
)
from swarmauri_transport_retry.RetryingHttpClient import RetryingHttpClient


class FakeStreamResponse:
    """Minimal stream response with the attributes the policy inspects."""

    def __init__(self, status_code: int = 200, headers: dict | None = None):
        self.status_code = status_code
        self.headers = headers if headers is not None else {}


class FakeStreamClient:
    """Scripted sync stream client yielding responses or raising errors."""

    def __init__(self, script):
        self.script = list(script)
        self.calls = []

    @contextmanager
    def stream(self, method, path, *, headers=None, body=b"", **kwargs):
        self.calls.append((method, path))
        item = self.script.pop(0)
        if isinstance(item, Exception):
            raise item
        yield item


class FakeAsyncStreamClient:
    """Scripted async stream client yielding responses or raising errors."""

    def __init__(self, script):
        self.script = list(script)
        self.calls = []

    @asynccontextmanager
    async def astream(self, method, path, *, headers=None, body=b"", **kwargs):
        self.calls.append((method, path))
        item = self.script.pop(0)
        if isinstance(item, Exception):
            raise item
        yield item


def make_policy(**overrides):
    kwargs = {
        "max_attempts": 3,
        "base_delay": 0.5,
        "jitter_ratio": 0.0,
    }
    kwargs.update(overrides)
    return ExponentialBackoffRetryPolicy(**kwargs)


def test_stream_caller_error_after_yield_is_not_retried():
    client = FakeStreamClient([FakeStreamResponse(200)])
    sleeps = []
    retrying = RetryingHttpClient(
        client=client,
        policy=make_policy(),
        sleep=sleeps.append,
    )
    error = HttpRequestError("caller-side failure")

    with pytest.raises(HttpRequestError) as excinfo:
        with retrying.stream("GET", "/v1/stream") as response:
            assert response.status_code == 200
            raise error

    assert excinfo.value is error
    assert client.calls == [("GET", "/v1/stream")]
    assert sleeps == []


def test_stream_retries_error_raised_while_opening_stream():
    client = FakeStreamClient(
        [HttpRequestError("connection reset"), FakeStreamResponse(200)]
    )
    sleeps = []
    retrying = RetryingHttpClient(
        client=client,
        policy=make_policy(),
        sleep=sleeps.append,
    )

    with retrying.stream("GET", "/v1/stream") as response:
        assert response.status_code == 200

    assert client.calls == [("GET", "/v1/stream")] * 2
    assert sleeps == [0.5]


def test_stream_retries_retryable_status_before_yield():
    client = FakeStreamClient(
        [FakeStreamResponse(503), FakeStreamResponse(200)]
    )
    sleeps = []
    retrying = RetryingHttpClient(
        client=client,
        policy=make_policy(),
        sleep=sleeps.append,
    )
    yielded = []

    with retrying.stream("GET", "/v1/stream") as response:
        yielded.append(response)
        assert response.status_code == 200

    assert len(yielded) == 1
    assert client.calls == [("GET", "/v1/stream")] * 2
    assert sleeps == [0.5]


def test_astream_caller_error_after_yield_is_not_retried():
    client = FakeAsyncStreamClient([FakeStreamResponse(200)])
    sleeps = []

    async def async_sleep(seconds):
        sleeps.append(seconds)

    retrying = RetryingHttpClient(
        client=client,
        policy=make_policy(),
        async_sleep=async_sleep,
    )
    error = HttpRequestError("caller-side failure")

    async def scenario():
        with pytest.raises(HttpRequestError) as excinfo:
            async with retrying.astream("GET", "/v1/stream") as response:
                assert response.status_code == 200
                raise error
        return excinfo.value

    raised = asyncio.run(scenario())

    assert raised is error
    assert client.calls == [("GET", "/v1/stream")]
    assert sleeps == []


def test_astream_retries_error_raised_while_opening_stream():
    client = FakeAsyncStreamClient(
        [HttpRequestError("connection reset"), FakeStreamResponse(200)]
    )
    sleeps = []

    async def async_sleep(seconds):
        sleeps.append(seconds)

    retrying = RetryingHttpClient(
        client=client,
        policy=make_policy(),
        async_sleep=async_sleep,
    )

    async def scenario():
        async with retrying.astream("GET", "/v1/stream") as response:
            assert response.status_code == 200

    asyncio.run(scenario())

    assert client.calls == [("GET", "/v1/stream")] * 2
    assert sleeps == [0.5]


def test_astream_retries_retryable_status_before_yield():
    client = FakeAsyncStreamClient(
        [FakeStreamResponse(503), FakeStreamResponse(200)]
    )
    sleeps = []

    async def async_sleep(seconds):
        sleeps.append(seconds)

    retrying = RetryingHttpClient(
        client=client,
        policy=make_policy(),
        async_sleep=async_sleep,
    )
    yielded = []

    async def scenario():
        async with retrying.astream("GET", "/v1/stream") as response:
            yielded.append(response)
            assert response.status_code == 200

    asyncio.run(scenario())

    assert len(yielded) == 1
    assert client.calls == [("GET", "/v1/stream")] * 2
    assert sleeps == [0.5]
