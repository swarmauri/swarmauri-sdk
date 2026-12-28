from pathlib import Path

from swarmauri_parser_camelot import CamelotPDFParser


def print_tables(path: Path) -> None:
    """Print each table with its original page and table number."""
    for document in CamelotPDFParser().parse(path):
        print("Page", document.metadata["page_number"])
        print("Table", document.metadata["table_number"])
        print(document.content)


# To inspect a local file, call print_tables(Path("order.pdf")).
