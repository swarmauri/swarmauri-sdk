from importlib.metadata import distribution
import pytest
import swarmauri_browser_extension as package
import asyncio


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_browser_extension")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_borrowed_tab():
    async def request(msg):
        assert msg["tabId"] == 5
        return {"id": msg["id"], "result": msg["action"]}

    async def exercise():
        async with package.ExtensionBrowser(request=request) as browser:
            context = await browser.new_context(tab_id=5)
            page = await context.new_page()
            assert await page.perform("get_title") == "get_title"
            with pytest.raises(NotImplementedError):
                await page.perform("evaluate")
        with pytest.raises(RuntimeError):
            await page.perform("click", ref="x")

    asyncio.run(exercise())
