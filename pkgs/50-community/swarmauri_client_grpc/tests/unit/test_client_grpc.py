from importlib.metadata import distribution
import pytest
import swarmauri_client_grpc as package
import asyncio
import grpc
from google.protobuf import descriptor_pb2, descriptor_pool


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_client_grpc")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.i9n
def test_local_rpc():
    async def exercise():
        file = descriptor_pb2.FileDescriptorProto(
            name="echo.proto", syntax="proto3"
        )
        msg = file.message_type.add(name="Text")
        msg.field.add(name="text", number=1, type=9, label=1)
        svc = file.service.add(name="Echo")
        svc.method.add(name="Reply", input_type=".Text", output_type=".Text")
        descriptor = (
            descriptor_pool.DescriptorPool().Add(file).services_by_name["Echo"]
        )
        server = grpc.aio.server()

        async def echo(data, context):
            return data

        server.add_generic_rpc_handlers(
            (
                grpc.method_handlers_generic_handler(
                    "Echo",
                    {"Reply": grpc.unary_unary_rpc_method_handler(echo)},
                ),
            )
        )
        port = server.add_insecure_port("127.0.0.1:0")
        await server.start()
        try:
            async with grpc.aio.insecure_channel(
                f"127.0.0.1:{port}"
            ) as channel:
                client = package.GRPCClient(
                    channel=channel, services=[descriptor]
                )
                (tool,) = await client.list_tools()
                assert await client.call_tool(
                    tool.reference, {"text": "ok"}
                ) == {"text": "ok"}
        finally:
            await server.stop(None)

    asyncio.run(exercise())
