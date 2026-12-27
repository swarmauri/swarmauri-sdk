from pathlib import Path

import pytest
from swarmauri_document_default import Document
from swarmauri_vectorstore_annoy.AnnoyVectorStore import AnnoyVectorStore


class ContractEmbedding:
    resource = "Embedding"

    def fit(self, texts):
        return self

    def transform(self, texts):
        return [self.infer_vector(text) for text in texts]

    def infer_vector(self, text):
        from swarmauri_vector_default import Vector

        return Vector(
            value=[1.0, float(len(text)), float(sum(text.encode()) % 97)]
        )


@pytest.fixture
def vector_store():
    vs = AnnoyVectorStore(
        collection_name="test_annoy",
        vector_size=3,
        embedder=ContractEmbedding(),
    )
    vs.connect()
    yield vs
    # Cleanup after tests
    vs.delete()


@pytest.mark.unit
def test_ubc_resource(vector_store):
    assert vector_store.resource == "VectorStore"
    assert vector_store.embedder.resource == "Embedding"


@pytest.mark.unit
def test_ubc_type(vector_store):
    assert vector_store.type == "AnnoyVectorStore"


@pytest.mark.unit
def test_serialization(vector_store):
    assert (
        vector_store.id
        == AnnoyVectorStore.model_validate_json(
            vector_store.model_dump_json()
        ).id
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "collection_name",
    [
        "",
        ".",
        "..",
        "../outside",
        "/tmp/outside",
        "nested/name",
        r"..\outside",
        r"C:\outside",
        r"\\server\share",
        "a" * 129,
    ],
)
def test_index_path_rejects_unsafe_collection_names(
    tmp_path, monkeypatch, collection_name
):
    monkeypatch.chdir(tmp_path)
    store = AnnoyVectorStore(
        collection_name=collection_name,
        vector_size=3,
        embedder=ContractEmbedding(),
    )

    with pytest.raises(ValueError, match="collection_name"):
        store._index_path()


@pytest.mark.unit
def test_index_path_keeps_valid_collection_in_root(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    store = AnnoyVectorStore(
        collection_name="tenant-1.index_2",
        vector_size=3,
        embedder=ContractEmbedding(),
    )

    assert (
        Path(store._index_path())
        == (tmp_path / "tenant-1.index_2.ann").resolve()
    )


@pytest.mark.unit
def test_top_k(vector_store):
    documents = [
        Document(content="test"),
        Document(content="test1"),
        Document(content="test2"),
        Document(content="test3"),
    ]

    vector_store.add_documents(documents)
    results = vector_store.retrieve(query="test", top_k=2)
    assert len(results) == 2


@pytest.mark.unit
def test_document_count(vector_store):
    documents = [
        Document(content="test1"),
        Document(content="test2"),
        Document(content="test3"),
    ]

    vector_store.add_documents(documents)
    assert vector_store.document_count() == 3


@pytest.mark.unit
def test_get_document(vector_store):
    doc = Document(content="test document")
    vector_store.add_document(doc)
    retrieved_doc = vector_store.get_document(doc.id)
    assert retrieved_doc.id == doc.id
    assert retrieved_doc.content == doc.content


@pytest.mark.i9n
def test_default_embedding_round_trip():
    store = AnnoyVectorStore(collection_name="test_default", vector_size=100)
    store.connect()
    try:
        store.add_documents([Document(content="round trip")])
        assert store.retrieve("round trip", top_k=1)[0].content == "round trip"
    finally:
        store.delete()
