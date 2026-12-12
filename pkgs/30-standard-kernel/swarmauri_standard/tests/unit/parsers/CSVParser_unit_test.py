import pytest

from swarmauri_standard.documents.Document import Document
from swarmauri_standard.parsers.CSVParser import CSVParser


@pytest.mark.unit
def test_csv_id_is_document_id() -> None:
    (document,) = CSVParser().parse("id,content\n001,hello")
    assert isinstance(document, Document)
    assert document.id == "001"
    assert document.metadata == {"id": "001", "content": "hello"}


@pytest.mark.unit
def test_csv_preserves_rows_and_quoted_fields() -> None:
    first, second = CSVParser().parse(
        'id,content,lang\n1,"Hello, world",en\n2,"Café\nau lait",fr\n'
    )
    assert isinstance(first, Document) and isinstance(second, Document)
    assert first.content == "Hello, world"
    assert first.metadata == {
        "id": "1",
        "content": "Hello, world",
        "lang": "en",
    }
    assert second.content == "Café\nau lait"
    assert second.metadata == {
        "id": "2",
        "content": "Café\nau lait",
        "lang": "fr",
    }


@pytest.mark.unit
def test_csv_without_id_uses_generated_ids() -> None:
    first, second = CSVParser().parse("content\nhello\nhello\n")
    assert isinstance(first, Document) and isinstance(second, Document)
    assert first.id and second.id and first.id != second.id
    assert first.metadata == second.metadata == {"content": "hello"}


@pytest.mark.unit
@pytest.mark.parametrize("data", ["", "id,content\n"])
def test_csv_without_rows(data: str) -> None:
    assert CSVParser().parse(data) == []


@pytest.mark.unit
def test_csv_rejects_non_string_input() -> None:
    with pytest.raises(ValueError, match="valid CSV string"):
        CSVParser().parse(b"id,content\n1,hello")


@pytest.mark.unit
def test_empty_and_omitted_ids_preserve_original_metadata() -> None:
    empty, omitted, supplied = CSVParser().parse(
        "content,id\nfirst,\nsecond\nthird,abc-123\n"
    )
    assert empty.id and omitted.id and empty.id != omitted.id
    assert supplied.id == "abc-123"
    assert empty.metadata == {"content": "first", "id": ""}
    assert omitted.metadata == {"content": "second", "id": None}
    assert supplied.metadata == {"content": "third", "id": "abc-123"}
