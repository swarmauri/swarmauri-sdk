from importlib.metadata import distribution
import pytest
import swarmauri_client_webmcp as package
import asyncio
from unittest.mock import AsyncMock


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_client_webmcp")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_retained_handle():
    async def exercise():
        from types import SimpleNamespace

        page = SimpleNamespace(evaluate_handle=AsyncMock())
        handle = page.evaluate_handle.return_value
        handle.evaluate.side_effect = [
            [dict(name="find", description="Search")],
            42,
            None,
        ]
        client = package.WebMCPClient(page=page)
        (tool,) = await client.list_tools()
        assert await client.call_tool(tool.reference, {}) == 42
        client._page = object()
        assert await client.changed()
        with pytest.raises(ValueError):
            await client.call_tool(tool.reference, {})
        await client.close()
        handle.dispose.assert_awaited_once()
        with pytest.raises(ValueError):
            await client.call_tool(tool.reference, {})

    asyncio.run(exercise())


@pytest.mark.i9n
def test_document_fixture():
    import os
    from playwright.async_api import async_playwright

    if not os.getenv("SWARMAURI_CHROME"):
        pytest.skip("Set SWARMAURI_CHROME to a Playwright channel")

    async def exercise():
        async with async_playwright() as driver:
            browser = await driver.chromium.launch(
                channel=os.environ["SWARMAURI_CHROME"]
            )
            page = await browser.new_page()
            await page.evaluate("""()=>{
              const tool={name:"echo"};
              const context=Object.assign(new EventTarget(),{
                getTools:()=>[tool],
                executeTool:(t,args)=>t===tool?args:null
              });
              Object.defineProperty(document,"modelContext",{value:context});
            }""")
            client = package.WebMCPClient(page=page)
            assert await client.available()
            (tool,) = await client.list_tools()
            assert await client.call_tool(tool.reference, {"x": 3}) == {"x": 3}
            await page.evaluate(
                "document.modelContext.dispatchEvent(new Event('toolchange'))"
            )
            assert await client.changed()
            await client.close()
            await browser.close()

    asyncio.run(exercise())
