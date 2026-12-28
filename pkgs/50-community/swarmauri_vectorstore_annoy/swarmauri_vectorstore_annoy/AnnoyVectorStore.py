import os
import re
from pathlib import Path
from typing import List, Literal, Optional, Union

import numpy as np
from annoy import AnnoyIndex
from pydantic import PrivateAttr
from swarmauri_base.vector_stores.VectorStoreBase import (
    VectorStoreBase,
    document_keywords,
)
from swarmauri_base.vector_stores.VectorStoreCloudMixin import (
    VectorStoreCloudMixin,
)
from swarmauri_base.vector_stores.VectorStoreRetrieveMixin import (
    VectorStoreRetrieveMixin,
)
from swarmauri_base.vector_stores.VectorStoreSaveLoadMixin import (
    VectorStoreSaveLoadMixin,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_document_default import Document


_COLLECTION_NAME_PATTERN = re.compile(r"[A-Za-z0-9._-]{1,128}")


@ComponentBase.register_type(VectorStoreBase, "AnnoyVectorStore")
class AnnoyVectorStore(
    VectorStoreRetrieveMixin,
    VectorStoreCloudMixin,
    VectorStoreSaveLoadMixin,
    VectorStoreBase,
):
    """
    A vector store implementation using Annoy as the backend.

    This class provides methods to interact with an Annoy index, including
    adding, retrieving, and searching for documents. Note that Annoy indices
    are immutable after building, so updates and deletes require rebuilding.
    """

    type: Literal["AnnoyVectorStore"] = "AnnoyVectorStore"
    _persistence_root: Path = PrivateAttr(
        default_factory=lambda: Path.cwd().resolve()
    )

    def __init__(self, *, embedder=None, **kwargs):
        """
        Initialize the AnnoyVectorStore.
        Args:
            **kwargs: Additional keyword arguments.
        """

        super().__init__(**kwargs)
        if embedder is None:
            from swarmauri_embedding_doc2vec.Doc2VecEmbedding import (
                Doc2VecEmbedding,
            )

            embedder = Doc2VecEmbedding(vector_size=self.vector_size)
        self._embedder = embedder
        self.client = None
        # Store documents in memory since Annoy only stores vectors
        self._documents = {}
        self._current_index = 0  # Track the next available index
        self._id_to_index = {}  # Map document IDs to Annoy indices
        self._index_to_id = {}  # Map Annoy indices to document IDs

    def _index_path(self) -> str:
        """Return the collection's index path beneath the persistence root."""
        collection_name = self.collection_name
        if (
            not isinstance(collection_name, str)
            or collection_name in {".", ".."}
            or _COLLECTION_NAME_PATTERN.fullmatch(collection_name) is None
        ):
            raise ValueError(
                "collection_name must contain 1-128 ASCII letters, digits, "
                "periods, underscores, or hyphens"
            )

        persistence_root = self._persistence_root.resolve()
        index_path = persistence_root / f"{collection_name}.ann"
        resolved_index_path = index_path.resolve()
        if not resolved_index_path.is_relative_to(persistence_root):
            raise ValueError("Annoy index path escapes the persistence root")
        return str(index_path)

    def delete(self):
        """
        Delete the Annoy index if it exists.
        """
        try:
            index_path = self._index_path()
            if self.client is not None:
                self.client.unload()
                self.client = None
            if os.path.exists(index_path):
                os.remove(index_path)
            self.client = None
            self._documents = {}
            self._current_index = 0
            self._id_to_index = {}
            self._index_to_id = {}
        except Exception as e:
            raise RuntimeError(
                f"Failed to delete index {self.collection_name}: {str(e)}"
            )

    def connect(self, metric: Optional[str] = "angular", n_trees: int = 10):
        """
        Connect to the Annoy index, creating it if it doesn't exist.

        Args:
            metric (Optional[str]): The distance metric to use. Defaults to
            "angular".
            n_trees (int): Number of trees for the Annoy index. More trees =
            better accuracy but larger index.
        """
        try:
            index_path = self._index_path()
            self.client = AnnoyIndex(self.vector_size, metric)
            if os.path.exists(index_path):
                self.client.load(index_path)
        except Exception as e:
            raise RuntimeError(
                (
                    f"Failed to connect to Annoy index {self.collection_name}: "  # noqa: E501
                    f"{str(e)}"
                )
            )

    def disconnect(self):
        """
        Disconnect from the Annoy index.
        """
        try:
            if self.client is not None:
                self.client.unload()
            self.client = None
        except Exception as e:
            raise RuntimeError(f"Error during disconnecting: {str(e)}")

    def _prepare_vector(self, document: Document) -> np.ndarray:
        """
        Prepare a vector for insertion into the Annoy index.

        Args:
            document (Document): The document to prepare.

        Returns:
            np.ndarray: The prepared vector.
        """
        if not document.embedding:
            self._embedder.fit([document.content])
            embedding = self._embedder.transform([document.content])[
                0
            ].to_numpy()
        else:
            embedding = np.array(document.embedding)
        return embedding

    def add_document(
        self, document: Document, namespace: Optional[str] = ""
    ) -> None:
        """
        Add a single document to the Annoy index.
        Note: In Annoy, the index needs to be rebuilt after adding documents.

        Args:
            document (Document): The document to add.
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.
        """
        try:
            vector = self._prepare_vector(document)
            index = self._current_index
            self.client.add_item(index, vector)
            self._documents[document.id] = document
            self._id_to_index[document.id] = index
            self._index_to_id[index] = document.id
            self._current_index += 1
        except Exception as e:
            raise RuntimeError(
                f"Failed to add document {document.id}: {str(e)}"
            )

    def add_documents(
        self,
        documents: List[Document],
        namespace: Optional[str] = "",
        batch_size: int = 200,
    ) -> None:
        """
        Add multiple documents to the Annoy index.
        Note: The index will be built after adding all documents.

        Args:
            documents (List[Document]): The list of documents to add.
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.
            batch_size (int): Not used in Annoy but kept for compatibility.
        """
        try:
            index_path = self._index_path()
            for document in documents:
                self.add_document(document, namespace)
            self.client.build(10)  # Build with default 10 trees
            self.client.save(index_path)
        except Exception as e:
            raise RuntimeError(f"Failed to add documents: {str(e)}")

    @document_keywords
    def get_document(
        self, doc_id: str, namespace: Optional[str] = ""
    ) -> Union[Document, None]:
        """
        Retrieve a single document by its ID.

        Args:
            doc_id (str): The ID of the document to retrieve.
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.

        Returns:
            Union[Document, None]: The retrieved document, or None if not
            found.
        """
        return self._documents.get(doc_id)

    def get_all_documents(
        self, namespace: Optional[str] = ""
    ) -> List[Document]:
        """
        Retrieve all documents.

        Args:
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.

        Returns:
            List[Document]: A list of all documents.
        """
        return list(self._documents.values())

    @document_keywords
    def delete_document(
        self, doc_id: str, namespace: Optional[str] = ""
    ) -> None:
        """
        Delete a single document.
        Note: This requires rebuilding the index.

        Args:
            doc_id (str): The ID of the document to delete.
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.
        """
        try:
            if doc_id in self._documents:
                index_path = self._index_path()
                del self._documents[doc_id]
                index = self._id_to_index[doc_id]
                del self._id_to_index[doc_id]
                del self._index_to_id[index]
                # Rebuild index with remaining documents
                self.client = AnnoyIndex(self.vector_size, "angular")
                for doc_id, doc in self._documents.items():
                    vector = self._prepare_vector(doc)
                    self.client.add_item(self._id_to_index[doc_id], vector)
                self.client.build(10)
                self.client.save(index_path)
        except Exception as e:
            raise RuntimeError(f"Failed to delete document {doc_id}: {str(e)}")

    def clear_documents(self, namespace: Optional[str] = "") -> None:
        """
        Delete all documents.

        Args:
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.
        """
        try:
            self.delete()
            self.connect()
        except Exception as e:
            raise RuntimeError(f"Failed to clear documents: {str(e)}")

    @document_keywords
    def update_document(
        self,
        doc_id: str,
        updated_document: Document,
        namespace: Optional[str] = "",
    ) -> None:
        """
        Update a document.
        Note: This requires rebuilding the index.

        Args:
            doc_id (str): The ID of the document to update.
            document (Document): The updated document.
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.
        """
        try:
            self.delete_document(doc_id, namespace)
            self.add_document(updated_document, namespace)
        except Exception as e:
            raise RuntimeError(f"Failed to update document {doc_id}: {str(e)}")

    def document_count(self, namespace: Optional[str] = "") -> int:
        """
        Get the number of documents in the index.

        Args:
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.

        Returns:
            int: The number of documents in the index.
        """
        return len(self._documents)

    def retrieve(
        self, query: str, top_k: int = 5, namespace: Optional[str] = ""
    ) -> List[Document]:
        """
        Retrieve documents based on a query string.

        Args:
            query (str): The query string to search for.
            top_k (int): The number of results to return. Defaults to 5.
            namespace (Optional[str]): Not used in Annoy but kept for
            compatibility.

        Returns:
            List[Document]: A list of retrieved documents.
        """
        try:
            query_embedding = self._embedder.infer_vector(query).value
            indices, distances = self.client.get_nns_by_vector(
                query_embedding, top_k, include_distances=True
            )
            results = []
            for idx in indices:
                doc_id = self._index_to_id.get(idx)
                if doc_id:
                    results.append(self._documents[doc_id])
            return results
        except Exception as e:
            raise RuntimeError(f"Failed to retrieve documents: {str(e)}")

    def model_dump_json(self, *args, **kwargs) -> str:
        """
        Override the model_dump_json method to ensure proper serialization.
        """
        self.disconnect()
        return super().model_dump_json(*args, **kwargs)
