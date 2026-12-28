from swarmauri_client_cdp import CDPClient


async def inspect(socket_url):
    async with await CDPClient.connect(socket_url) as client:
        return await client.send("Browser.getVersion")
