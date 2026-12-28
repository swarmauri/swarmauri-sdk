from typing import Literal
from pydantic import Field
from swarmauri_core.browsers.IBrowser import IBrowser
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class BrowserBase(IBrowser, ComponentBase):
    resource: str = Field(default=ResourceTypes.BROWSER.value, frozen=True)
    type: Literal["BrowserBase"] = "BrowserBase"

    async def open(self, url: str):
        context = await self.new_context()
        try:
            page = await context.new_page()
            await page.navigate(url)
            return page
        except BaseException:
            await context.close()
            raise

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        await self.close()
