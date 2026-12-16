from importlib.metadata import distribution
import pytest
import swarmauri_client_graphql as package
import asyncio
import json
import httpx
from graphql import graphql_sync, build_schema


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_client_graphql")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_introspection_and_call():
    schema = build_schema("type Query { echo(text:String!):String }")

    def respond(req):
        body = json.loads(req.content)
        result = graphql_sync(
            schema,
            body["query"],
            root_value={"echo": lambda info, text: text},
            variable_values=body["variables"],
        )
        return httpx.Response(200, json=result.formatted)

    async def exercise():
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(respond),
            base_url="https://example.test",
        ) as http:
            client = package.GraphQLClient(http_client=http)
            (tool,) = await client.list_tools()
            assert tool.input_schema["required"] == ["text"]
            assert await client.call_tool(tool.reference, {"text": "a"}) == {
                "echo": "a"
            }

    asyncio.run(exercise())
