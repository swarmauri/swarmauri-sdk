from swarmauri_toolkit_client import ClientToolkit


async def discover(client):
    toolkit = ClientToolkit(client=client, namespace="site_")
    await toolkit.discover()
    return toolkit
