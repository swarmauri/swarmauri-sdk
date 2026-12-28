from swarmauri_client_webmcp import WebMCPClient


async def tools(page):
    client = WebMCPClient(page=page)
    try:
        if await client.available():
            return [tool.name for tool in await client.list_tools()]
        return []
    finally:
        await client.close()
