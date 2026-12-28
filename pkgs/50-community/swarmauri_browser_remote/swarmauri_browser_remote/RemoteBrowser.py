"""Connect to a Playwright server and isolate each application context."""

from typing import Literal
from pydantic import PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.browsers import BrowserBase
from swarmauri_browser_playwright import PlaywrightBrowser


@ComponentBase.register_type(BrowserBase, "RemoteBrowser")
class RemoteBrowser(PlaywrightBrowser):
    type: Literal["RemoteBrowser"] = "RemoteBrowser"
    _endpoint: str = PrivateAttr()
    _headers: dict = PrivateAttr()

    def __init__(self, *, endpoint, headers=None, **options):
        super().__init__(**options)
        self._endpoint = endpoint
        self._headers = dict(headers or {})

    async def _launch(self, engine):
        return await engine.connect(self._endpoint, headers=self._headers)
