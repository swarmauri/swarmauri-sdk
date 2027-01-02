"""Collect shared contracts against this package installation."""

import pytest
from swarmauri_tests_support.tests.evolution.selection import (
    test_swap,
)

pytestmark = pytest.mark.i9n

__all__ = [
    "test_swap",
]
