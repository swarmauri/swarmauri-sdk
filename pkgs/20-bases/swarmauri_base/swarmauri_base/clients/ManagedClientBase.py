from swarmauri_core.clients import IManagedClient
from .ClientBase import ClientBase


class ManagedClientBase(ClientBase, IManagedClient):
    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        await self.close()
