"""Multiplex browser protocol commands on a single asynchronous socket."""

from swarmauri_base.ComponentBase import ComponentBase
import asyncio
import json
from typing import Any
from pydantic import PrivateAttr, Field
from swarmauri_core.clients import IClientEvents
from .ManagedClientBase import ManagedClientBase


@ComponentBase.register_model()
class CommandClientBase(ManagedClientBase, IClientEvents):
    timeout: float = Field(default=30, gt=0)
    _socket: Any = PrivateAttr(None)
    _reader: Any = PrivateAttr(None)
    _pending: dict = PrivateAttr(default_factory=dict)
    _events: Any = PrivateAttr(
        default_factory=lambda: asyncio.Queue(maxsize=256)
    )
    _serial: int = PrivateAttr(0)

    def supports(self):
        return frozenset({"commands", "events"})

    @classmethod
    async def attach(cls, socket, **settings):
        client = cls(**settings)
        client._socket = socket
        client._reader = asyncio.create_task(client._read())
        return client

    async def _read(self):
        error = ConnectionError("Connection closed")
        try:
            receive = (
                getattr(self._socket, "areceive", None) or self._socket.recv
            )
            while True:
                message = json.loads(await receive())
                if "id" not in message:
                    self._publish(message)
                    continue
                future = self._pending.get(message["id"])
                if future and not future.done():
                    if "error" in message:
                        future.set_exception(RuntimeError(str(message)))
                    else:
                        future.set_result(message["result"])
        except Exception as exc:
            error = exc
        finally:
            for future in self._pending.values():
                if not future.done():
                    future.set_exception(error)
            self._publish(None)

    def _publish(self, message):
        # Retain recent events without blocking command responses.
        if self._events.full():
            self._events.get_nowait()
        self._events.put_nowait(message)

    async def events(self):
        while True:
            event = await self._events.get()
            if event is None:
                return
            yield event

    async def _send(self, method, params, **routing):
        if self._reader is None or self._reader.done():
            raise ConnectionError("Disconnected")
        self._serial += 1
        key = self._serial
        future = asyncio.get_running_loop().create_future()
        self._pending[key] = future
        try:
            send = getattr(self._socket, "asend", None) or self._socket.send
            async with asyncio.timeout(self.timeout):
                await send(
                    json.dumps(
                        dict(
                            id=key,
                            method=method,
                            params=params or {},
                            **routing,
                        )
                    )
                )
                return await future
        finally:
            self._pending.pop(key, None)

    async def close(self):
        if self._reader:
            self._reader.cancel()
            await asyncio.gather(self._reader, return_exceptions=True)
            self._reader = None
            await (
                getattr(self._socket, "aclose", None) or self._socket.close
            )()
