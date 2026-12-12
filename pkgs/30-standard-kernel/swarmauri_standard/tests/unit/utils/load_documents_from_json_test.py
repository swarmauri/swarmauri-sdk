import json
import os
import tempfile

import pytest

from swarmauri_standard.documents.Document import Document
from swarmauri_standard.utils.load_documents_from_json import (
    load_documents_from_json,
    load_documents_from_json_file,
)


pytestmark = pytest.mark.unit


def test_load_documents_from_json_file():
    test_data = [
        {"content": "Document 1 content", "document_name": "doc1.txt"},
        {"content": "Document 2 content", "document_name": "doc2.txt"},
        {
            "content": "",
            "document_name": "empty.txt",
        },  # This should be skipped
    ]

    with tempfile.NamedTemporaryFile(mode="w", delete=False) as temp_file:
        json.dump(test_data, temp_file)
        temp_file_path = temp_file.name

    try:
        documents = load_documents_from_json_file(temp_file_path)

        assert len(documents) == 2  # The empty document should be skipped
        assert all(isinstance(doc, Document) for doc in documents)
        assert documents[0].id == "0"
        assert documents[0].content == "Document 1 content"
        assert documents[0].metadata == {"document_name": "doc1.txt"}
        assert documents[1].id == "1"
        assert documents[1].content == "Document 2 content"
        assert documents[1].metadata == {"document_name": "doc2.txt"}
    finally:
        os.unlink(temp_file_path)


def test_load_documents_from_json_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_documents_from_json_file("non_existent_file.json")


def test_load_documents_from_json_matches_file_loader(tmp_path):
    payload = json.dumps(
        [
            {"content": "", "document_name": "empty.txt"},
            {"content": "Document content", "document_name": "document.txt"},
        ]
    )
    json_file = tmp_path / "documents.json"
    json_file.write_text(payload, encoding="utf-8")

    documents = load_documents_from_json(json=payload)
    from_file = load_documents_from_json_file(json_file)

    assert [document.model_dump() for document in documents] == [
        document.model_dump() for document in from_file
    ]
    assert len(documents) == 1
    assert documents[0].id == "1"
    assert documents[0].metadata == {"document_name": "document.txt"}


def test_load_documents_from_empty_json_array():
    assert load_documents_from_json("[]") == []


def test_load_documents_from_invalid_json():
    with pytest.raises(json.JSONDecodeError):
        load_documents_from_json("{")
