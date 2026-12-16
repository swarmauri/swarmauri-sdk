from swarmauri_client_openapi import OpenAPIClient


async def inspect(endpoint, document):
    async with OpenAPIClient(
        endpoint=endpoint, specification=document
    ) as client:
        return await client.list_tools()
