import pytest
from swarmauri_decisionrecords_default import DecisionObservation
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
        await provider.decide(DecisionObservation("t", "review", (), ()))
