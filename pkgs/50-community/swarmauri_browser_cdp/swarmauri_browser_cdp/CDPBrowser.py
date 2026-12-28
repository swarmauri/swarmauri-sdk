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


@ComponentBase.register_type(BrowserPageBase, "CDPPage")
class CDPPage(BrowserPageBase):
    type: Literal["CDPPage"] = "CDPPage"
    client: Any = Field(exclude=True, repr=False)
    session: Any = Field(exclude=True, repr=False)
    actions = frozenset(
        {
            "navigate",
            "get_title",
            "get_text",
            "screenshot",
            "reload",
            "click",
            "fill",
            "snapshot",
        }
    )

    def __init__(self, client, session):
        super().__init__(client=client, session=session)

    async def send(self, method, **params):
        return await self.client.send(method, params, session_id=self.session)

    async def navigate(self, url):
        result = await self.send("Page.navigate", url=url)
        if result.get("errorText"):
            raise RuntimeError(result["errorText"])

    async def reload(self):
        await self.send("Page.reload")

    async def screenshot(self):
        return (await self.send("Page.captureScreenshot"))["data"]

    async def _eval(self, expression):
        response = await self.send(
            "Runtime.evaluate", expression=expression, returnByValue=True
        )
        if "exceptionDetails" in response:
            raise RuntimeError("Document evaluation failed")
        return response["result"].get("value")

    async def get_title(self):
        return await self._eval("document.title")

    async def get_text(self):
        return await self._eval("document.body.innerText")

    async def snapshot(self):
        return await self.send("Accessibility.getFullAXTree")

    async def _target(self, ref):
        node = await self.send("DOM.resolveNode", backendNodeId=int(ref))
        return node["object"]["objectId"]

    async def click(self, ref):
        await self.send(
            "Runtime.callFunctionOn",
            objectId=await self._target(ref),
            functionDeclaration="function(){this.click()}",
        )

    async def fill(self, ref, value):
        await self.send(
            "Runtime.callFunctionOn",
            objectId=await self._target(ref),
            functionDeclaration="""function(v){
          this.value=v;
          this.dispatchEvent(new Event('input',{bubbles:true}));
        }""",
            arguments=[{"value": value}],
        )


@ComponentBase.register_type(BrowserContextBase, "CDPContext")
class CDPContext(SessionBrowserContextBase):
    type: Literal["CDPContext"] = "CDPContext"

    async def new_page(self):
        target = await self.client.send(
            "Target.createTarget",
            {"url": "about:blank", "browserContextId": self.identifier},
        )
        session = await self.client.send(
            "Target.attachToTarget", {**target, "flatten": True}
        )
        return CDPPage(self.client, session["sessionId"])

    async def _release(self):
        await self.client.send(
            "Target.disposeBrowserContext",
            {"browserContextId": self.identifier},
        )


@ComponentBase.register_type(BrowserBase, "CDPBrowser")
class CDPBrowser(SessionBrowserBase):
    type: Literal["CDPBrowser"] = "CDPBrowser"

    async def _create(self, **options):
        result = await self._client.send(
            "Target.createBrowserContext", options
        )
        return CDPContext(self._client, result["browserContextId"])


# Keep existing provider-local imports while using unique registry tags.
Page = CDPPage
Context = CDPContext
