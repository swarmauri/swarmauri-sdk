from pathlib import Path

from swarmauri_parser_pdfplumber import PDFPlumberParser


def print_pages(path: Path) -> None:
    """Print the text of each page and report pages without any."""
    for document in PDFPlumberParser().parse(path):
        print("Page", document.metadata["page_number"])
        print(document.content or "No selectable text")


# To inspect a local file, call print_pages(Path("report.pdf")).
