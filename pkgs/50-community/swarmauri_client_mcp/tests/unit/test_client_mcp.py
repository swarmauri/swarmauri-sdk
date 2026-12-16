from importlib.metadata import distribution
import pytest
import swarmauri_client_mcp as package
import asyncio
from unittest.mock import AsyncMock
from mcp.types import ListToolsResult, Tool


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_client_mcp")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_discover_and_disconnect():
    client = package.MCPClient()
    with pytest.raises(RuntimeError):
        asyncio.run(client.list_tools())
    client._session = AsyncMock()
    client._session.list_tools.return_value = ListToolsResult(
        tools=[Tool(name="lookup", inputSchema={"type": "object"})]
    )
    assert asyncio.run(client.list_tools())[0].reference == "lookup"
    assert "_session" not in client.model_dump()
