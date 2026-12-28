"""Check ownership, registration and domain-only reconstruction."""

from importlib.metadata import distribution

import pytest
from swarmauri_core import pop as contracts

from swarmauri_base.pop import CnfBinding, HttpParts, PoPVerifyPolicy
from swarmauri_base.pop.enums import BindType

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "HttpParts",
            "swarmauri.http_parts",
            HttpParts("GET", "https://example.org", {}),
        ),
        (
            "CnfBinding",
            "swarmauri.cnf_bindings",
            CnfBinding(BindType.JKT, "example"),
        ),
        (
            "PoPVerifyPolicy",
            "swarmauri.pop_verify_policies",
            PoPVerifyPolicy(),
        ),
    ],
)
def test_record(name, group, item):
    contract = getattr(contracts, "I" + name)
    assert isinstance(item, contract)
    assert not distribution("swarmauri-base").entry_points.select(group=group)
    assert type(item)(**item.to_payload()) == item == item.revised()
