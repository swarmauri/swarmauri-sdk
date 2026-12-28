"""HTTP dispatch read contracts shared by ASGI middleware adapters."""

from __future__ import annotations
from typing import Any, Literal, Protocol, overload
from collections.abc import AsyncIterator, Iterable, Iterator, Mapping
from .IMiddleware import ReceiveCallable, Scope, SendCallable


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
