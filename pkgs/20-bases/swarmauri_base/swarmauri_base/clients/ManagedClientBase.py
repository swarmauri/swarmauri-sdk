from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.clients import IManagedClient
from .ClientBase import ClientBase


@ComponentBase.register_model()
class ManagedClientBase(ClientBase, IManagedClient):
    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        await self.close()
