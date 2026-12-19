import inspect
from typing import get_type_hints
import pytest
from swarmauri_core.measurements import contracts


@pytest.mark.unit
def test_named_contracts_are_fully_annotated():
    types = [
        c
        for n, c in vars(contracts).items()
        if n.startswith("I")
        and n.endswith("Measurement")
        and c.__module__ == contracts.__name__
    ]
    assert len(types) == 35
    for c in types:
        assert inspect.isabstract(c)
        assert get_type_hints(c.evaluate).keys() == (
            inspect.signature(c.evaluate).parameters.keys() - {"self"}
        ) | {"return"}
