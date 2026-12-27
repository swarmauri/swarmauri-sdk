"""Exercise registration, persistence and the tool contract."""

import json
from types import SimpleNamespace
from swarmauri_tool_queryimagevectorstore import QueryImageVectorStoreTool
from importlib.metadata import entry_points

import pytest

from swarmauri_tool_createimagevectorstore import CreateImageVectorStoreTool


pytestmark = pytest.mark.unit


def test_registration_and_serialization() -> None:
    (entry,) = entry_points(
        group="swarmauri.tools", name="CreateImageVectorStoreTool"
    )
    assert entry.load() is CreateImageVectorStoreTool
    tool = CreateImageVectorStoreTool()
    restored = CreateImageVectorStoreTool.model_validate_json(
        tool.model_dump_json()
    )
    assert restored.id == tool.id
    assert (restored.resource, restored.type) == (
        "Tool",
        "CreateImageVectorStoreTool",
    )
    assert [p.name for p in restored.parameters] == ["records"]


class PixelEmbedder:
    """Read one RGB pixel from a binary PPM fixture."""

    def infer_vector(self, image: bytes) -> list[float]:
        header, _, rgb = image.partition(b"255\n")
        if header != b"P6\n1 1\n" or len(rgb) != 3:
            raise ValueError("expected one RGB pixel")
        return [channel / 255 for channel in rgb]


def test_real_query_with_image_embedding_and_filter() -> None:
    red = b"P6\n1 1\n255\n\xff\x00\x00"
    blue = b"P6\n1 1\n255\n\x00\x00\xff"
    adapter = PixelEmbedder()
    creator = CreateImageVectorStoreTool(image_embedder=adapter)
    assert creator.vector_store is None
    result = creator.call(
        [
            {
                "id": "blue",
                "image": blue,
                "uri": "assets/blue.ppm",
                "metadata": {"set": "test"},
            },
            {"id": "red", "image": red, "metadata": {"set": "train"}},
            {
                "id": "pink",
                "embedding": [1, 0.5, 0.5],
                "metadata": {"set": "test"},
            },
        ]
    )
    assert result == {"count": 3, "dimensions": 3}
    query = QueryImageVectorStoreTool(
        vector_store=creator.vector_store, image_embedder=adapter
    )
    assert query(image=blue, top_k=1) == [
        {
            "id": "blue",
            "uri": "assets/blue.ppm",
            "rank": 1,
            "score": 1.0,
            "metadata": {"set": "test"},
        }
    ]
    hits = query(embedding=[1, 0, 0], top_k=2, metadata_filter={"set": "test"})
    assert [(hit["id"], hit["rank"]) for hit in hits] == [
        ("pink", 1),
        ("blue", 2),
    ]
    assert hits[0]["score"] == pytest.approx(1 / (1.5**0.5))
    assert query(image=red, top_k=1)[0]["id"] == "red"
    dumped = creator.model_dump_json()
    assert "image_embedder" not in json.loads(dumped)
    assert (
        CreateImageVectorStoreTool.model_validate_json(dumped).vector_store
        is None
    )


def test_snapshot_and_returned_metadata_are_independent() -> None:
    creator = CreateImageVectorStoreTool(image_embedder=PixelEmbedder())
    metadata = {"tags": ["blue"]}
    vector = [0, 1]
    creator([{"id": "one", "metadata": metadata, "embedding": vector}])
    first = creator.vector_store
    metadata["tags"].clear()
    vector.reverse()
    hit = first.retrieve_by_vector([0, 1])[0]
    assert hit["metadata"] == {"tags": ["blue"]}
    assert hit["score"] == 1
    hit["metadata"]["tags"].clear()
    with pytest.raises(ValueError, match="RGB pixel"):
        creator([{"id": "new", "embedding": [1]}, {"id": "bad", "image": b""}])
    assert creator.vector_store is first
    creator([{"id": "new", "embedding": [1]}])
    assert first.retrieve_by_vector([0, 1])[0]["metadata"] == {
        "tags": ["blue"]
    }
    assert creator.vector_store.retrieve_by_vector([1])[0]["id"] == "new"


def test_stable_ties_and_extreme_magnitudes() -> None:
    tool = CreateImageVectorStoreTool()
    tool(
        [
            {"id": "z", "embedding": [1e308, 1e308]},
            {"id": "a", "embedding": [1e-320, 1e-320]},
            {"id": "b", "embedding": [-1, -1]},
        ]
    )
    hits = tool.vector_store.retrieve_by_vector([1, 1])
    assert [hit["id"] for hit in hits] == ["z", "a", "b"]
    assert [hit["score"] for hit in hits] == pytest.approx([1, 1, -1])
    with pytest.raises(ValueError, match="dimensions"):
        tool.vector_store.retrieve_by_vector([1])
    with pytest.raises(ValueError, match="top_k"):
        tool.vector_store.retrieve_by_vector([1, 1], top_k=True)


@pytest.mark.parametrize("wrapped", [False, True])
def test_vector_wrapper(wrapped: bool) -> None:
    class Embedder:
        def infer_vector(self, image):
            vector = SimpleNamespace(value=[2.0, 1.0])
            return [vector] if wrapped else vector

    tool = CreateImageVectorStoreTool(image_embedder=Embedder())
    assert tool([{"id": "abc", "image": b"data"}])["dimensions"] == 2


@pytest.mark.parametrize(
    "records",
    [
        [],
        [None],
        [{"id": "x"}],
        [{"id": "x", "image": None}],
        [{"id": "x", "image": b"data"}],
        [{"id": "x", "image": b"data", "embedding": [1]}],
        [{"id": " ", "embedding": [2]}],
        [{"id": "x", "embedding": [1], "metadata": {"x": {1: 2}}}],
        [{"id": "x", "embedding": [2], "metadata": {"x": float("inf")}}],
        [{"id": "x", "embedding": [1]}, {"id": "x", "embedding": [2]}],
        [{"id": "x", "embedding": [1]}, {"id": "y", "embedding": [1, 0]}],
        *[
            [{"id": "x", "embedding": v}]
            for v in [
                [],
                [True],
                "12",
                [0],
                [1, None],
                [float("nan")],
                [float("inf")],
                [10**400],
            ]
        ],
    ],
)
def test_invalid_record_never_publishes_a_store(records) -> None:
    tool = CreateImageVectorStoreTool()
    with pytest.raises(ValueError):
        tool(records)
    assert tool.vector_store is None
