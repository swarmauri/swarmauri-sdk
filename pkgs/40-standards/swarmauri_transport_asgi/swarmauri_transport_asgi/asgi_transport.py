from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable

from swarmauri_base.transports.http_server_mixin import HttpServerMixin
from swarmauri_base.transports.runnable_mixin import RunnableMixin
from swarmauri_base.transports.TransportBase import TransportBase
from swarmauri_core.transports import ITransportCapabilities
from swarmauri_transportcapabilities_default import TransportCapabilities
from swarmauri_base.transports.enums import (
    AddressScheme,
    Cast,
    Feature,
    IOModel,
    Protocol,
    SecurityMode,
)

import ssl
from uvicorn.protocols.http.h11_impl import H11Protocol


class _PeerProtocol(H11Protocol):
    """Attach connection-local TLS metadata to each HTTP request."""

    def connection_made(self, transport):
        super().connection_made(transport)
        session = transport.get_extra_info("ssl_object")
        if session is None:
            return
        app = self.app
        peer = None
        if session.context.verify_mode != ssl.CERT_NONE:
            peer = session.getpeercert()
        version = session.version()

        async def with_peer(scope, receive, send):
            extensions = dict(scope.get("extensions", {}))
            extensions["swarmauri.tls"] = {
                "version": version,
                "verified_peer": dict(peer) if peer else None,
            }
            await app({**scope, "extensions": extensions}, receive, send)

        self.app = with_peer


ASGIApp = Callable[..., Awaitable[None]]


class ASGITransport(TransportBase, RunnableMixin, HttpServerMixin):
    """In-process ASGI server transport using Uvicorn."""

    def __init__(self, app: ASGIApp | None = None) -> None:
        super().__init__(name="ASGI")
        if app is not None:
            self.set_app(app)
        self._server = None

    def supports(self) -> ITransportCapabilities:
        return TransportCapabilities(
            protocols=frozenset({Protocol.HTTP1}),
            io=IOModel.STREAM,
            casts=frozenset({Cast.UNICAST}),
            features=frozenset({Feature.RELIABLE, Feature.ORDERED}),
            security=SecurityMode.TLS,
            schemes=frozenset({AddressScheme.HTTP, AddressScheme.HTTPS}),
        )

    @property
    def bound_port(self) -> int:
        """Return the actual listening port, including an ephemeral binding."""
        if self._server is None or not self._server.started:
            raise RuntimeError("Server is not running")
        return self._server.servers[0].sockets[0].getsockname()[1]

    async def _start_server(
        self,
        host: str = "0.0.0.0",
        port: int = 8000,
        ssl_ctx=None,
        workers: int = 1,
        lifespan: str = "auto",
    ) -> None:
        if self._app is None:
            raise RuntimeError("ASGI app not set")
        if self._server is not None or workers != 1:
            raise RuntimeError("Use one active server per transport")
        import socket
        import uvicorn

        config = uvicorn.Config(
            self._app,
            host=host,
            port=port,
            http=_PeerProtocol,
            ws="none",
            proxy_headers=False,
            loop="asyncio",
            access_log=False,
            log_config=None,
            lifespan=lifespan,
        )
        # Config.load initializes ssl from paths. Install the caller's
        # already configured context afterwards, including client CA policy.
        config.load()
        config.ssl = ssl_ctx
        server = uvicorn.Server(config)
        sock = socket.create_server(
            (host, port),
            family=socket.AF_INET6 if ":" in host else socket.AF_INET,
        )
        self._server = server
        self._task = asyncio.create_task(server.serve(sockets=[sock]))
        try:
            while not server.started:
                if self._task.done():
                    await self._task
                    raise RuntimeError("ASGI startup failed")
                await asyncio.sleep(0.01)
        except BaseException:
            self._task.cancel()
            await asyncio.gather(self._task, return_exceptions=True)
            sock.close()
            self._server = None
            raise

    async def _stop_server(self) -> None:
        if self._server is not None:
            self._server.should_exit = True
            try:
                await self._task
            finally:
                self._server = None
                self._task = None

    async def _open_client(self, **kwargs) -> None:
        raise NotImplementedError("ASGI transport does not act as a client")

    async def _close_client(self) -> None:
        return None
