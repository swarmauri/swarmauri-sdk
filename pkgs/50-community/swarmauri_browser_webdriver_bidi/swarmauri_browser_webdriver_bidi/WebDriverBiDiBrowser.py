from typing import Literal
from swarmauri_base.browsers import BrowserBase
from swarmauri_base.browsers.BrowserPageBase import BrowserPageBase
from swarmauri_base.browsers.SessionBrowserBase import (
    BrowserContextBase,
    SessionBrowserBase,
)
from swarmauri_base.ComponentBase import ComponentBase


class Page(BrowserPageBase):
    actions = frozenset(
        {
            "navigate",
            "get_title",
            "get_text",
            "screenshot",
            "reload",
            "snapshot",
            "click",
        }
    )

    def __init__(self, client, context):
        self.client = client
        self.context = context

    async def navigate(self, url):
        await self.client.send(
            "browsingContext.navigate",
            {"context": self.context, "url": url, "wait": "complete"},
        )

    async def reload(self):
        await self.client.send(
            "browsingContext.reload",
            {"context": self.context, "wait": "complete"},
        )

    async def screenshot(self):
        return (
            await self.client.send(
                "browsingContext.captureScreenshot", {"context": self.context}
            )
        )["data"]

    async def _eval(self, expression):
        result = await self.client.send(
            "script.evaluate",
            {
                "target": {"context": self.context},
                "expression": expression,
                "awaitPromise": False,
            },
        )
        return result["result"]["value"]

    async def get_title(self):
        return await self._eval("document.title")

    async def get_text(self):
        return await self._eval("document.body.innerText")

    async def snapshot(self):
        return await self.client.send(
            "browsingContext.locateNodes",
            {
                "context": self.context,
                "locator": {
                    "type": "css",
                    "value": "button,input,a,select,textarea",
                },
            },
        )

    async def click(self, ref):
        result = await self.client.send(
            "script.callFunction",
            {
                "target": {"context": self.context},
                "this": {"sharedId": ref},
                "functionDeclaration": "function(){this.click()}",
                "awaitPromise": False,
            },
        )
        if result["type"] == "exception":
            raise RuntimeError("Click failed")


class Context(BrowserContextBase):
    async def new_page(self):
        result = await self.client.send(
            "browsingContext.create",
            {"type": "tab", "userContext": self.identifier},
        )
        return Page(self.client, result["context"])

    async def _release(self):
        await self.client.send(
            "browser.removeUserContext", {"userContext": self.identifier}
        )


@ComponentBase.register_type(BrowserBase, "WebDriverBiDiBrowser")
class WebDriverBiDiBrowser(SessionBrowserBase):
    type: Literal["WebDriverBiDiBrowser"] = "WebDriverBiDiBrowser"

    async def _create(self, **options):
        result = await self._client.send("browser.createUserContext", options)
        return Context(self._client, result["userContext"])
