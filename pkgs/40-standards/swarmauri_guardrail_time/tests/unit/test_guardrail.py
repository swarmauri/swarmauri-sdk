import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_time import TimeGuardrail

pytestmark = pytest.mark.unit


def test_round_trip_and_boundary():
    policy = TimeGuardrail(max_seconds=5)
    restored = TimeGuardrail.model_validate_json(policy.model_dump_json())
    assert restored.resource == "Guardrail"
    assert restored.evaluate(
        GuardrailContext("tool.execute", metadata={"elapsed_seconds": 4})
    )
    assert not restored.evaluate(
        GuardrailContext("tool.execute", metadata={"elapsed_seconds": 5})
    )


@pytest.mark.parametrize(
    "elapsed", [True, -1, float("nan"), float("inf"), None]
)
def test_invalid_elapsed(elapsed):
    assert not TimeGuardrail(max_seconds=1).evaluate(
        GuardrailContext("agent.step", metadata={"elapsed_seconds": elapsed})
    )
