import pytest
from swarmauri_base.inference_servers import InferenceServerBase


@pytest.mark.asyncio
async def test_context_stops_after_error():
    events = []

    class Server(InferenceServerBase):
        @property
        def endpoint(self):
            return "http://localhost"

        async def start(self):
            events.append("start")

        async def stop(self):
            events.append("stop")

    with pytest.raises(RuntimeError):
        async with Server() as s:
            assert s.resource == "InferenceServer"
            raise RuntimeError()
    assert events == ["start", "stop"]
