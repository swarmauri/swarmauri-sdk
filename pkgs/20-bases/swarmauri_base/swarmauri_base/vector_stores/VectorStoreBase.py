import json
from functools import wraps
from abc import abstractmethod
from typing import Literal

from pydantic import Field, PrivateAttr
from swarmauri_core.documents.IDocument import IDocument
from swarmauri_core.vector_stores.IVectorStore import IVectorStore

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


def document_keywords(method):
    """Preserve historical vector store keyword names during migration."""

    @wraps(method)
    def call(self, *args, **kwargs):
        aliases = {"id": "doc_id"}
        if method.__name__ == "update_document":
            aliases.update(
                document="updated_document", new_document="updated_document"
            )
        for old, current in aliases.items():
            if old in kwargs:
                if current in kwargs:
                    raise TypeError(f"Supply only one of {old} and {current}")
                kwargs[current] = kwargs.pop(old)
        return method(self, *args, **kwargs)

    return call


@ComponentBase.register_model()
class VectorStoreBase(IVectorStore, ComponentBase):
    """
    Abstract base class for document stores, implementing the IVectorStore
    interface.

    This class provides a standard API for adding, updating, getting, and
    deleting documents in a vector store.
    The specifics of storing (e.g., in a database, in-memory, or file system)
    are to be implemented by concrete subclasses.
    """

    documents: list[IDocument] = []
    _embedder = PrivateAttr()
    resource: str | None = Field(default=ResourceTypes.VECTOR_STORE.value)
    type: Literal["VectorStoreBase"] = "VectorStoreBase"

    @property
    def embedder(self):
        return self._embedder

    @abstractmethod
    def add_document(self, document: IDocument) -> None:
        """
        Add a single document to the document store.

        Parameters:
        - document (IDocument): The document to be added to the store.
        """

    @abstractmethod
    def add_documents(self, documents: list[IDocument]) -> None:
        """
        Add multiple documents to the document store in a batch operation.

        Parameters:
        - documents (List[IDocument]): A list of documents to be added to the
          store.
        """

    @abstractmethod
    def get_document(self, doc_id: str) -> IDocument | None:
        """
        Retrieve a single document by its identifier.

        Parameters:
        - doc_id (str): The unique identifier of the document to retrieve.

        Returns:
        - Optional[IDocument]: The requested document if found; otherwise,
          None.
        """

    @abstractmethod
    def get_all_documents(self) -> list[IDocument]:
        """
        Retrieve all documents stored in the document store.

        Returns:
        - List[IDocument]: A list of all documents in the store.
        """

    @abstractmethod
    def update_document(
        self, doc_id: str, updated_document: IDocument
    ) -> None:
        """
        Update a document in the document store.

        Parameters:
        - doc_id (str): The unique identifier of the document to update.
        - updated_document (IDocument): The updated document instance.
        """

    @abstractmethod
    def delete_document(self, doc_id: str) -> None:
        """
        Delete a document from the document store by its identifier.

        Parameters:
        - doc_id (str): The unique identifier of the document to delete.
        """

    def clear_documents(self) -> None:
        """
        Deletes all documents from the vector store

        """
        self.documents = []

    def document_count(self):
        return len(self.documents)

    def document_dumps(self) -> str:
        """
        Placeholder
        """
        return json.dumps([each.to_dict() for each in self.documents])

    def document_dump(self, file_path: str) -> None:
        """
        Placeholder
        """
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(
                [each.to_dict() for each in self.documents],
                f,
                ensure_ascii=False,
                indent=4,
            )

    def document_loads(self, json_data: str) -> None:
        """
        Placeholder
        """
        self.documents = [
            globals()[each["type"]].from_dict(each)
            for each in json.loads(json_data)
        ]

    def document_load(self, file_path: str) -> None:
        """
        Placeholder
        """
        with open(file_path, "r", encoding="utf-8"):
            self.documents = [
                globals()[each["type"]].from_dict(each)
                for each in json.load(file_path)
            ]
