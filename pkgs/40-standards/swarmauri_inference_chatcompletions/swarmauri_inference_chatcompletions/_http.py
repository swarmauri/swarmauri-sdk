"""Use the injected provider client, falling back to scoped HTTPX clients."""

from contextlib import asynccontextmanager, contextmanager
from typing import Any

import httpx


def _request(model: Any, method: str, url: str, **kwargs: Any):
    client = getattr(model, "_http_client", None)
    if client is not None:
        return client.request(method, url, **kwargs)
    with httpx.Client(timeout=model.timeout) as fallback:
        return fallback.request(method, url, **kwargs)


async def _arequest(model: Any, method: str, url: str, **kwargs: Any):
    client = getattr(model, "_http_client", None)
    if client is not None:
        return await client.arequest(method, url, **kwargs)
    async with httpx.AsyncClient(timeout=model.timeout) as fallback:
        return await fallback.request(method, url, **kwargs)


@contextmanager
def _stream(model: Any, method: str, url: str, **kwargs: Any):
    client = getattr(model, "_http_client", None)
    if client is not None:
        with client.stream(method, url, **kwargs) as response:
            yield response
        return
    with httpx.Client(timeout=model.timeout) as fallback:
        with fallback.stream(method, url, **kwargs) as response:
            yield response


@asynccontextmanager
async def _astream(model: Any, method: str, url: str, **kwargs: Any):
    client = getattr(model, "_http_client", None)
    if client is not None:
        async with client.astream(method, url, **kwargs) as response:
            yield response
        return
    async with httpx.AsyncClient(timeout=model.timeout) as fallback:
        async with fallback.stream(method, url, **kwargs) as response:
            yield response
