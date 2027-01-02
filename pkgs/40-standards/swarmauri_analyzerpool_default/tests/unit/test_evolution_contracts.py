"""Collect shared contracts against this package installation."""

import pytest
from swarmauri_tests_support.tests.evolution.variants import (
    test_recombination,
    test_ordered_analyses,
)

pytestmark = pytest.mark.i9n

__all__ = [
    "test_recombination",
    "test_ordered_analyses",
]
