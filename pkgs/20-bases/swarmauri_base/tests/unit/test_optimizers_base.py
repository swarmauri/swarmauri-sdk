import pytest
from swarmauri_base.optimizers import OptimizerBase
from swarmauri_core.optimizers import IOptimizer


@pytest.mark.unit
def test_resource():
    assert issubclass(OptimizerBase, IOptimizer)
    assert OptimizerBase.model_fields["resource"].default == "Optimizer"
