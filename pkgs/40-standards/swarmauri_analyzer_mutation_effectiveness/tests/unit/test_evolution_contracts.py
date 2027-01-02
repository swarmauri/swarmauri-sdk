"""Collect shared contracts against this package installation."""

import pytest
from swarmauri_tests_support.tests.evolution.analysis import (
    test_analyze,
)
from swarmauri_tests_support.tests.evolution.matrix import (
    test_design,
)

pytestmark = pytest.mark.i9n

__all__ = [
    "test_analyze",
    "test_design",
]
