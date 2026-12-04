"""Provide request and response objects for ASGI middleware dispatch."""

from __future__ import annotations

import json
from collections.abc import (
    AsyncIterator,
    Iterable,
    Iterator,
    Mapping,
    MutableMapping,
)
from typing import Any, Literal, NamedTuple, Protocol, overload
from urllib.parse import SplitResult, urlunsplit

from swarmauri_core.middlewares.IMiddleware import (
    Message,
    ReceiveCallable,
    Scope,
    SendCallable,
)


class Headers(MutableMapping[str, str]):
    """Expose case-insensitive HTTP headers while retaining repeated fields."""

    def __init__(self, raw: Iterable[tuple[bytes, bytes]] = ()) -> None:
        self.raw = [(key.lower(), value) for key, value in raw]

    def __getitem__(self, key: str) -> str:
        encoded = key.lower().encode("latin-1")
        for name, value in self.raw:
            if name == encoded:
                return value.decode("latin-1")
        raise KeyError(key)

    def __setitem__(self, key: str, value: str) -> None:
        encoded = key.lower().encode("latin-1")
        field = (encoded, value.encode("latin-1"))
        first = next(
            (i for i, (name, _) in enumerate(self.raw) if name == encoded),
            None,
        )
        if first is None:
            self.raw.append(field)
        else:
            self.raw[first:] = [
                field,
                *(
                    pair
                    for pair in self.raw[first + 1 :]
                    if pair[0] != encoded
                ),
            ]

    def __delitem__(self, key: str) -> None:
        encoded = key.lower().encode("latin-1")
        remaining = [pair for pair in self.raw if pair[0] != encoded]
        if len(remaining) == len(self.raw):
            raise KeyError(key)
        self.raw[:] = remaining

    def __iter__(self) -> Iterator[str]:
        return iter(
            dict.fromkeys(key.decode("latin-1") for key, _ in self.raw)
        )

    def __len__(self) -> int:
        return len(set(key for key, _ in self.raw))

    def getlist(self, key: str) -> list[str]:
        """Return all values for a field in wire order."""
        encoded = key.lower().encode("latin-1")
        return [
            value.decode("latin-1")
            for name, value in self.raw
            if name == encoded
        ]

    def append(self, key: str, value: str) -> None:
        """Append a field without replacing any existing value."""
        self.raw.append(
            (key.lower().encode("latin-1"), value.encode("latin-1"))
        )


class Address(NamedTuple):
    """Represent the peer address supplied in the ASGI scope."""

    host: str
    port: int


class URL(SplitResult):
    """Expose the parts and string representation of the incoming URL."""

    def __str__(self) -> str:
        return urlunsplit(self)


class _State:
    def __init__(self, values: dict[str, Any]) -> None:
        self.__dict__ = values


class _URLProtocol(Protocol):
    @property
    def path(self) -> str: ...

    @property
    def scheme(self) -> str: ...

    @property
    def query(self) -> str: ...


class _AddressProtocol(Protocol):
    @property
    def host(self) -> str: ...

    @property
    def port(self) -> int: ...


class RequestProtocol(Protocol):
    """Describe the request interface used by dispatch middleware."""

    @property
    def scope(self) -> Scope: ...

    @property
    def receive(self) -> ReceiveCallable: ...

    @property
    def method(self) -> str: ...

    @property
    def url(self) -> _URLProtocol: ...

    @property
    def headers(self) -> Mapping[str, str]: ...

    @property
    def client(self) -> _AddressProtocol | None: ...

    @property
    def state(self) -> Any: ...

    def stream(self) -> AsyncIterator[bytes]: ...

    async def body(self) -> bytes: ...

    async def json(self) -> Any: ...


class _MutableHeadersProtocol(Protocol):
    def __getitem__(self, key: str) -> str: ...

    def __setitem__(self, key: str, value: str) -> None: ...

    def __delitem__(self, key: str) -> None: ...

    def __iter__(self) -> Iterator[str]: ...

    def keys(self) -> Iterable[str]: ...

    def items(self) -> Iterable[tuple[str, str]]: ...

    def get(self, key: str, default: str | None = None) -> str | None: ...

    def getlist(self, key: str) -> list[str]: ...

    def append(self, key: str, value: str) -> None: ...


class StreamingResponseProtocol(Protocol):
    """Describe the response metadata available before a response is sent."""

    @property
    def status_code(self) -> int: ...

    @property
    def media_type(self) -> str | None: ...

    @property
    def headers(self) -> _MutableHeadersProtocol: ...

    async def __call__(
        self, scope: Scope, receive: ReceiveCallable, send: SendCallable
    ) -> None: ...


class ResponseProtocol(StreamingResponseProtocol, Protocol):
    """Describe a buffered response whose body is available during dispatch."""

    @property
    def body(self) -> bytes | memoryview: ...


class CallNext(Protocol):
    """Invoke the downstream HTTP app and choose how its response is sent."""

    @overload
    async def __call__(
        self, request: RequestProtocol, *, stream: Literal[False] = False
    ) -> ResponseProtocol: ...

    @overload
    async def __call__(
        self, request: RequestProtocol, *, stream: Literal[True]
    ) -> StreamingResponseProtocol: ...


