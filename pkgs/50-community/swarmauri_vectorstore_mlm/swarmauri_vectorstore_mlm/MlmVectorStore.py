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


@ComponentBase.register_type(VectorStoreBase, "MlmVectorStore")
class MlmVectorStore(
    VectorStoreSaveLoadMixin, VectorStoreRetrieveMixin, VectorStoreBase
):
    type: Literal["MlmVectorStore"] = "MlmVectorStore"

    _similarity: CosineSimilarity = PrivateAttr(
        default_factory=CosineSimilarity
    )

    def __init__(self, *, embedder=None, **kwargs):
        super().__init__(**kwargs)
        if embedder is None:
            from swarmauri_embedding_mlm.MlmEmbedding import MlmEmbedding

            embedder = MlmEmbedding()
        self._embedder = embedder
        self.documents: List[Document] = []

    def add_document(self, document: Document) -> None:
        self.documents.append(document)
        documents_text = [_d.content for _d in self.documents if _d.content]
        embeddings = self._embedder.fit_transform(documents_text)

        embedded_documents = [
            Document(
                id=_d.id,
                content=_d.content,
                metadata=_d.metadata,
                embedding=embeddings[_count],
            )
            for _count, _d in enumerate(self.documents)
            if _d.content
        ]

        self.documents = embedded_documents

    def add_documents(self, documents: List[Document]) -> None:
        self.documents.extend(documents)
        documents_text = [_d.content for _d in self.documents if _d.content]
        embeddings = self._embedder.fit_transform(documents_text)

        embedded_documents = [
            Document(
                id=_d.id,
                content=_d.content,
                metadata=_d.metadata,
                embedding=embeddings[_count],
            )
            for _count, _d in enumerate(self.documents)
            if _d.content
        ]

        self.documents = embedded_documents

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
        self.documents = [_d for _d in self.documents if _d.id != doc_id]

    @document_keywords
    def update_document(self, doc_id: str, updated_document: Document) -> None:
        for index, current in enumerate(self.documents):
            if current.id == doc_id:
                if not updated_document.content:
                    raise ValueError("Cannot embed an empty document")
                documents = self.documents.copy()
                documents[index] = updated_document.model_copy(
                    update={"id": doc_id}
                )
                embeddings = self._embedder.fit_transform(
                    [item.content for item in documents]
                )
                self.documents = [
                    item.model_copy(update={"embedding": embedding})
                    for item, embedding in zip(
                        documents, embeddings, strict=True
                    )
                ]
                return
        raise KeyError(doc_id)

    def retrieve(self, query: str, top_k: int = 5) -> List[Document]:
        query_vector = self._embedder.infer_vector(query)
        candidates = [doc for doc in self.documents if doc.content]
        document_vectors = [doc.embedding for doc in candidates]
        scores = self.similarity_scores(
            self._similarity, query_vector, document_vectors
        )
        top_k_indices = self.top_k_indices(scores, top_k, descending=True)

        return [candidates[i] for i in top_k_indices]
