from importlib.metadata import distribution
import pytest
from swarmauri_reflection import get_class_hash


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_reflection")
    assert package.version == "0.1.0"
    assert callable(get_class_hash)
    assert not package.entry_points
