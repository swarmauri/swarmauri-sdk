from typing import Literal
import pytest
from swarmauri_base.optimizers import OptimizerBase, DecisionOptimizerBase
from swarmauri_base.ComponentBase import ResourceTypes
from swarmauri_core.optimizers import IDecisionOptimizer


class HighestScore(DecisionOptimizerBase[tuple[int, ...], int]):
    type: Literal["HighestScore"] = "HighestScore"

    def decide(self, request: tuple[int, ...]) -> int:
        return max(request)


@pytest.mark.unit
def test_decision_bridge():
    policy = HighestScore()
    assert isinstance(policy, (OptimizerBase,))
    assert isinstance(policy, IDecisionOptimizer)
    assert policy.resource == ResourceTypes.OPTIMIZER.value
    assert (
        policy.decide((2, 3))
        == policy.optimize(candidates=(2, 3))
        == policy.optimize(request=(2, 3))
        == 3
    )
    assert (
        HighestScore.model_validate_json(policy.model_dump_json()).decide(
            (2, 3)
        )
        == 3
    )
    with pytest.raises(TypeError):
        policy.optimize((1,), request=(2,))
    with pytest.raises(TypeError):
        policy.optimize((1,), ignored=True)
