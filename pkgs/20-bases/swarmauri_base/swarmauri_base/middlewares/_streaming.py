"""Relay a downstream ASGI response without buffering its body."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncGenerator, AsyncIterator

from swarmauri_core.middlewares.IMiddleware import (
    ASGIApp,
    Message,
    ReceiveCallable,
    Scope,
    SendCallable,
)

from swarmauri_base.middlewares.http import Headers


async def response_messages(
    app: ASGIApp, scope: Scope, receive: ReceiveCallable
) -> AsyncGenerator[Message, None]:
    """Yield each message and resume the downstream app when it is consumed."""
    loop = asyncio.get_running_loop()
    ready: asyncio.Future[tuple[Message, asyncio.Future[None]]] = (
        loop.create_future()
    )

    async def send(message: Message) -> None:
        delivered: asyncio.Future[None] = loop.create_future()
        ready.set_result((message, delivered))
        await delivered

    async def run_app() -> None:
        await app(scope, receive, send)

    producer = asyncio.create_task(run_app())
    try:
        while True:
            await asyncio.wait(
                (ready, producer), return_when=asyncio.FIRST_COMPLETED
            )
            if not ready.done():
                await producer
                return
            message, delivered = ready.result()
            ready = loop.create_future()
            yield message
            if not delivered.done():
                delivered.set_result(None)
    finally:
        producer.cancel()
        await asyncio.gather(producer, return_exceptions=True)


class StreamingResponse:
    """Expose mutable headers and relay ASGI response events on send."""

    def __init__(
        self,
        start: Message,
        messages: AsyncIterator[Message],
        prefix: list[Message],
    ) -> None:
        self.status_code = start["status"]
        self.headers = Headers(start.get("headers", ()))
        self.media_type = self.headers.get("content-type")
        self._start = start
        self._messages = messages
        self._prefix = prefix

    async def __call__(
        self, scope: Scope, receive: ReceiveCallable, send: SendCallable
    ) -> None:
        for message in self._prefix:
            await send(message)
        await send(
            {
                **self._start,
                "status": self.status_code,
                "headers": self.headers.raw,
            }
        )
        async for message in self._messages:
            await send(message)
