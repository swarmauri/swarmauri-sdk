from swarmauri_base.browsers import BrowserContextBase
from pydantic import Field
from typing import Literal, Any
from swarmauri_base.browsers import BrowserBase
from swarmauri_base.browsers.BrowserPageBase import BrowserPageBase
from swarmauri_base.browsers.SessionBrowserBase import (
    SessionBrowserContextBase,
    SessionBrowserBase,
)
from swarmauri_base.ComponentBase import ComponentBase
import asyncio
from urllib.parse import quote


@ComponentBase.register_type(BrowserPageBase, "WebDriverPage")
class WebDriverPage(BrowserPageBase):
    type: Literal["WebDriverPage"] = "WebDriverPage"
    context: Any = Field(exclude=True, repr=False)
    handle: Any = Field(exclude=True, repr=False)
    actions = frozenset(
        {
            "navigate",
            "back",
            "forward",
            "reload",
            "get_title",
            "get_text",
            "screenshot",
            "snapshot",
            "click",
            "fill",
        }
    )

    def __init__(self, context, handle):
        super().__init__(context=context, handle=handle)

    async def _command(self, method, path, payload=None):
        async with self.context.lock:
            await self.context.command(
                "POST", "/window", {"handle": self.handle}
            )
            return await self.context.command(method, path, payload)

    async def navigate(self, url):
        await self._command("POST", "/url", {"url": url})

    async def back(self):
        await self._command("POST", "/back")

    async def forward(self):
        await self._command("POST", "/forward")

    async def reload(self):
        await self._command("POST", "/refresh")

    async def get_title(self):
        return await self._command("GET", "/title")

    async def screenshot(self):
        return await self._command("GET", "/screenshot")

    async def _script(self, script):
        return await self._command(
            "POST", "/execute/sync", {"script": script, "args": []}
        )

    async def get_text(self):
        return await self._script("return document.body.innerText")

    async def snapshot(self):
        items = await self._script("""return Array.from(
            document.querySelectorAll('button,input,a,select,textarea'),
            el=>({node:el,name:el.innerText||el.placeholder||''}))""")
        return [
            {
                "ref": item["node"]["element-6066-11e4-a52e-4f735466cecf"],
                "name": item["name"],
            }
            for item in items
        ]

    async def click(self, ref):
        await self._command(
            "POST", "/element/" + quote(ref, safe="") + "/click"
        )

    async def fill(self, ref, value):
        path = "/element/" + quote(ref, safe="")
        await self._command("POST", path + "/clear")
        await self._command("POST", path + "/value", {"text": value})


@ComponentBase.register_type(BrowserContextBase, "WebDriverContext")
class WebDriverContext(SessionBrowserContextBase):
    type: Literal["WebDriverContext"] = "WebDriverContext"
    first: bool = Field(default=True, exclude=True)
    lock: Any = Field(default_factory=asyncio.Lock, exclude=True, repr=False)

    async def command(self, *args):
        return await self.client.command(self.identifier, *args)

    async def new_page(self):
        async with self.lock:
            if self.first:
                handle = await self.command("GET", "/window")
                self.first = False
            else:
                handle = (
                    await self.command("POST", "/window/new", {"type": "tab"})
                )["handle"]
            return WebDriverPage(self, handle)

    async def _release(self):
        await self.client.end_session(self.identifier)


@ComponentBase.register_type(BrowserBase, "WebDriverBrowser")
class WebDriverBrowser(SessionBrowserBase):
    type: Literal["WebDriverBrowser"] = "WebDriverBrowser"

    async def _create(self, **options):
        session = await self._client.start_session(**options)
        context = WebDriverContext(self._client, session["sessionId"])
        return context


# Keep existing provider-local imports while using unique registry tags.
Page = WebDriverPage
Context = WebDriverContext
