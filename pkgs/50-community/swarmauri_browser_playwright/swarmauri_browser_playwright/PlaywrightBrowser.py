"""Playwright. Each context owns its pages and their references."""

from typing import Literal, Any
from uuid import uuid4
from base64 import b64encode
from pydantic import PrivateAttr, Field
from playwright.async_api import async_playwright
from swarmauri_base.browsers import BrowserBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.browsers import BrowserContextBase, BrowserPageBase


@ComponentBase.register_type(BrowserPageBase, "PlaywrightPage")
class PlaywrightPage(BrowserPageBase):
    type: Literal["PlaywrightPage"] = "PlaywrightPage"
    context: Any = Field(exclude=True, repr=False)
    raw: Any = Field(exclude=True, repr=False)
    refs: Any = Field(exclude=True, repr=False)

    def __init__(self, context, page):
        super().__init__(context=context, raw=page, refs={})

    async def evaluate(self, *args):
        return await self.raw.evaluate(*args)

    async def evaluate_handle(self, *args):
        return await self.raw.evaluate_handle(*args)

    async def navigate(self, url):
        await self.raw.goto(url)
        await self._clear()

    async def _clear(self):
        refs, self.refs = self.refs, {}
        for handle in refs.values():
            await handle.dispose()

    async def snapshot(self):
        await self._clear()
        page = self.raw
        elements = []
        for el in await page.locator(
            "a[href],button,input,select,textarea,[role],[contenteditable=true]"
        ).element_handles():
            if not await el.is_visible():
                await el.dispose()
                continue
            ref = uuid4().hex
            self.refs[ref] = el
            metadata = await el.evaluate("""e=>({
              role:e.getAttribute('role')||e.type||e.localName,
              name:e.getAttribute('aria-label')||e.labels?.[0]?.innerText||
e.innerText||e.placeholder||'',
              enabled:!e.disabled
            })""")
            elements.append(dict(ref=ref, **metadata))
        return dict(url=page.url, title=await page.title(), elements=elements)

    def _element(self, ref):
        if ref not in self.refs:
            raise ValueError("Stale element reference. Refresh snapshot.")
        return self.refs[ref]

    async def perform(self, action, **kw):
        page = self.raw
        tabs = page.context.pages
        if action == "navigate":
            return await self.navigate(kw["url"])
        if action == "snapshot":
            return await self.snapshot()
        if action == "screenshot":
            return b64encode(await page.screenshot()).decode()
        if action == "get_text":
            return await page.locator("body").inner_text()
        if action == "get_title":
            return await page.title()
        if action in ("back", "forward", "reload"):
            await {
                "back": page.go_back,
                "forward": page.go_forward,
                "reload": page.reload,
            }[action]()
            return await self._clear()
        if action == "press":
            return await page.keyboard.press(kw["key"])
        if action == "type":
            return await page.keyboard.type(kw["text"])
        if action == "scroll":
            return await page.mouse.wheel(0, kw["delta"])
        if action == "list_tabs":
            return [tab.url for tab in tabs]
        if action == "handle_dialog":

            async def handle(dialog):
                if kw["accept"]:
                    await dialog.accept()
                else:
                    await dialog.dismiss()

            page.once("dialog", handle)
            return "Armed for the next dialog"
        if action in ("open_tab", "switch_tab", "close_tab"):
            if action == "open_tab":
                next_page = await page.context.new_page()
                try:
                    await next_page.goto(kw["url"])
                except BaseException:
                    await next_page.close()
                    raise
            elif action == "switch_tab":
                next_page = tabs[kw["index"]]
            else:
                if len(tabs) == 1:
                    raise ValueError("Cannot close last tab")
                next_page = next(t for t in tabs if t != page)
            await self._clear()
            if action == "close_tab":
                await page.close()
            self.raw = next_page
            await next_page.bring_to_front()
            return next_page.url
        element = self._element(kw["ref"])
        if action in {"click", "check", "hover"}:
            return await getattr(element, action)()
        if action == "fill":
            return await element.fill(kw["value"])
        if action == "select":
            return await element.select_option(kw["value"])
        if action == "wait_for":
            return await element.wait_for_element_state("visible")
        if action == "upload":
            return await element.set_input_files(kw["path"])
        if action == "download":
            async with page.expect_download() as pending:
                await element.click()
            return await (await pending.value).save_as(kw["path"])
        if action == "drag":
            target = self._element(kw["target"])
            await element.hover()
            await page.mouse.down()
            try:
                await target.hover()
            finally:
                await page.mouse.up()
            return
        raise NotImplementedError(action)


@ComponentBase.register_type(BrowserContextBase, "PlaywrightContext")
class PlaywrightContext(BrowserContextBase):
    type: Literal["PlaywrightContext"] = "PlaywrightContext"
    raw: Any = Field(exclude=True, repr=False)

    def __init__(self, raw):
        super().__init__(raw=raw)

    async def new_page(self):
        return PlaywrightPage(self, await self.raw.new_page())

    async def close(self):
        await self.raw.close()


@ComponentBase.register_type(BrowserBase, "PlaywrightBrowser")
class PlaywrightBrowser(BrowserBase):
    type: Literal["PlaywrightBrowser"] = "PlaywrightBrowser"
    engine: Literal["chromium", "firefox", "webkit"] = "chromium"
    headless: bool = True
    channel: str | None = None
    _driver: Any = PrivateAttr(None)
    _browser: Any = PrivateAttr(None)

    async def _launch(self, engine):
        return await engine.launch(
            headless=self.headless, channel=self.channel
        )

    async def __aenter__(self):
        if self._driver:
            raise RuntimeError("Browser already open")
        self._driver = await async_playwright().start()
        try:
            self._browser = await self._launch(
                getattr(self._driver, self.engine)
            )
        except BaseException:
            await self.close()
            raise
        return self

    async def new_context(self, **options):
        if self._browser is None:
            raise RuntimeError("Enter browser context first")
        return PlaywrightContext(await self._browser.new_context(**options))

    async def close(self):
        try:
            if self._browser:
                await self._browser.close()
        finally:
            self._browser = None
            if self._driver:
                await self._driver.stop()
            self._driver = None


# Keep existing provider-local imports while using unique registry tags.
Page = PlaywrightPage
Context = PlaywrightContext
