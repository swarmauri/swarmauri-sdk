from __future__ import annotations

from contextlib import AsyncExitStack, aclosing
from typing import Any, Literal, overload

from swarmauri_core.middlewares.IMiddleware import (
    ASGIApp,
    IMiddleware,
    Message,
    ReceiveCallable,
    Scope,
    SendCallable,
)

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.middlewares._streaming import (
    StreamingResponse,
    response_messages,
)
from swarmauri_base.middlewares.http import (
    CallNext,
    HTTPException,
    JSONResponse,
    Request,
    RequestProtocol,
    Response,
)


@ComponentBase.register_model()
class MiddlewareBase(IMiddleware, ComponentBase):
    """Base class for all middleware implementations."""

    resource: str | None = ResourceTypes.MIDDLEWARE.value

    def __init__(self, app: ASGIApp | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)

        async def _noop_app(
            scope: Scope, receive: ReceiveCallable, send: SendCallable
        ) -> None:
            return None

        self._app: ASGIApp = app or _noop_app

    def bind(self, app: ASGIApp) -> None:
        """Bind the downstream ASGI application to the middleware."""

        self._app = app

    @property
    def app(self) -> ASGIApp:
        return self._app

    async def call_next(
        self, scope: Scope, receive: ReceiveCallable, send: SendCallable
    ) -> None:
        """Invoke the next ASGI application in the chain."""

        await self.app(scope, receive, send)

    async def on_scope(self, scope: Scope) -> Scope:
        """Hook executed when the middleware receives a scope."""

        return scope

    async def on_receive(self, scope: Scope, message: Message) -> Message:
        """Hook executed for every message received from the client."""

        return message

    async def on_send(self, scope: Scope, message: Message) -> Message:
        """Hook executed before messages are sent to the client."""

        return message

    async def dispatch(
        self,
        request: RequestProtocol,
        call_next: CallNext,
    ) -> ASGIApp:
        """ASGI-compatible dispatch hook.

        Subclasses can override this method to implement traditional request
        processing logic. By default the middleware simply forwards the request
        to the next component in the chain.
        """

        return await call_next(request)

    def _uses_custom_dispatch(self) -> bool:
        return type(self).dispatch is not MiddlewareBase.dispatch

    async def _dispatch_with_request(
        self, scope: Scope, receive: ReceiveCallable, send: SendCallable
    ) -> None:
        incoming = Request(scope, receive=receive)

        async def buffered_response(
            downstream_receive: ReceiveCallable,
        ) -> Response:
            status_code: int = 200
            response_headers: list[tuple[bytes, bytes]] = []
            body_chunks: list[bytes] = []

            async def send_wrapper(message: Message) -> None:
                nonlocal status_code, response_headers
                message_type = message.get("type")
                if message_type == "http.response.start":
                    status_code = message.get("status", 200)
                    response_headers = list(message.get("headers", []))
                elif message_type == "http.response.body":
                    body_chunks.append(message.get("body", b""))
                else:
                    await send(message)

            await self.app(scope, downstream_receive, send_wrapper)

            return Response(
                content=b"".join(body_chunks),
                status_code=status_code,
                raw_headers=response_headers,
            )

        async with AsyncExitStack() as streams:

            @overload
            async def call_next(
                request: RequestProtocol, *, stream: Literal[False] = False
            ) -> Response: ...

            @overload
            async def call_next(
                request: RequestProtocol, *, stream: Literal[True]
            ) -> StreamingResponse: ...

            async def call_next(
                request: RequestProtocol, *, stream: bool = False
            ) -> Response | StreamingResponse:
                downstream_receive = (
                    incoming._downstream_receive()
                    if request is incoming
                    else request.receive
                )
                if not stream:
                    return await buffered_response(downstream_receive)
                messages = await streams.enter_async_context(
                    aclosing(
                        response_messages(self.app, scope, downstream_receive)
                    )
                )
                prefix = []
                async for message in messages:
                    if message["type"] == "http.response.start":
                        return StreamingResponse(message, messages, prefix)
                    if message["type"] != "http.response.debug":
                        raise RuntimeError(
                            "Downstream app sent an event before "
                            "starting the HTTP response."
                        )
                    prefix.append(message)
                raise RuntimeError(
                    "Downstream app completed without starting "
                    "the HTTP response."
                )

            try:
                response = await self.dispatch(incoming, call_next)
            except HTTPException as exc:
                response = JSONResponse(
                    {"detail": exc.detail}, exc.status_code, exc.headers
                )
            await response(scope, receive, send)

    async def __call__(
        self, scope: Scope, receive: ReceiveCallable, send: SendCallable
    ) -> None:
        scope = await self.on_scope(scope)

        async def wrapped_receive() -> Message:
            message = await receive()
            return await self.on_receive(scope, message)

        async def wrapped_send(message: Message) -> None:
            filtered = await self.on_send(scope, message)
            await send(filtered)

        if scope.get("type") == "http" and self._uses_custom_dispatch():
            await self._dispatch_with_request(
                scope, wrapped_receive, wrapped_send
            )
            return

        await self.call_next(scope, wrapped_receive, wrapped_send)
