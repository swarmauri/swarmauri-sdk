from typing import Literal
from websockets.asyncio.client import connect
from swarmauri_base.clients import ClientBase
from swarmauri_base.clients.CommandClientBase import CommandClientBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ClientBase, "CDPClient")
class CDPClient(CommandClientBase):
    type: Literal["CDPClient"] = "CDPClient"

    @classmethod
    async def connect(cls, url, **options):
        return await cls.attach(await connect(url, **options))

    async def send(self, method, params=None, *, session_id=None):
        route = {"sessionId": session_id} if session_id else {}
        return await self._send(method, params, **route)
