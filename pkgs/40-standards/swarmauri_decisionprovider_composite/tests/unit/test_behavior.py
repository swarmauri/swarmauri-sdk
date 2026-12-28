import pytest
from swarmauri_core.decisions import Observation
from swarmauri_decisionprovider_composite import CompositeDecisionProvider
from swarmauri_decisionprovider_rule import RuleDecisionProvider


@pytest.mark.unit
async def test_error_does_not_fall_through():
    def reject(view):
        raise PermissionError("blocked")

    provider = CompositeDecisionProvider(
        providers=(
            RuleDecisionProvider(rules=(reject,)),
            RuleDecisionProvider(),
        )
    )
    with pytest.raises(PermissionError, match="blocked"):
        await provider.decide(Observation("t", "review", (), ()))
