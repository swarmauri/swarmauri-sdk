import pytest

from swarmauri_core import billing


@pytest.mark.unit
def test_capability_identifiers_are_plain_strings():
    assert {
        "products_prices",
        "online_payments",
        "refunds",
    } <= billing.ALL_CAPABILITIES
    assert all(type(value) is str for value in billing.ALL_CAPABILITIES)
    assert not hasattr(billing, "Capability")
    assert not hasattr(billing, "Operation")
