import json
from importlib.metadata import distribution
from unittest.mock import AsyncMock, Mock

import httpx
import pytest
from swarmauri_core.inference import IBufferedInference
from swarmauri_llm_llamacpp import LlamaCppInferenceServer, LlamaCppModel
from swarmauri_standard.conversations.Conversation import Conversation
from swarmauri_standard.messages.HumanMessage import HumanMessage


def conversation():
    chat = Conversation()
    chat.add_message(HumanMessage(content="Hi"))
    return chat


def test_entry_points():
    entries = {
        e.group: e.load()
        for e in distribution("swarmauri_llm_llamacpp").entry_points
    }
    assert entries["swarmauri.llms"] is LlamaCppModel
    for cls in (LlamaCppModel, LlamaCppInferenceServer):
        assert cls.__module__ == f"swarmauri_llm_llamacpp.{cls.__name__}"
    assert issubclass(LlamaCppModel, IBufferedInference)
    assert entries["swarmauri.inference_servers"] is LlamaCppInferenceServer


@pytest.mark.asyncio
async def test_injected_client(monkeypatch):
    def unexpected(**kwargs):
        pytest.fail("Unexpected direct HTTP request")

    monkeypatch.setattr(httpx, "Client", unexpected)
    monkeypatch.setattr(httpx, "AsyncClient", unexpected)
    backend = Mock()
    backend.complete = Mock(return_value={"content": "sync"})
    backend.acomplete = AsyncMock(return_value={"content": "async"})
    model = LlamaCppModel(
        inference=backend, allowed_models=["local"], api_key="test-only"
    )
    assert model.predict(conversation()).get_last().content == "sync"
    assert (await model.apredict(conversation())).get_last().content == "async"
    assert (
        backend.acomplete.call_args.kwargs["headers"]["Authorization"]
        == "Bearer test-only"
    )
    assert "inference" not in model.model_dump()
    assert "test-only" not in model.model_dump_json()
    with pytest.raises(ValueError, match="differs"):
        model.complete({"model": "other"})
    with pytest.raises(ValueError, match="allowed_models"):
        LlamaCppModel(inference=backend)
    with pytest.raises(NotImplementedError):
        list(model.stream(conversation()))


@pytest.mark.asyncio
async def test_configured_endpoint(monkeypatch):
    def handle(request):
        assert str(request.url).startswith("https://example.test/api/v1/")
        if request.method == "GET":
            assert request.url.path.endswith("/models")
            return httpx.Response(200, json={"data": [{"id": "local"}]})
        assert request.url.path.endswith("/chat/completions")
        if json.loads(request.content)["stream"]:
            chunk = json.dumps({"choices": [{"delta": {"content": "token"}}]})
            return httpx.Response(200, text=f"data: {chunk}\n\ndata: [DONE]\n")
        return httpx.Response(
            200, json={"choices": [{"message": {"content": "done"}}]}
        )

    for name in ["Client", "AsyncClient"]:
        factory = getattr(httpx, name)
        monkeypatch.setattr(
            httpx,
            name,
            lambda factory=factory, **kw: factory(
                transport=httpx.MockTransport(handle), **kw
            ),
        )
    model = LlamaCppModel(BASE_URL="https://example.test/api/v1")
    assert model.name == "local"
    assert model.predict(conversation()).get_last().content == "done"
    assert (await model.apredict(conversation())).get_last().content == "done"
    assert list(model.stream(conversation())) == ["token"]
    assert [t async for t in model.astream(conversation())] == ["token"]
