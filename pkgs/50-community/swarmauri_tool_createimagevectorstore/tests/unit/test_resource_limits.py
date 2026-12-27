"""Resource budgets and atomic publication for image collections."""

import importlib

import pytest

from swarmauri_tool_createimagevectorstore import CreateImageVectorStoreTool

pytestmark = pytest.mark.unit
implementation = importlib.import_module(CreateImageVectorStoreTool.__module__)


class CountingEmbedder:
    def __init__(self, *vectors):
        self.vectors = iter(vectors)
        self.calls = 0

    def infer_vector(self, image):
        self.calls += 1
        return next(self.vectors)


def test_record_count_and_direct_result_limit():
    tool = CreateImageVectorStoreTool()
    records = [{"id": str(i), "embedding": [1]} for i in range(10_000)]
    assert tool(records)["count"] == 10_000
    store = tool.vector_store
    hits = store.retrieve_by_vector([1], top_k=500)
    assert [h["id"] for h in hits] == [str(i) for i in range(500)]
    with pytest.raises(ValueError, match="top_k"):
        store.retrieve_by_vector([1], top_k=501)
    with pytest.raises(ValueError, match="records"):
        tool(records + [{"id": "extra", "embedding": [1]}])
    assert tool.vector_store is store


def test_dimension_limit_applies_to_stored_and_query_vectors():
    tool = CreateImageVectorStoreTool()
    vector = [1] * 8192
    tool([{"id": "a", "embedding": vector}])
    store = tool.vector_store
    assert store.retrieve_by_vector(vector)[0]["id"] == "a"
    with pytest.raises(ValueError, match="too many embedding dimensions"):
        tool([{"id": "a", "embedding": vector + [1]}])
    with pytest.raises(ValueError, match="too many embedding dimensions"):
        store.retrieve_by_vector(vector + [1])
    assert tool.vector_store is store


@pytest.mark.parametrize("field,limit", [("id", 512), ("uri", 4096)])
def test_character_limits(field, limit):
    tool = CreateImageVectorStoreTool()
    row = {"id": "a", "embedding": [1], field: "\u00e9" * limit}
    tool([row])
    store = tool.vector_store
    assert store.retrieve_by_vector([1])[0][field] == row[field]
    with pytest.raises(ValueError, match=field):
        tool([{**row, field: row[field] + "x"}])
    assert tool.vector_store is store


def test_compact_utf8_metadata_limit():
    tool = CreateImageVectorStoreTool()
    # {"k":""} takes eight bytes before adding the two-byte characters.
    text = "\u00e9" * ((65536 - 8) // 2)
    row = {"id": "a", "embedding": [1], "metadata": {"k": text}}
    tool([row])
    store = tool.vector_store
    hit = store.retrieve_by_vector([1])[0]
    assert hit["metadata"] == row["metadata"]
    with pytest.raises(ValueError, match="metadata"):
        tool([{**row, "metadata": {"k": text + "x"}}])
    assert tool.vector_store is store


def test_aggregate_metadata_before_embedding(monkeypatch):
    monkeypatch.setattr(implementation, "_MAX_TOTAL_METADATA_BYTES", 12)
    embedder = CountingEmbedder([1])
    tool = CreateImageVectorStoreTool(image_embedder=embedder)
    # Omitted metadata counts as {} (2 bytes), followed by 10 bytes.
    first = {"id": "a", "image": b"pixel"}
    last = {"id": "b", "embedding": [1], "metadata": {"k": "\u00e9"}}
    tool([first, last])
    store = tool.vector_store
    with pytest.raises(ValueError, match="metadata"):
        tool([first, {**last, "metadata": {"k": "\u00e9x"}}])
    assert embedder.calls == 1
    assert tool.vector_store is store


@pytest.mark.parametrize("budget, calls", [(6, 1), (5, 0)])
def test_mixed_batch_coordinate_budget(monkeypatch, budget, calls):
    monkeypatch.setattr(implementation, "_MAX_COORDINATES", budget)
    embedder = CountingEmbedder([1, 0, 0])
    tool = CreateImageVectorStoreTool(image_embedder=embedder)
    tool([{"id": "old", "embedding": [1]}])
    store = tool.vector_store
    rows = [{"id": "a", "image": b"a"}, {"id": "b", "embedding": [1, 0, 0]}]
    if calls:
        assert tool(rows) == {"count": 2, "dimensions": 3}
    else:
        with pytest.raises(ValueError, match="coordinate"):
            tool(rows)
        assert tool.vector_store is store
    assert embedder.calls == calls


@pytest.mark.parametrize(
    "bad",
    [
        {"id": "a", "embedding": [1]},
        {"id": "b", "embedding": [0]},
        {"id": "b", "embedding": [1] * 8193},
        {"id": "b", "image": None},
        {"id": "b", "image": b"x", "embedding": [1]},
        {"id": "b", "embedding": [1], "metadata": {"k": "x" * 65536}},
        {"id": "b", "image": b"x", "uri": "x" * 4097},
    ],
    ids=["duplicate", "zero", "width", "null", "both", "metadata", "uri"],
)
def test_late_invalid_record_prevents_embedding(bad):
    embedder = CountingEmbedder()
    tool = CreateImageVectorStoreTool(image_embedder=embedder)
    with pytest.raises(ValueError):
        tool([{"id": "a", "image": b"a"}, bad])
    assert embedder.calls == 0
    assert tool.vector_store is None


def test_known_width_mismatch_prevents_embedding():
    embedder = CountingEmbedder()
    tool = CreateImageVectorStoreTool(image_embedder=embedder)
    with pytest.raises(ValueError, match="dimensions"):
        tool(
            [
                {"id": "a", "image": b"a"},
                {"id": "b", "embedding": [1]},
                {"id": "c", "embedding": [1, 2]},
            ]
        )
    assert embedder.calls == 0


@pytest.mark.parametrize(
    "vectors, message, calls",
    [
        ([[1, 2, 3]], "coordinate", 1),
        ([[1] * 8193], "dimensions", 1),
        ([[1], [1, 2]], "dimensions", 2),
    ],
    ids=["total", "width", "mismatch"],
)
def test_generated_vectors_stop_early(monkeypatch, vectors, message, calls):
    monkeypatch.setattr(implementation, "_MAX_COORDINATES", 5)
    embedder = CountingEmbedder(*vectors)
    tool = CreateImageVectorStoreTool(image_embedder=embedder)
    tool([{"id": "old", "embedding": [1]}])
    store = tool.vector_store
    with pytest.raises(ValueError, match=message):
        tool([{"id": "a", "image": b"a"}, {"id": "b", "image": b"b"}])
    assert embedder.calls == calls
    assert tool.vector_store is store
