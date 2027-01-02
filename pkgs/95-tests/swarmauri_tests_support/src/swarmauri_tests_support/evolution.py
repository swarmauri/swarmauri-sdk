"""Opt in to assertion introspection for the shared evolution suites."""

import pytest

pytest.register_assert_rewrite("swarmauri_tests_support.tests.evolution")
