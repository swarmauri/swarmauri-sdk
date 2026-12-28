"""Keep old record imports identical to their new owners."""

from importlib import import_module

import pytest
from swarmauri_base.ComponentBase import ComponentBase


@pytest.mark.unit
@pytest.mark.parametrize(
    "domain",
    [
        "certs",
        "crypto",
        "guardrails",
        "key_providers",
        "provenance",
        "signing",
    ],
)
def test_legacy_imports(domain):
    values = import_module("swarmauri_values." + domain)
    for name in values.__all__:
        cls = getattr(values, name)
        old = import_module(
            cls.__module__.replace("swarmauri_values.", "swarmauri_base.")
        )
        assert getattr(old, name) is cls
        assert not issubclass(cls, ComponentBase)
        assert name not in ComponentBase._registry
