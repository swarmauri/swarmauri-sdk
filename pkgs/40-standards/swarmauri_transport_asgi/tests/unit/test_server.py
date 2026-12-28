import asyncio
import pytest
from swarmauri_transport_asgi import ASGITransport


@pytest.mark.unit
def test_server_lifecycle_and_header_isolation():
    async def run():
        scopes = []

        async def app(scope, receive, send):
            scopes.append(scope)
            await send(
                {"type": "http.response.start", "status": 200, "headers": []}
            )
            await send({"type": "http.response.body", "body": b"pong"})

        transport = ASGITransport(app)
        async with transport.server(host="127.0.0.1", port=0, lifespan="off"):
            reader, writer = await asyncio.open_connection(
                "127.0.0.1", transport.bound_port
            )
            writer.write(
                b"GET / HTTP/1.1\r\nHost: localhost\r\n"
                b"X-Forwarded-Client-Cert: fake\r\nConnection: close\r\n\r\n"
            )
            await writer.drain()
            assert b"pong" in await asyncio.wait_for(reader.read(), 5)
            writer.close()
            await writer.wait_closed()
            assert "swarmauri.tls" not in scopes[0].get("extensions", {})
        with pytest.raises(RuntimeError):
            _ = transport.bound_port

    asyncio.run(run())
