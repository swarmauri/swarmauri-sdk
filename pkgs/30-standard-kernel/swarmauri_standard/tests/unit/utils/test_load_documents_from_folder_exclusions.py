from pathlib import Path

import pytest

from swarmauri_standard.utils.load_documents_from_folder import (
    load_documents_from_folder,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "excluded", ["skip", "outer/skip"], ids=["top", "nested"]
)
def test_excluded_folder_prunes_descendants(
    tmp_path: Path, excluded: str
) -> None:
    """Excluded names prune entire subtrees but leave allowed siblings."""
    paths = (
        f"{excluded}/direct.txt",
        f"{excluded}/deep/hidden.txt",
        "outer/keep/deep/visible.txt",
    )
    for name in paths:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(name, encoding="utf-8")

    docs = load_documents_from_folder(str(tmp_path), exclude_folders=["skip"])

    assert [doc.content for doc in docs] == ["outer/keep/deep/visible.txt"]


def test_unincluded_parent_still_allows_matching_descendant(
    tmp_path: Path,
) -> None:
    """An inclusion filter selects folders rather than pruning other branches."""
    path = tmp_path / "outer" / "keep" / "visible.txt"
    path.parent.mkdir(parents=True)
    path.write_text("visible", encoding="utf-8")

    docs = load_documents_from_folder(
        str(tmp_path), include_folders=["keep"], exclude_folders=["skip"]
    )

    assert [doc.content for doc in docs] == ["visible"]


def test_excluded_start_directory_prunes_entire_walk(tmp_path: Path) -> None:
    """The start folder can itself be explicitly excluded."""
    path = tmp_path / "skip" / "deep" / "hidden.txt"
    path.parent.mkdir(parents=True)
    path.write_text("hidden", encoding="utf-8")

    docs = load_documents_from_folder(
        str(tmp_path / "skip"),
        include_folders=["deep"],
        exclude_folders=["skip"],
    )

    assert docs == []
