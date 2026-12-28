"""Core contracts use shared image and live-session types."""

from inspect import isabstract, iscoroutinefunction
from typing import get_type_hints

import pytest

from swarmauri_core.agents import IRealtimeInputAdapter, IRealtimeOutputAdapter
from swarmauri_core.embeddings import IVisionEmbedding
from swarmauri_core.image_stores import IStoredImage
from swarmauri_core.live_models.ILiveEvent import ILiveEvent
from swarmauri_core.live_models.ILiveInput import ILiveInput
from swarmauri_core.measurements.types import RealVector
from swarmauri_core.vector_stores import IVisionVectorStore


@pytest.mark.unit
def test_adapter_contracts():
    assert get_type_hints(IRealtimeInputAdapter.adapt)["return"] is ILiveInput
    for fn in (IRealtimeOutputAdapter.handle, IRealtimeOutputAdapter.ahandle):
        assert get_type_hints(fn)["event"] is ILiveEvent
    assert iscoroutinefunction(IRealtimeOutputAdapter.ahandle)
    assert not iscoroutinefunction(IRealtimeOutputAdapter.handle)


@pytest.mark.unit
def test_image_query_contracts():
    assert isabstract(IVisionEmbedding) and isabstract(IVisionVectorStore)
    assert get_type_hints(IVisionEmbedding.represent)["image"] is IStoredImage
    assert get_type_hints(IVisionEmbedding.represent)["return"] == RealVector
    assert get_type_hints(IVisionVectorStore.find)["vector"] == RealVector
