from swarmauri_client_mcp import MCPClient


async def tools(endpoint):
    async with MCPClient.connect(endpoint) as client:
        return await client.list_tools()
