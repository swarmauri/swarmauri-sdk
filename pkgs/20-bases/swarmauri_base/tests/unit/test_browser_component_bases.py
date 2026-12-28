"""Browser handles use component identity without exporting live clients."""

import asyncio
import inspect

import pytest
from swarmauri_core.browsers import IBrowserContext, IBrowserPage
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.browsers import BrowserContextBase, BrowserPageBase
from swarmauri_base.browsers.SessionBrowserBase import (
    SessionBrowserContextBase,
)


@pytest.mark.unit
@pytest.mark.parametrize(
    ("base", "contract"),
    [(BrowserContextBase, IBrowserContext), (BrowserPageBase, IBrowserPage)],
)
def test_browser_component_contract(base, contract):
    assert inspect.isabstract(base)
    assert base.__bases__ == (contract, ComponentBase)
    assert ComponentBase._registry[base.__name__]["model_cls"] is base


@pytest.mark.unit
def test_borrowed_client_stays_private_and_release_is_idempotent():
    releases = []

    class LocalContext(SessionBrowserContextBase):
        async def new_page(self):
            raise NotImplementedError

        async def _release(self):
            releases.append(self.identifier)

    client = object()
    context = LocalContext(client, "private-session")
    assert context.client is client
    assert context.resource == "BrowserContext"
    assert "private-session" not in context.model_dump_json()
    assert "private-session" not in repr(context)
    asyncio.run(context.close())
    asyncio.run(context.close())
    assert releases == ["private-session"]
