from operator import add, mul

import pytest

from swarmauri_chain_callable import CallableChain


@pytest.mark.unit
def test_composition_forwards_previous_result():
    first = CallableChain()
    first.add_callable(add, [2, 3])
    second = CallableChain()
    second.add_callable(mul, [4])
    assert (first | second)() == 20
    assert first() == 5
