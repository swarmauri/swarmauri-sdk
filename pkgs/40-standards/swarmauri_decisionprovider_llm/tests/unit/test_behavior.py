import pytest
from swarmauri_decisionrecords_default import Decision, DecisionObservation
from swarmauri_decisionprovider_llm import LLMDecisionProvider


@pytest.mark.unit
@pytest.mark.parametrize(
    "raw",
    [
        '{"action":"advance","target":"other"}',
        '{"action":"approve"}',
        '{"action":"clarify"}',
        '{"action":"wait","actor":"root"}',
        "bad",
    ],
)
async def test_reject_unavailable_transitions(raw):
    async def complete(prompt):
        return raw

    with pytest.raises((ValueError, PermissionError)):
        await LLMDecisionProvider(complete=complete).decide(
            DecisionObservation("t", "brief", (), (Decision("wait"),))
        )
