from importlib.metadata import distribution
import pytest
import swarmauri_toolkit_client as package
import asyncio
from unittest.mock import AsyncMock
from jsonschema import ValidationError
from swarmauri_tooldefinition_default import ToolDefinition


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_toolkit_client")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 2
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_discover_refresh_and_validate():
    client = AsyncMock()
    client.list_tools.return_value = [
        ToolDefinition(
            "a.b",
            "opaque",
            input_schema={"type": "object", "required": ["query"]},
        )
    ]
    toolkit = package.ClientToolkit(client=client)
    asyncio.run(toolkit.discover())
    tool = next(iter(toolkit.tools.values()))
    with pytest.raises(ValidationError):
        tool()
    client.call_tool.assert_not_called()
    tool(query="ok")
    client.call_tool.assert_awaited_once_with("opaque", {"query": "ok"})
    client.list_tools.return_value = []
    asyncio.run(toolkit.refresh())
    assert not toolkit.tools
    with pytest.raises(RuntimeError):
        tool(query="again")
