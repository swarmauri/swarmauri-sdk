from typing import Literal
from websockets.asyncio.client import connect
from swarmauri_base.clients import ClientBase
from swarmauri_base.clients.CommandClientBase import CommandClientBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ClientBase, "WebDriverBiDiClient")
class WebDriverBiDiClient(CommandClientBase):
    type: Literal["WebDriverBiDiClient"] = "WebDriverBiDiClient"

    @classmethod
    async def connect(cls, url, **options):
        return await cls.attach(await connect(url, **options))

    async def send(self, method, params=None):
        return await self._send(method, params)

    async def subscribe(self, events):
        return await self.send("session.subscribe", {"events": list(events)})
