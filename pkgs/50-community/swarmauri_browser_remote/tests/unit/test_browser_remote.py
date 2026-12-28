from importlib.metadata import distribution
import pytest
import swarmauri_browser_remote as package
from unittest.mock import AsyncMock
import asyncio


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_browser_remote")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_remote():
    browser = package.RemoteBrowser(
        endpoint="wss://example.test", headers={"Authorization": "private"}
    )
    engine = AsyncMock()
    asyncio.run(browser._launch(engine))
    engine.connect.assert_awaited_once_with(
        "wss://example.test", headers={"Authorization": "private"}
    )
    assert "private" not in browser.model_dump_json()
