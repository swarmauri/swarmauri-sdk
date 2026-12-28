"""Keep protocol clients borrowed and release only contexts created here."""

from swarmauri_base.ComponentBase import ComponentBase
from typing import Any
from pydantic import PrivateAttr
from swarmauri_core.browsers import IBrowserContext
from .BrowserBase import BrowserBase


class BrowserContextBase(IBrowserContext):
    def __init__(self, client, identifier):
        self.client = client
        self.identifier = identifier
        self.closed = False

    async def close(self):
        if not self.closed:
            await self._release()
            self.closed = True


@ComponentBase.register_model()
class SessionBrowserBase(BrowserBase):
    _client: Any = PrivateAttr()
    _contexts: list = PrivateAttr(default_factory=list)

    def __init__(self, *, client, **data):
        super().__init__(**data)
        self._client = client

    async def new_context(self, **options):
        context = await self._create(**options)
        self._contexts.append(context)
        return context

    async def close(self):
        while self._contexts:
            await self._contexts[-1].close()
            self._contexts.pop()
