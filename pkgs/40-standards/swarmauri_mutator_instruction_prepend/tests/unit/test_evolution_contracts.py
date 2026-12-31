"""Collect shared contracts against this package installation."""

import pytest
from swarmauri_tests_support.tests.evolution.legacy_separation import (
    test_legacy_classes_are_not_decision_policies,
    test_independent_generation_and_pruning,
    test_selection_and_archive_preserve_non_string_ids,
)
from swarmauri_tests_support.tests.evolution.matrix import (
    test_design,
)

pytestmark = pytest.mark.i9n

__all__ = [
    "test_legacy_classes_are_not_decision_policies",
    "test_independent_generation_and_pruning",
    "test_selection_and_archive_preserve_non_string_ids",
    "test_design",
]
