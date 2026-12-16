from importlib.metadata import distribution
import pytest
import swarmauri_browser_selenium as package
import asyncio
from unittest.mock import MagicMock


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_browser_selenium")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_driver():
    async def exercise():
        driver = MagicMock(title="Welcome")
        async with package.SeleniumBrowser(factory=lambda: driver) as browser:
            page = await browser.open("about:blank")
            assert await page.get_title() == "Welcome"
            driver.get.assert_called_once_with("about:blank")
        driver.quit.assert_called_once()

    asyncio.run(exercise())
