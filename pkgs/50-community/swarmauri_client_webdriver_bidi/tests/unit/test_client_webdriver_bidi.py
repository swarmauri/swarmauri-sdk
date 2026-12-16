from importlib.metadata import distribution
import pytest
import swarmauri_client_webdriver_bidi as package
import asyncio
import json


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_client_webdriver_bidi")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_commands():
    async def exercise():
        class Socket:
            def __init__(self):
                self.q = asyncio.Queue()
                self.sent = []

            async def send(self, text):
                self.sent.append(json.loads(text))
                if len(self.sent) == 2:
                    await self.q.put('{"method":"event"}')
                    for request in reversed(self.sent):
                        await self.q.put(
                            json.dumps(
                                dict(
                                    id=request["id"], result=request["method"]
                                )
                            )
                        )

            async def recv(self):
                return await self.q.get()

            async def close(self):
                self.closed = True

        socket = Socket()
        async with await package.WebDriverBiDiClient.attach(socket) as client:
            assert await asyncio.gather(
                client.send("one"), client.send("two")
            ) == ["one", "two"]
            assert (await anext(client.events()))["method"] == "event"
        assert socket.closed

    asyncio.run(exercise())
