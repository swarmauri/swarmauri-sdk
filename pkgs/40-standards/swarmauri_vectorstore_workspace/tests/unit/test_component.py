from swarmauri_base.vectors.VectorBase import VectorBase
from swarmauri_core.vector_stores.IVectorStore import IVectorStore
from swarmauri_embedding_workspace.WorkspaceEmbedding import (
    WorkspaceChunk,
    WorkspaceEmbedding,
)
from swarmauri_vectorstore_workspace import WorkspaceVectorStore


class FixtureBackend(IVectorStore):
    def __init__(self):
        self.docs = {}

    def add_document(self, document):
        self.docs[document.id] = document

    def add_documents(self, documents):
        for document in documents:
            self.add_document(document)

    def get_document(self, doc_id):
        return self.docs.get(doc_id)

    def get_all_documents(self):
        return list(self.docs.values())

    def update_document(self, doc_id, updated_document):
        self.docs[doc_id] = updated_document

    def delete_document(self, doc_id):
        self.docs.pop(doc_id, None)

    def clear_documents(self):
        self.docs.clear()

    def document_count(self):
        return len(self.docs)


def test_edit_rename_and_reopen():
    backend = FixtureBackend()
    embedder = WorkspaceEmbedding(
        content_encoder=lambda _: VectorBase(value=[1, 0]),
        content_dimensions=2,
        encoder_revision="fixture",
    )
    index = WorkspaceVectorStore(
        backend=backend, embedding=embedder, workspace="fixture"
    )
    index.replace_file(
        "old/name.py", "a", [WorkspaceChunk("old/name.py", 0, 1, "a", 1, 2)]
    )
    index.replace_file(
        "new/name.py",
        "b",
        [WorkspaceChunk("new/name.py", 0, 1, "b", 12, 14)],
        previous_path="old/name.py",
    )
    reopened = WorkspaceVectorStore(
        backend=backend, embedding=embedder, workspace="fixture"
    )
    assert reopened.search("a", path_scope="old") == []
    (hit,) = reopened.search("b", path_scope="new")
    assert hit.content == "b"
    assert (hit.metadata["start_line"], hit.metadata["end_line"]) == (12, 14)
    assert len(backend.docs) == 2
