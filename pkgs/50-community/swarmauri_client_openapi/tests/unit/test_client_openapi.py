from importlib.metadata import distribution
import pytest
import swarmauri_client_openapi as package
import asyncio
import httpx


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_client_openapi")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_discovery():
    async def exercise():
        def respond(req):
            return httpx.Response(200, json={"path": req.url.path})

        spec = {
            "paths": {
                "/items/{id}": {
                    "get": {
                        "operationId": "find",
                        "parameters": [
                            {
                                "name": "id",
                                "in": "path",
                                "required": True,
                                "schema": {"type": "string"},
                            }
                        ],
                    }
                }
            }
        }
        async with httpx.AsyncClient(
            base_url="https://example.test",
            transport=httpx.MockTransport(respond),
        ) as http:
            client = package.OpenAPIClient(
                http_client=http, specification=spec
            )
            (tool,) = await client.list_tools()
            assert await client.call_tool(tool.reference, {"id": "123"}) == {
                "path": "/items/123"
            }

    asyncio.run(exercise())
