from importlib.metadata import distribution
import pytest
import swarmauri_client_webdriver as package
import asyncio
import httpx


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_client_webdriver")
    assert dist.version == package.__version__
    entries = list(dist.entry_points)
    assert len(entries) == 1
    for entry in entries:
        assert entry.load() is getattr(package, entry.name)


@pytest.mark.unit
def test_requests():
    async def exercise():
        paths = []

        def respond(req):
            paths.append((req.method, req.url.path))
            return httpx.Response(200, json={"value": {"sessionId": "x"}})

        async with httpx.AsyncClient(
            base_url="https://example.test",
            transport=httpx.MockTransport(respond),
        ) as http:
            client = package.WebDriverClient(http_client=http)
            assert (await client.start_session())["sessionId"] == "x"
            await client.end_session("x")
            assert paths == [("POST", "/session"), ("DELETE", "/session/x")]

    asyncio.run(exercise())