class Request(Mapping[str, Any]):
    """Adapt an HTTP ASGI scope and receive callable to dispatch middleware."""

    def __init__(
        self, scope: Scope, receive: ReceiveCallable | None = None
    ) -> None:
        self.scope = scope
        self.receive = receive if receive is not None else self._empty_receive
        self.headers = Headers(scope.get("headers", ()))
        self._body: bytes | None = None
        self._stream_consumed = False

    @staticmethod
    async def _empty_receive() -> Message:
        raise RuntimeError("No ASGI receive callable was supplied.")

    def __getitem__(self, key: str) -> Any:
        return self.scope[key]

    def __iter__(self) -> Iterator[str]:
        return iter(self.scope)

    def __len__(self) -> int:
        return len(self.scope)

    @property
    def method(self) -> str:
        return self.scope["method"]

    @property
    def url(self) -> URL:
        scheme = self.scope.get("scheme", "http")
        authority = self.headers.get("host", "")
        if not authority and (server := self.scope.get("server")):
            host, port = server
            authority = f"[{host}]" if ":" in host else host
            if port is not None and port != (443 if scheme == "https" else 80):
                authority = f"{authority}:{port}"
        query = self.scope.get("query_string", b"").decode("latin-1")
        return URL(
            scheme if authority else "",
            authority,
            self.scope["path"],
            query,
            "",
        )

    @property
    def client(self) -> Address | None:
        peer = self.scope.get("client")
        return Address(*peer) if peer is not None else None

    @property
    def state(self) -> Any:
        return _State(self.scope.setdefault("state", {}))

    async def stream(self) -> AsyncIterator[bytes]:
        """Yield body chunks until the complete request has been received."""
        if self._body is not None:
            if self._body:
                yield self._body
        else:
            if self._stream_consumed:
                raise RuntimeError("Request stream has already been consumed.")
            while not self._stream_consumed:
                message = await self.receive()
                if message["type"] == "http.disconnect":
                    raise ConnectionError(
                        "Client disconnected while sending the request."
                    )
                if message["type"] == "http.request":
                    self._stream_consumed = not message.get("more_body", False)
                    if chunk := message.get("body", b""):
                        yield chunk
        yield b""

    async def body(self) -> bytes:
        """Read and cache the complete request body."""
        if self._body is None:
            self._body = b"".join([chunk async for chunk in self.stream()])
        return self._body

    async def json(self) -> Any:
        """Decode the request body as JSON."""
        return json.loads(await self.body())

    def _downstream_receive(self) -> ReceiveCallable:
        replay = self._stream_consumed

        async def receive() -> Message:
            nonlocal replay
            if replay:
                replay = False
                return {
                    "type": "http.request",
                    "body": self._body or b"",
                    "more_body": False,
                }
            return await self.receive()

        return receive


class Response:
    """Send a buffered HTTP response over ASGI."""

    def __init__(
        self,
        content: str | bytes | memoryview | None = None,
        status_code: int = 200,
        headers: Mapping[str, str] | None = None,
        media_type: str | None = None,
        *,
        raw_headers: Iterable[tuple[bytes, bytes]] = (),
    ) -> None:
        self.body = (
            content.encode("utf-8")
            if isinstance(content, str)
            else bytes(content or b"")
        )
        self.status_code = status_code
        self.headers = Headers(raw_headers)
        if headers:
            self.headers.update(headers)
        self.media_type = media_type
        if media_type is not None and "content-type" not in self.headers:
            content_type = media_type
            if (
                media_type.startswith("text/")
                and "charset=" not in media_type.lower()
            ):
                content_type += "; charset=utf-8"
            self.headers["content-type"] = content_type
        if status_code >= 200 and status_code not in (204, 304):
            self.headers.setdefault("content-length", str(len(self.body)))

    @property
    def raw_headers(self) -> list[tuple[bytes, bytes]]:
        """Return the original header fields with dispatch mutations applied."""
        return self.headers.raw

    async def __call__(
        self, scope: Scope, receive: ReceiveCallable, send: SendCallable
    ) -> None:
        await send(
            {
                "type": "http.response.start",
                "status": self.status_code,
                "headers": self.raw_headers,
            }
        )
        await send({"type": "http.response.body", "body": self.body})


class JSONResponse(Response):
    """Encode a JSON payload as an HTTP response."""

    def __init__(
        self,
        content: Any,
        status_code: int = 200,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        body = json.dumps(
            content, ensure_ascii=False, allow_nan=False, separators=(",", ":")
        )
        super().__init__(
            body, status_code, headers, media_type="application/json"
        )


class HTTPException(Exception):
    """Carry an HTTP error from dispatch to the ASGI response boundary."""

    def __init__(
        self,
        status_code: int,
        detail: str,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        super().__init__(f"{status_code}: {detail}")
        self.status_code = status_code
        self.detail = detail
        self.headers = headers
