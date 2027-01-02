"""Run the shared declaration check in this package's isolated suite."""

import pytest
import swarmauri_values

pytest_plugins = ("swarmauri_tests_support.wire",)


@pytest.mark.unit
def test_wire_declarations_stay_in_specs(assert_specs_ownership):
    assert_specs_ownership(swarmauri_values)
