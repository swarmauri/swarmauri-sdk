from importlib.metadata import distribution
import pytest
import swarmauri_browser_playwright as package
import asyncio
import os


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_browser_playwright")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.i9n
@pytest.mark.skipif(
    not os.getenv("SWARMAURI_CHROME"),
    reason="Set SWARMAURI_CHROME to a Playwright channel",
)
def test_local_browser():
    async def exercise():
        async with package.PlaywrightBrowser(
            channel=os.environ["SWARMAURI_CHROME"]
        ) as browser:
            page = await browser.open(
                "data:text/html,<title>Local</title><input>"
                "<button onclick='this.innerText=1'>Go</button>"
            )
            snapshot = await page.snapshot()
            assert snapshot["title"] == "Local"
            field, button = snapshot["elements"]
            await page.perform("fill", ref=field["ref"], value="hello")
            assert (
                await page.evaluate("document.querySelector('input').value")
                == "hello"
            )
            await page.perform("click", ref=button["ref"])
            assert await page.perform("get_text") == "1"
            await page.snapshot()
            with pytest.raises(ValueError):
                await page.perform("click", ref=button["ref"])

    asyncio.run(exercise())
