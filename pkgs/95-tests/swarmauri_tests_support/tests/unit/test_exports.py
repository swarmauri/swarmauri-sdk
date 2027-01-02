from importlib.metadata import distribution
import pytest
from swarmauri_tests_support import timeout


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_tests_support")
    assert package.version == "0.1.0"
    assert callable(timeout)
    assert not package.entry_points
