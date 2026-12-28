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


@ComponentBase.register_type(BrowserPageBase, "WebDriverBiDiPage")
class WebDriverBiDiPage(BrowserPageBase):
    type: Literal["WebDriverBiDiPage"] = "WebDriverBiDiPage"
    client: Any = Field(exclude=True, repr=False)
    context: Any = Field(exclude=True, repr=False)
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
        super().__init__(client=client, context=context)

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


@ComponentBase.register_type(BrowserContextBase, "WebDriverBiDiContext")
class WebDriverBiDiContext(SessionBrowserContextBase):
    type: Literal["WebDriverBiDiContext"] = "WebDriverBiDiContext"

    async def new_page(self):
        result = await self.client.send(
            "browsingContext.create",
            {"type": "tab", "userContext": self.identifier},
        )
        return WebDriverBiDiPage(self.client, result["context"])

    async def _release(self):
        await self.client.send(
            "browser.removeUserContext", {"userContext": self.identifier}
        )


@ComponentBase.register_type(BrowserBase, "WebDriverBiDiBrowser")
class WebDriverBiDiBrowser(SessionBrowserBase):
    type: Literal["WebDriverBiDiBrowser"] = "WebDriverBiDiBrowser"

    async def _create(self, **options):
        result = await self._client.send("browser.createUserContext", options)
        return WebDriverBiDiContext(self._client, result["userContext"])


# Keep existing provider-local imports while using unique registry tags.
Page = WebDriverBiDiPage
Context = WebDriverBiDiContext
