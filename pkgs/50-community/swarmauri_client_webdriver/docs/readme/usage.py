from swarmauri_client_webdriver import WebDriverClient


async def inspect(endpoint):
    async with WebDriverClient(endpoint=endpoint) as client:
        session = await client.start_session()
        try:
            return await client.command(session["sessionId"], "GET", "/url")
        finally:
            await client.end_session(session["sessionId"])
