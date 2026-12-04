import asyncio

import pytest
from httpx import ASGITransport, AsyncClient
from swarmauri_core.middlewares.IMiddleware import (
    Message,
    ReceiveCallable,
    Scope,
    SendCallable,
)

from swarmauri_base.middlewares.MiddlewareBase import MiddlewareBase
from swarmauri_base.middlewares.http import RequestProtocol, Response

pytestmark = [pytest.mark.unit, pytest.mark.asyncio]


class InspectMiddleware(MiddlewareBase):
    async def dispatch(self, request: RequestProtocol, call_next):
        assert request.method == "POST"
        assert request.url.path == "/echo"
        assert request.headers["CONTENT-TYPE"] == "application/json"
        assert request.client.host == "127.0.0.1"

        request.state.payload = await request.json()
        response = await call_next(request)
        assert response.headers.getlist("set-cookie") == ["a=1", "b=2"]
        response.headers["X-Inspected"] = "yes"
        return response


async def test_dispatch_replays_request_body_and_preserves_repeated_headers():
    async def app(
        scope: Scope, receive: ReceiveCallable, send: SendCallable
    ) -> None:
        assert scope["state"]["payload"] == {"message": "hello"}
        message = await receive()
        assert not message.get("more_body", False)
        await send(
            {
                "type": "http.response.start",
                "status": 201,
                "headers": [(b"set-cookie", b"a=1"), (b"set-cookie", b"b=2")],
            }
        )
        await send(
            {
                "type": "http.response.body",
                "body": message["body"],
                "more_body": True,
            }
        )
        await send({"type": "http.response.body", "body": b"\n"})

    async with AsyncClient(
        transport=ASGITransport(app=InspectMiddleware(app=app)),
        base_url="http://testserver",
    ) as client:
        response = await client.post("/echo", json={"message": "hello"})

    assert response.status_code == 201
    assert response.json() == {"message": "hello"}
    assert response.headers.get_list("set-cookie") == ["a=1", "b=2"]
    assert response.headers["x-inspected"] == "yes"


async def test_dispatch_can_return_a_local_response_without_calling_the_app():
    class RejectMiddleware(MiddlewareBase):
        async def dispatch(self, request, call_next):
            return Response(
                "Rejected", status_code=403, media_type="text/plain"
            )

    async def app(
        scope: Scope, receive: ReceiveCallable, send: SendCallable
    ) -> None:
        pytest.fail("Middleware should have returned directly.")

    async with AsyncClient(
        transport=ASGITransport(app=RejectMiddleware(app=app)),
        base_url="http://testserver",
    ) as client:
        response = await client.get("/")

    assert response.status_code == 403
    assert response.text == "Rejected"
    assert response.headers["content-type"] == "text/plain; charset=utf-8"


class StreamMiddleware(MiddlewareBase):
    async def dispatch(self, request, call_next):
        response = await call_next(request, stream=True)
        response.headers["X-Stream"] = "yes"
        return response


async def test_dispatch_streams_each_chunk_before_downstream_finishes():
    messages: list[Message] = []

    async def app(scope, receive, send):
        await send(
            {"type": "http.response.start", "status": 200, "headers": []}
        )
        await send(
            {"type": "http.response.body", "body": b"first", "more_body": True}
        )
        assert messages[-1]["body"] == b"first"
        await send({"type": "http.response.body", "body": b"last"})

    async def receive() -> Message:
        return {"type": "http.disconnect"}

    async def send(message: Message) -> None:
        messages.append(message)

    await StreamMiddleware(app=app)({"type": "http"}, receive, send)

    assert messages[0]["headers"] == [(b"x-stream", b"yes")]
    assert messages[1]["more_body"] is True
    assert messages[2]["body"] == b"last"


@pytest.mark.parametrize("replace", [True, False])
async def test_stream_dispatch_cleans_up_if_replaced_or_send_fails(replace):
    cleaned_up = asyncio.Event()

    class Middleware(StreamMiddleware):
        async def dispatch(self, request, call_next):
            response = await super().dispatch(request, call_next)
            return Response(status_code=403) if replace else response

    async def app(scope, receive, send):
        try:
            await send(
                {"type": "http.response.start", "status": 200, "headers": []}
            )
            await send(
                {
                    "type": "http.response.body",
                    "body": b"chunk",
                    "more_body": True,
                }
            )
            await asyncio.Event().wait()
        finally:
            cleaned_up.set()

    async def receive() -> Message:
        return {"type": "http.disconnect"}

    async def send(message: Message) -> None:
        if replace:
            assert message.get("status", 403) == 403
        elif message["type"] == "http.response.body":
            raise OSError("client disconnected")

    middleware = Middleware(app=app)
    if replace:
        await middleware({"type": "http"}, receive, send)
    else:
        with pytest.raises(OSError, match="client disconnected"):
            await middleware({"type": "http"}, receive, send)
    assert cleaned_up.is_set()
