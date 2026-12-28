from swarmauri_client_graphql import GraphQLClient


async def queries(endpoint):
    async with GraphQLClient(endpoint=endpoint) as client:
        return await client.list_tools()
