from typing import List, Union, Literal

from pydantic import PrivateAttr
from swarmauri_document_default import Document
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
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_similarity_cosine import CosineSimilarity


@ComponentBase.register_type(VectorStoreBase, "Doc2VecVectorStore")
class Doc2VecVectorStore(
    VectorStoreSaveLoadMixin, VectorStoreRetrieveMixin, VectorStoreBase
):
    type: Literal["Doc2VecVectorStore"] = "Doc2VecVectorStore"

    _similarity: CosineSimilarity = PrivateAttr(
        default_factory=CosineSimilarity
    )

    def __init__(self, *, embedder=None, **kwargs):
        super().__init__(**kwargs)
        if embedder is None:
            from swarmauri_embedding_doc2vec.Doc2VecEmbedding import (
                Doc2VecEmbedding,
            )

            embedder = Doc2VecEmbedding()
        self._embedder = embedder

    def add_document(self, document: Document) -> None:
        self._embedder.fit([document.content])
        self.documents.append(document)

    def add_documents(self, documents: List[Document]) -> None:
        self.documents.extend(documents)
        self._embedder.fit([doc.content for doc in documents])

    def retrieve(self, query: str, top_k: int = 5) -> List[Document]:
        query_vector = self._embedder.infer_vector(query)

        # If the query vector is all-zero, return an empty list
        if all(v == 0.0 for v in query_vector.value):
            print("Query contains only OOV words.")
            return []

        # Transform the stored documents into vectors
        document_vectors = self._embedder.transform(
            [doc.content for doc in self.documents]
        )

        # Rank documents by descending cosine similarity.
        scores = self.similarity_scores(
            self._similarity, query_vector, document_vectors
        )
        top_k_indices = self.top_k_indices(scores, top_k, descending=True)

        return [self.documents[i] for i in top_k_indices]

    @document_keywords
    def get_document(self, doc_id: str) -> Union[Document, None]:
        for document in self.documents:
            if document.id == doc_id:
                return document
        return None

    def get_all_documents(self) -> List[Document]:
        return self.documents

    @document_keywords
    def delete_document(self, doc_id: str) -> None:
        self.documents = [doc for doc in self.documents if doc.id != doc_id]
        self._embedder.fit([doc.content for doc in self.documents])

    @document_keywords
    def update_document(self, doc_id: str, updated_document: Document) -> None:
        for i, document in enumerate(self.documents):
            if document.id == doc_id:
                self.documents[i] = updated_document
                break
        self._embedder.fit([doc.content for doc in self.documents])
