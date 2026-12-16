from importlib.metadata import distribution
import pytest
import swarmauri_browser_cdp as package
import asyncio
from unittest.mock import AsyncMock


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_browser_cdp")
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
            {"browserContextId": "x"},
            {"targetId": "t"},
            {"sessionId": "1"},
            {},
            {},
        ]
        async with package.CDPBrowser(client=client) as browser:
            page = await browser.open("https://example.test")
            assert page.actions
            assert client.send.await_args.args[0] == "Page.navigate"
        assert client.send.await_args.args[0] == "Target.disposeBrowserContext"

    asyncio.run(exercise())


@pytest.mark.i9n
def test_chromium(tmp_path):
    import os
    import subprocess
    import time
    from swarmauri_client_cdp import CDPClient

    chrome = os.environ.get("SWARMAURI_CHROME_BINARY")
    if not chrome:
        pytest.skip("Set SWARMAURI_CHROME_BINARY")

    async def exercise(url):
        async with await CDPClient.connect(url) as client:
            async with package.CDPBrowser(client=client) as browser:
                page = await browser.open("data:text/html,<title>CDP</title>")
                async with asyncio.timeout(10):
                    while await page.get_title() != "CDP":
                        await asyncio.sleep(0.05)
                assert await page.screenshot()

    with subprocess.Popen(
        [
            chrome,
            "--headless=new",
            "--remote-debugging-port=0",
            f"--user-data-dir={tmp_path}",
            "about:blank",
        ]
    ) as process:
        try:
            port_file = tmp_path / "DevToolsActivePort"
            for _ in range(100):
                if port_file.exists():
                    break
                time.sleep(0.1)
            port, path = port_file.read_text().splitlines()
            asyncio.run(exercise(f"ws://127.0.0.1:{port}{path}"))
        finally:
            process.terminate()
