from swarmauri_client_a2a import A2AClient


async def delegate(endpoint, text):
    async with A2AClient(endpoint=endpoint, rpc_path="/rpc") as client:
        card = await client.discover_agent()
        return card["name"], await client.delegate(text)
