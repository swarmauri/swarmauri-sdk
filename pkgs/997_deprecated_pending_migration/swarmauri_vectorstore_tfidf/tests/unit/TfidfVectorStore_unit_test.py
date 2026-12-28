import pytest
from swarmauri_document_default import Document
from swarmauri_vectorstore_tfidf.TfidfVectorStore import TfidfVectorStore


@pytest.mark.unit
def test_ubc_resource():
    vs = TfidfVectorStore()
    assert vs.resource == "VectorStore"
    assert vs.embedder.resource == "Embedding"


@pytest.mark.unit
def test_ubc_type():
    vs = TfidfVectorStore()
    assert vs.type == "TfidfVectorStore"


@pytest.mark.unit
def test_serialization():
    vs = TfidfVectorStore()
    assert (
        vs.id == TfidfVectorStore.model_validate_json(vs.model_dump_json()).id
    )


@pytest.mark.unit
def test_top_k():
    vs = TfidfVectorStore()
    documents = [
        Document(content="test"),
        Document(content="test1"),
        Document(content="test2"),
        Document(content="test3"),
    ]

    vs.add_documents(documents)
    results = vs.retrieve(query="test2", top_k=2)
    assert len(results) == 2
    assert results[0].content == "test2"
