from pathlib import Path

import pytest

from swarmauri_document_default.load_documents_from_folder import (
    load_documents_from_folder,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("include", "exclude", "expected"),
    [
        (None, None, {"note.txt", "notes.md", "debug.log"}),
        (["txt"], None, {"note.txt"}),
        (None, ["log"], {"note.txt", "notes.md"}),
        (["txt"], ["log"], {"note.txt"}),
        (["txt"], ["txt"], set()),
        (["txt", "md"], ["md", "log"], {"note.txt"}),
        ([], ["log"], {"note.txt", "notes.md"}),
        (["md"], [], {"notes.md"}),
        ([], [], {"note.txt", "notes.md", "debug.log"}),
    ],
    ids=[
        "no-filters",
        "include-only",
        "exclude-only",
        "include-and-exclude",
        "exclusion-wins",
        "partial-overlap",
        "empty-include",
        "empty-exclude",
        "empty-filters",
    ],
)
def test_load_documents_from_folder_extension_filters(
    tmp_path: Path,
    include: list[str] | None,
    exclude: list[str] | None,
    expected: set[str],
) -> None:
    for name in ("note.txt", "notes.md", "debug.log"):
        (tmp_path / name).write_text(name, encoding="utf-8")

    documents = load_documents_from_folder(
        str(tmp_path),
        include_extensions=include,
        exclude_extensions=exclude,
    )

    assert {document.content for document in documents} == expected
