from importlib.metadata import distribution
import pytest
import swarmauri_toolkit_browser as package
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock
from swarmauri_toolkit_browser.BrowserToolkit import TOOLS


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_toolkit_browser")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 26
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_all_actions():
    page = SimpleNamespace(perform=AsyncMock())
    assert len(package.BrowserToolkit(page=page).tools) == 22
    assert len(TOOLS) == 25
    for cls in TOOLS:
        tool = cls(page=page)
        args = {
            k: {"integer": 0, "number": 1, "boolean": False, "string": "x"}[
                v["type"]
            ]
            for k, v in tool.input_schema["properties"].items()
        }
        asyncio.run(tool.acall(**args))
        page.perform.assert_awaited_with(
            tool.name.removeprefix("browser_"), **args
        )
