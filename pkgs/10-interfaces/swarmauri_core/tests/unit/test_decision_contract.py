import inspect
import pytest
from swarmauri_core.optimizers import IOptimizer, IDecisionOptimizer


@pytest.mark.unit
def test_legacy_contract_remains_independent():
    assert tuple(inspect.signature(IOptimizer.optimize).parameters) == (
        "self",
        "candidates",
        "constraints",
    )
    assert IOptimizer.__abstractmethods__ == {"optimize"}
    assert IDecisionOptimizer.__abstractmethods__ == {"decide"}
    assert not issubclass(IOptimizer, IDecisionOptimizer)
