"""Use a caller-owned extension RPC bridge for an explicitly selected tab."""

from typing import Literal, Any
from uuid import uuid4
from pydantic import PrivateAttr, Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.browsers import BrowserBase
from swarmauri_base.browsers.BrowserPageBase import BrowserPageBase
from swarmauri_base.browsers import BrowserContextBase


@ComponentBase.register_type(BrowserPageBase, "ExtensionPage")
class ExtensionPage(BrowserPageBase):
    type: Literal["ExtensionPage"] = "ExtensionPage"
    context: Any = Field(exclude=True, repr=False)
    actions = frozenset(
        {"navigate", "get_title", "get_text", "click", "fill", "snapshot"}
    )

    def __init__(self, context):
        super().__init__(context=context)

    async def navigate(self, url):
        await self.perform("navigate", url=url)

    async def perform(self, action, **arguments):
        if action not in self.actions:
            raise NotImplementedError(action)
        if self.context.closed:
            raise RuntimeError("Detached tab")
        key = uuid4().hex
        response = await self.context.request(
            {
                "id": key,
                "tabId": self.context.tab_id,
                "action": action,
                "arguments": arguments,
            }
        )
        if response.get("id") != key:
            raise ValueError("Unexpected extension reply")
        if "error" in response:
            raise RuntimeError(response["error"])
        return response["result"]


@ComponentBase.register_type(BrowserContextBase, "ExtensionContext")
class ExtensionContext(BrowserContextBase):
    type: Literal["ExtensionContext"] = "ExtensionContext"
    request: Any = Field(exclude=True, repr=False)
    tab_id: Any = Field(exclude=True, repr=False)
    closed: Any = Field(exclude=True, repr=False)

    def __init__(self, request, tab_id):
        super().__init__(request=request, tab_id=tab_id, closed=False)

    async def new_page(self):
        if self.closed:
            raise RuntimeError("Detached tab")
        return ExtensionPage(self)

    async def close(self):
        self.closed = True


@ComponentBase.register_type(BrowserBase, "ExtensionBrowser")
class ExtensionBrowser(BrowserBase):
    type: Literal["ExtensionBrowser"] = "ExtensionBrowser"
    _request: Any = PrivateAttr()
    _contexts: list = PrivateAttr(default_factory=list)

    def __init__(self, *, request, **settings):
        super().__init__(**settings)
        self._request = request

    async def new_context(self, *, tab_id=None):
        if tab_id is None:
            raise ValueError("Select an authorized tab_id")
        context = ExtensionContext(self._request, tab_id)
        self._contexts.append(context)
        return context

    async def open(self, url, *, tab_id=None):
        page = await (await self.new_context(tab_id=tab_id)).new_page()
        await page.navigate(url)
        return page

    async def close(self):
        while self._contexts:
            await self._contexts.pop().close()
