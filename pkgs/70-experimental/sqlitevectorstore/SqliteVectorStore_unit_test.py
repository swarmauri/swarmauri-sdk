import pytest
from swarmauri_document_default import Document
from swarmauri_vector_default import Vector
from SqliteVectorStore import SqliteVectorStore


@pytest.mark.unit
def test_ubc_resource():
    vs = SqliteVectorStore()
    assert vs.resource == "VectorStore"
    assert vs.embedder.resource == "Embedding"


@pytest.mark.unit
def test_ubc_type():
    vs = SqliteVectorStore()
    assert vs.type == "SqliteVectorStore"


@pytest.mark.unit
def test_serialization():
    vs = SqliteVectorStore()
    assert (
        vs.id == SqliteVectorStore.model_validate_json(vs.model_dump_json()).id
    )


@pytest.mark.unit
def test_top_k_orders_by_increasing_distance(tmp_path):
    store = SqliteVectorStore(db_path=str(tmp_path / "vectors.db"))
    store.add_documents(
        [
            Document(id="far", content="far", embedding=Vector(value=[10, 0])),
            Document(
                id="near", content="near", embedding=Vector(value=[1, 1])
            ),
            Document(
                id="exact", content="exact", embedding=Vector(value=[1, 0])
            ),
        ]
    )
    assert store.retrieve([1, 0], top_k=2) == ["exact", "near"]
