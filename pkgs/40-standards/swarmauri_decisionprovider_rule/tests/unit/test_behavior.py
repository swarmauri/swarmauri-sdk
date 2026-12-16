import pytest
from swarmauri_core.decisions import Decision, Observation
from swarmauri_decisionprovider_rule import RuleDecisionProvider


@pytest.mark.unit
async def test_order_and_abstention():
    view = Observation(
        "t", "review", (), (Decision("start", "a"), Decision("advance", "b"))
    )
    assert await RuleDecisionProvider().decide(view) == Decision(
        "advance", "b"
    )
    assert await RuleDecisionProvider(fallback=False).decide(view) is None
    rules = (
        lambda v: None,
        lambda v: Decision("pause"),
        lambda v: Decision("stop"),
    )
    assert await RuleDecisionProvider(rules=rules).decide(view) == Decision(
        "pause"
    )
