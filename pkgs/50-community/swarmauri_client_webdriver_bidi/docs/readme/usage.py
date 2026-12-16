from swarmauri_client_webdriver_bidi import WebDriverBiDiClient


async def inspect(socket_url):
    async with await WebDriverBiDiClient.connect(socket_url) as client:
        return await client.send("session.status")
