"""Verify adapter dispatch, interchangeable types and resource identity."""

import asyncio
import inspect

import pytest
from pydantic import ValidationError

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.agents.RealtimeAgentBase import RealtimeAgentBase
from swarmauri_base.agents.RealtimeInputAdapterBase import (
    RealtimeInputAdapterBase,
)
from swarmauri_base.agents.RealtimeOutputAdapterBase import (
    RealtimeOutputAdapterBase,
)
from swarmauri_base.embeddings.VisionEmbeddingBase import VisionEmbeddingBase
from swarmauri_base.live_models.inputs.TextInput import TextInput
from swarmauri_base.live_models.events.TextDeltaEvent import TextDeltaEvent
from swarmauri_base.vector_stores.VisionVectorStoreBase import (
    VisionVectorStoreBase,
)
from swarmauri_core.agents import IRealtimeInputAdapter, IRealtimeOutputAdapter
from swarmauri_core.embeddings import IVisionEmbedding
from swarmauri_core.vector_stores import IVisionVectorStore
from swarmauri_values.image_stores.StoredImage import StoredImage

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "base,contract,kind",
    [
        (
            RealtimeInputAdapterBase,
            IRealtimeInputAdapter,
            ResourceTypes.REALTIME_INPUT_ADAPTER,
        ),
        (
            RealtimeOutputAdapterBase,
            IRealtimeOutputAdapter,
            ResourceTypes.REALTIME_OUTPUT_ADAPTER,
        ),
        (VisionEmbeddingBase, IVisionEmbedding, ResourceTypes.EMBEDDING),
        (
            VisionVectorStoreBase,
            IVisionVectorStore,
            ResourceTypes.VECTOR_STORE,
        ),
    ],
)
def test_family_contract(base, contract, kind):
    assert base.__bases__ == (contract, ComponentBase)
    assert inspect.isabstract(base)
    assert base.model_fields["resource"].default == kind.value
    assert base.model_fields["type"].default == base.__name__
    assert DynamicBase._registry[base.__name__]["model_cls"] is base


def test_realtime_variants(monkeypatch):
    monkeypatch.setattr(DynamicBase, "_registry", {})

    @ComponentBase.register_model()
    class DemoAgent(RealtimeAgentBase):
        live_model: None = None
        tool_executor: None = None
        config: None = None

        def run(self, *args, **kwargs):
            return self._adapt_input(args[0])

        async def arun(self, *args, **kwargs):
            return self.run(*args, **kwargs)

    with pytest.raises(ValidationError):
        DemoAgent(input_adapter={"type": "unknown"})

    @ComponentBase.register_type(RealtimeInputAdapterBase)
    class Prefix(RealtimeInputAdapterBase):
        prefix: str

        def adapt(self, value):
            return TextInput(payload=self.prefix + value)

    @ComponentBase.register_type(RealtimeInputAdapterBase)
    class Upper(RealtimeInputAdapterBase):
        def adapt(self, value):
            return TextInput(payload=value.upper())

    @ComponentBase.register_type(RealtimeOutputAdapterBase)
    class Sink(RealtimeOutputAdapterBase):
        def handle(self, event):
            return event.get_payload()

        async def ahandle(self, event):
            return self.handle(event)

    for adapter, text in [(Prefix(prefix="!"), "!hi"), (Upper(), "HI")]:
        agent = DemoAgent(input_adapter=adapter, output_adapter=Sink())
        copy = DemoAgent.model_validate_json(agent.model_dump_json())
        assert type(copy.input_adapter) is type(adapter)
        assert copy.run("hi").payload == text
        event = TextDeltaEvent(payload=text)
        assert copy.output_adapter.handle(event) == text
        assert asyncio.run(copy.output_adapter.ahandle(event)) == text


def test_image_vector_lookup():
    image = StoredImage(id="im", data=b"abc", media_type="image/png")

    class ExampleEmbedding(VisionEmbeddingBase):
        def represent(self, image):
            return (float(len(image.data)),)

    class ExampleStore(VisionVectorStoreBase):
        def find(self, vector, top_k=5):
            return (image,)[:top_k] if vector == (3.0,) else ()

    store = ExampleStore()
    assert store.find(ExampleEmbedding().represent(image)) == (image,)
    assert store.model_dump()["resource"] == "VectorStore"
