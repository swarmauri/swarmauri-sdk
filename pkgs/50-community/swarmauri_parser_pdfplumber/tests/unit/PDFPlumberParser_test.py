from collections.abc import Callable
from importlib.metadata import distribution
from pathlib import Path

import pytest
from pdfplumber.utils.exceptions import PdfminerException
from reportlab.pdfgen.canvas import Canvas

from swarmauri_document_default import Document
from swarmauri_parser_pdfplumber import PDFPlumberParser, __version__


@pytest.mark.unit
def test_registration_and_serialization() -> None:
    package = distribution("swarmauri_parser_pdfplumber")
    assert __version__ == package.version
    (entry,) = package.entry_points.select(
        group="swarmauri.parsers", name="PDFPlumberParser"
    )
    assert entry.load() is PDFPlumberParser
    parser = PDFPlumberParser()
    assert parser.resource == "Parser"
    assert parser.type == "PDFPlumberParser"
    restored = PDFPlumberParser.model_validate_json(parser.model_dump_json())
    assert restored.id == parser.id


@pytest.mark.unit
def test_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        PDFPlumberParser().parse(tmp_path / "missing.pdf")


@pytest.mark.unit
def test_unsupported_input() -> None:
    with pytest.raises(TypeError):
        PDFPlumberParser().parse(42)


@pytest.mark.unit
def test_invalid_pdf() -> None:
    with pytest.raises(PdfminerException):
        PDFPlumberParser().parse(b"not a PDF")


@pytest.mark.unit
@pytest.mark.parametrize("load", [str, Path, Path.read_bytes])
def test_one_document_per_page(
    tmp_path: Path, load: Callable[[Path], str | Path | bytes]
) -> None:
    path = tmp_path / "report.pdf"
    pdf = Canvas(str(path), pagesize=(360, 360))
    pdf.drawString(40, 300, "Opening balance")
    pdf.drawString(40, 280, "Closing balance")
    pdf.showPage()
    pdf.rect(40, 40, 280, 280)
    pdf.showPage()
    pdf.drawString(40, 300, "Appendix")
    pdf.save()

    documents = PDFPlumberParser().parse(load(path))

    assert all(isinstance(doc, Document) for doc in documents)
    assert [doc.content for doc in documents] == [
        "Opening balance\nClosing balance",
        "",
        "Appendix",
    ]
    assert [doc.metadata for doc in documents] == [
        {"page_number": 1},
        {"page_number": 2},
        {"page_number": 3},
    ]


@pytest.mark.unit
def test_text_follows_page_position(tmp_path: Path) -> None:
    path = tmp_path / "letter.pdf"
    pdf = Canvas(str(path), pagesize=(360, 360))
    pdf.drawString(40, 40, "Footer")
    pdf.drawString(200, 300, "2026")
    pdf.drawString(40, 300, "Invoice")
    pdf.save()

    (document,) = PDFPlumberParser().parse(path)

    assert document.content == "Invoice 2026\nFooter"
