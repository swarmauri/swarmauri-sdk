from importlib.metadata import distribution
import pytest
import swarmauri_client_a2a as package
import asyncio
import json
import httpx


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_client_a2a")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_delegation():
    def respond(req):
        if req.method == "GET":
            assert req.url.path == "/.well-known/agent-card.json"
            return httpx.Response(200, json={"name": "Echo"})
        data = json.loads(req.content)
        assert data["method"] == "SendMessage"
        assert data["params"]["message"]["parts"] == [{"text": "hello"}]
        return httpx.Response(
            200,
            json={
                "jsonrpc": "2.0",
                "id": data["id"],
                "result": {"task": {"id": "test"}},
            },
        )

    async def exercise():
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(respond),
            base_url="https://example.test",
        ) as http:
            client = package.A2AClient(http_client=http)
            assert (await client.discover_agent())["name"] == "Echo"
            assert (await client.delegate("hello"))["task"]["id"] == "test"
            assert not hasattr(client, "call_tool")

    asyncio.run(exercise())
