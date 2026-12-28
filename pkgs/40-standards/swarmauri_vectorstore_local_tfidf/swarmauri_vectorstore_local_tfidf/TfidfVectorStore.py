from typing import List, Literal

from pydantic import PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.vector_stores.VectorStoreBase import (
    VectorStoreBase,
    document_keywords,
)
from swarmauri_base.vector_stores.VectorStoreRetrieveMixin import (
    VectorStoreRetrieveMixin,
)
from swarmauri_base.vector_stores.VectorStoreSaveLoadMixin import (
    VectorStoreSaveLoadMixin,
)

from swarmauri_document_default import Document
from swarmauri_embedding_local_tfidf import TfidfEmbedding
from swarmauri_similarity_cosine import CosineSimilarity


@ComponentBase.register_type(VectorStoreBase, "TfidfVectorStore")
class TfidfVectorStore(
    VectorStoreSaveLoadMixin, VectorStoreRetrieveMixin, VectorStoreBase
):
    type: Literal["TfidfVectorStore"] = "TfidfVectorStore"

    _similarity: CosineSimilarity = PrivateAttr(
        default_factory=CosineSimilarity
    )

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._embedder = TfidfEmbedding()
        self.documents = []

    def add_document(self, document: Document) -> None:
        self.documents.append(document)
        # Recalculate TF-IDF matrix for the current set of documents
        self._embedder.fit([doc.content for doc in self.documents])

    def add_documents(self, documents: List[Document]) -> None:
        self.documents.extend(documents)
        # Recalculate TF-IDF matrix for the current set of documents
        self._embedder.fit([doc.content for doc in self.documents])

    @document_keywords
    def get_document(self, doc_id: str) -> Document | None:
        for document in self.documents:
            if document.id == doc_id:
                return document
        return None

    def get_all_documents(self) -> List[Document]:
        return self.documents

    @document_keywords
    def delete_document(self, doc_id: str) -> None:
        self.documents = [doc for doc in self.documents if doc.id != doc_id]
        # Recalculate TF-IDF matrix for the current set of documents
        self._embedder.fit([doc.content for doc in self.documents])

    @document_keywords
    def update_document(self, doc_id: str, updated_document: Document) -> None:
        for i, document in enumerate(self.documents):
            if document.id == doc_id:
                self.documents[i] = updated_document
                break

        # Recalculate TF-IDF matrix for the current set of documents
        self._embedder.fit([doc.content for doc in self.documents])

    def retrieve(self, query: str, top_k: int = 5) -> List[Document]:
        if not self.documents:
            return []
        documents = [query]
        documents.extend([doc.content for doc in self.documents])
        transform_matrix = self._embedder.fit_transform(documents)

        scores = self.similarity_scores(
            self._similarity, transform_matrix[0], transform_matrix[1:]
        )
        top_k_indices = self.top_k_indices(scores, top_k, descending=True)
        return [self.documents[i] for i in top_k_indices]
