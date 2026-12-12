import json as _json
from os import PathLike

from swarmauri_standard.documents.Document import Document


def load_documents_from_json_file(
    json_file_path: str | bytes | PathLike[str] | PathLike[bytes] | int,
) -> list[Document]:
    """Load documents with nonempty content from a JSON file."""
    with open(json_file_path, "r") as f:
        data = _json.load(f)

    documents = [
        Document(
            id=str(_),
            content=doc["content"],
            metadata={"document_name": doc["document_name"]},
        )
        for _, doc in enumerate(data)
        if doc["content"]
    ]

    return documents


def load_documents_from_json(json: str | bytes | bytearray) -> list[Document]:
    """Load documents with nonempty content from serialized JSON."""
    data = _json.loads(json)
    documents = [
        Document(
            id=str(_),
            content=doc["content"],
            metadata={"document_name": doc["document_name"]},
        )
        for _, doc in enumerate(data)
        if doc["content"]
    ]
    return documents
