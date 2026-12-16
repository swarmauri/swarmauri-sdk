from swarmauri_client_grpc import GRPCClient


async def inspect(channel, service_descriptor):
    client = GRPCClient(channel=channel, services=[service_descriptor])
    return await client.list_tools()
