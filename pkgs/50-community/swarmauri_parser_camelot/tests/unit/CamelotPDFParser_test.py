from importlib.metadata import distribution
from pathlib import Path

import pytest
from reportlab.pdfgen.canvas import Canvas

from swarmauri_document_default import Document
from swarmauri_parser_camelot import CamelotPDFParser


@pytest.mark.unit
def test_registration_and_serialization() -> None:
    entries = distribution("swarmauri_parser_camelot").entry_points
    (entry,) = entries.select(
        group="swarmauri.parsers", name="CamelotPDFParser"
    )
    assert entry.load() is CamelotPDFParser
    parser = CamelotPDFParser()
    assert parser.resource == "Parser"
    assert parser.type == "CamelotPDFParser"
    restored = CamelotPDFParser.model_validate_json(parser.model_dump_json())
    assert restored.id == parser.id


@pytest.mark.unit
def test_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        CamelotPDFParser().parse(tmp_path / "missing.pdf")


@pytest.mark.i9n
@pytest.mark.parametrize("as_bytes", [False, True])
def test_tables_across_pages(tmp_path: Path, as_bytes: bool) -> None:
    path = tmp_path / "order.pdf"
    pdf = Canvas(str(path), pagesize=(360, 360))
    for page in [[("Pen", "12"), ("Pad", "3")], [("Book", "34")]]:
        for offset, (item, count) in enumerate(page):
            y = 220 - 150 * offset
            pdf.grid([40, 180, 320], [y, y + 40, y + 80])
            pdf.drawString(50, y + 55, "Item")
            pdf.drawString(190, y + 55, "Quantity")
            pdf.drawString(50, y + 15, item)
            pdf.drawString(190, y + 15, count)
        pdf.showPage()
    pdf.save()

    documents = CamelotPDFParser().parse(
        path.read_bytes() if as_bytes else str(path)
    )

    assert all(isinstance(doc, Document) for doc in documents)
    assert [doc.content.split() for doc in documents] == [
        ["Item", "Quantity", "Pen", "12"],
        ["Item", "Quantity", "Pad", "3"],
        ["Item", "Quantity", "Book", "34"],
    ]
    assert [doc.metadata for doc in documents] == [
        {"table_number": 0, "page_number": 1},
        {"table_number": 1, "page_number": 1},
        {"table_number": 2, "page_number": 2},
    ]


@pytest.mark.i9n
def test_pdf_bytes_without_tables(tmp_path: Path) -> None:
    path = tmp_path / "note.pdf"
    pdf = Canvas(str(path), pagesize=(360, 360))
    pdf.drawString(40, 220, "There is no table here.")
    pdf.save()

    assert CamelotPDFParser().parse(path.read_bytes()) == []
