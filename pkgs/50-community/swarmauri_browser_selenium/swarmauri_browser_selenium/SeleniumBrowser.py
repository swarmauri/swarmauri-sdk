"""Run blocking WebDriver operations off the application event loop."""

import asyncio
from uuid import uuid4
from typing import Literal, Any
from pydantic import PrivateAttr, Field
from selenium import webdriver
from swarmauri_base.browsers import BrowserBase
from swarmauri_base.browsers.BrowserPageBase import BrowserPageBase
from swarmauri_base.browsers import BrowserContextBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(BrowserPageBase, "SeleniumPage")
class SeleniumPage(BrowserPageBase):
    type: Literal["SeleniumPage"] = "SeleniumPage"
    context: Any = Field(exclude=True, repr=False)
    handle: Any = Field(exclude=True, repr=False)
    refs: Any = Field(exclude=True, repr=False)
    actions = frozenset(
        {
            "navigate",
            "snapshot",
            "click",
            "fill",
            "get_title",
            "get_text",
            "screenshot",
            "back",
            "forward",
            "reload",
        }
    )

    def __init__(self, context, handle):
        super().__init__(context=context, handle=handle, refs={})

    async def _run(self, fn):
        async with self.context.lock:
            driver = self.context.driver
            await asyncio.to_thread(driver.switch_to.window, self.handle)
            return await asyncio.to_thread(fn, driver)

    async def navigate(self, url):
        self.refs.clear()
        await self._run(lambda d: d.get(url))

    async def get_title(self):
        return await self._run(lambda d: d.title)

    async def get_text(self):
        return await self._run(
            lambda d: d.find_element("tag name", "body").text
        )

    async def back(self):
        await self._run(lambda d: d.back())

    async def forward(self):
        await self._run(lambda d: d.forward())

    async def reload(self):
        await self._run(lambda d: d.refresh())

    async def screenshot(self):
        return await self._run(lambda d: d.get_screenshot_as_base64())

    async def snapshot(self):
        def collect(d):
            self.refs = {
                uuid4().hex: e
                for e in d.find_elements(
                    "css selector", "input,button,a,select,textarea"
                )
                if e.is_displayed()
            }
            return [
                {"ref": ref, "name": el.accessible_name}
                for ref, el in self.refs.items()
            ]

        return await self._run(collect)

    async def click(self, ref):
        await self._run(lambda d: self.refs[ref].click())

    async def fill(self, ref, value):
        def update(d):
            self.refs[ref].clear()
            self.refs[ref].send_keys(value)

        await self._run(update)


@ComponentBase.register_type(BrowserContextBase, "SeleniumContext")
class SeleniumContext(BrowserContextBase):
    type: Literal["SeleniumContext"] = "SeleniumContext"
    driver: Any = Field(exclude=True, repr=False)
    first: Any = Field(exclude=True, repr=False)
    lock: Any = Field(exclude=True, repr=False)

    def __init__(self, driver):
        super().__init__(driver=driver, first=True, lock=asyncio.Lock())

    async def new_page(self):
        async with self.lock:
            if not self.first:
                await asyncio.to_thread(
                    self.driver.switch_to.new_window, "tab"
                )
            self.first = False
            return SeleniumPage(
                self,
                await asyncio.to_thread(
                    lambda: self.driver.current_window_handle
                ),
            )

    async def close(self):
        if self.driver:
            await asyncio.to_thread(self.driver.quit)
            self.driver = None


@ComponentBase.register_type(BrowserBase, "SeleniumBrowser")
class SeleniumBrowser(BrowserBase):
    type: Literal["SeleniumBrowser"] = "SeleniumBrowser"
    engine: Literal["Chrome", "Firefox", "Edge", "Safari"] = "Chrome"
    _contexts: list = PrivateAttr(default_factory=list)
    _factory: Any = PrivateAttr(None)

    def __init__(self, *, factory=None, **settings):
        super().__init__(**settings)
        self._factory = factory or getattr(webdriver, self.engine)

    async def new_context(self, **options):
        context = SeleniumContext(
            await asyncio.to_thread(self._factory, **options)
        )
        self._contexts.append(context)
        return context

    async def close(self):
        while self._contexts:
            await self._contexts.pop().close()


# Keep existing provider-local imports while using unique registry tags.
Page = SeleniumPage
Context = SeleniumContext
