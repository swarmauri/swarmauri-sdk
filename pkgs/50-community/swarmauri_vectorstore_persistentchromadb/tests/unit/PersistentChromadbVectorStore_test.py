import os
import sys
from unittest.mock import Mock

import chromadb
import pytest
from swarmauri_standard.documents.Document import Document
from swarmauri_vectorstore_persistentchromadb.PersistentChromaDBVectorStore import (  # noqa: E501
    PersistentChromaDBVectorStore,
)

PATH = os.getenv(
    "CHROMADB_PATH", "./chromadb_data"
)  # This is a placeholder, the actual value is not provided
COLLECTION_NAME = os.getenv("CHROMADB_COLLECTION_NAME", "test_collection")


# Fixture for creating a PersistentChromaDBVectorStore instance
@pytest.fixture
def vector_store():
    if not PATH or not COLLECTION_NAME:
        pytest.skip("ChromaDB is not properly configured")
    vs = PersistentChromaDBVectorStore(
        path=PATH,
        collection_name=COLLECTION_NAME,
        vector_size=100,
    )
    return vs


@pytest.mark.unit
def test_ubc_resource(vector_store):
    assert vector_store.resource == "VectorStore"
    assert vector_store.embedder.resource == "Embedding"


@pytest.mark.unit
def test_ubc_type(vector_store):
    assert vector_store.type == "PersistentChromaDBVectorStore"


@pytest.mark.unit
def test_serialization(vector_store):
    assert (
        vector_store.id
        == vector_store.model_validate_json(vector_store.model_dump_json()).id
    )


@pytest.mark.unit
def test_server_client(monkeypatch):
    client = Mock()
    monkeypatch.setattr(chromadb, "HttpClient", client)
    vs = PersistentChromaDBVectorStore(
        server_url="https://chroma.example:8443",
        collection_name=COLLECTION_NAME,
        vector_size=100,
    )
    vs.connect()
    client.assert_called_once_with(
        host="https://chroma.example:8443", ssl=True
    )
    client.return_value.get_or_create_collection.assert_called_once_with(
        name=COLLECTION_NAME, embedding_function=None
    )


@pytest.mark.unit
def test_default_connection(vector_store, monkeypatch):
    client = Mock()
    monkeypatch.setattr(chromadb, "Client", client)
    if sys.version_info >= (3, 15):
        with pytest.raises(ValueError, match="server_url"):
            vector_store.connect()
        client.assert_not_called()
    else:
        vector_store.connect()
        client.assert_called_once_with()


@pytest.mark.unit
def test_top_k(vector_store):
    vs = vector_store
    if sys.version_info >= (3, 15):
        if not os.getenv("CHROMADB_TEST_URL"):
            pytest.skip("Set CHROMADB_TEST_URL for the Chroma server test")
        vs = PersistentChromaDBVectorStore(
            server_url=os.environ["CHROMADB_TEST_URL"],
            collection_name=COLLECTION_NAME,
            vector_size=100,
        )
    vs.connect()
    documents = [
        Document(content="test"),
        Document(content="test1"),
        Document(content="test2"),
        Document(content="test3"),
    ]

    vs.add_documents(documents)
    assert len(vs.retrieve(query="test", top_k=2)) == 2
