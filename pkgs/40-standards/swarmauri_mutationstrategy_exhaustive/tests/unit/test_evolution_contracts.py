"""Collect shared contracts against this package installation."""

import pytest
from swarmauri_tests_support.tests.evolution.matrix import (
    test_design,
)
from swarmauri_tests_support.tests.evolution.variation import (
    test_fanout,
)

pytestmark = pytest.mark.i9n

__all__ = [
    "test_design",
    "test_fanout",
]
