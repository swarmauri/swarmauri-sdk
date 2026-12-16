from importlib.metadata import distribution
import pytest
import swarmauri_browser_webdriver as package
import asyncio
from unittest.mock import AsyncMock


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_browser_webdriver")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_session():
    async def exercise():
        client = AsyncMock()
        client.start_session.return_value = {"sessionId": "x"}
        client.command.side_effect = ["tab", None, None, None, "Hello"]
        async with package.WebDriverBrowser(client=client) as browser:
            page = await browser.open("about:blank")
            assert await page.get_title() == "Hello"
        client.end_session.assert_awaited_once_with("x")

    asyncio.run(exercise())
