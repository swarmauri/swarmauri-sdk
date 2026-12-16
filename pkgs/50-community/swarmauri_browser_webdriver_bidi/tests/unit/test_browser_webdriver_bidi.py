from importlib.metadata import distribution
import pytest
import swarmauri_browser_webdriver_bidi as package
import asyncio
from unittest.mock import AsyncMock


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_browser_webdriver_bidi")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_session():
    async def exercise():
        client = AsyncMock()
        client.send.side_effect = [
            {"userContext": "u"},
            {"context": "c"},
            {},
            {},
        ]
        async with package.WebDriverBiDiBrowser(client=client) as browser:
            page = await browser.open("https://example.test")
            assert page.actions
            assert client.send.await_args.args[0] == "browsingContext.navigate"
        assert client.send.await_args.args[0] == "browser.removeUserContext"

    asyncio.run(exercise())
