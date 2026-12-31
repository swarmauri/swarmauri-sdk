"""Collect shared contracts against this package installation."""

import pytest
from swarmauri_tests_support.tests.evolution.matrix import (
    test_design,
)
from swarmauri_tests_support.tests.evolution.optimizers import (
    test_swap,
    test_front,
)

pytestmark = pytest.mark.i9n

__all__ = [
    "test_design",
    "test_swap",
    "test_front",
]
