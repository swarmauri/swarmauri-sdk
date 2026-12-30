import pytest
from swarmauri_tests_support.wire import _check_ownership


@pytest.mark.unit
@pytest.mark.parametrize("parent", ["typing.TypedDict", "Wire", "TypedDict"])
def test_misplaced_shape(tmp_path, parent):
    path = tmp_path / "nested" / "record.py"
    path.parent.mkdir()
    path.write_text(
        f"from typing import TypedDict as Wire\nclass Bad({parent}): ...",
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match="Bad"):
        _check_ownership(tmp_path)
