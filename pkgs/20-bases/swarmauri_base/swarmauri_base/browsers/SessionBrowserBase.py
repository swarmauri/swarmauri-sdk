"""Keep protocol clients borrowed and release only contexts created here."""

from swarmauri_base.ComponentBase import ComponentBase
from typing import Any, Literal
from abc import abstractmethod
from pydantic import Field, PrivateAttr
from .BrowserContextBase import BrowserContextBase
from .BrowserBase import BrowserBase


@ComponentBase.register_model()
class SessionBrowserContextBase(BrowserContextBase):
    type: Literal["SessionBrowserContextBase"] = "SessionBrowserContextBase"
    client: Any = Field(exclude=True, repr=False)
    identifier: Any = Field(exclude=True, repr=False)
    closed: bool = Field(default=False, exclude=True)

    def __init__(self, client, identifier):
        super().__init__(client=client, identifier=identifier)

    @abstractmethod
    async def _release(self) -> None:
        """Release this context while preserving the borrowed client."""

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

    @abstractmethod
    async def _create(self, **options) -> BrowserContextBase:
        """Create a provider context for this session."""

    async def new_context(self, **options):
        context = await self._create(**options)
        self._contexts.append(context)
        return context

    async def close(self):
        while self._contexts:
            await self._contexts[-1].close()
            self._contexts.pop()
