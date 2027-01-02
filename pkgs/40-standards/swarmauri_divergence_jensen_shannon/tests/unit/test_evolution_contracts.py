"""Collect shared contracts against this package installation."""

import pytest
from swarmauri_tests_support.tests.evolution.evidence import (
    test_structured,
    test_distance,
    test_unknown_evidence_is_ineligible,
)

pytestmark = pytest.mark.i9n

__all__ = [
    "test_structured",
    "test_distance",
    "test_unknown_evidence_is_ineligible",
]
