import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_iteration import IterationGuardrail

pytestmark = pytest.mark.unit


def test_round_trip_and_boundary():
    policy = IterationGuardrail(max_iterations=2)
    restored = IterationGuardrail.model_validate_json(policy.model_dump_json())
    assert restored.resource == "Guardrail"
    assert restored.evaluate(
        GuardrailContext("tool.execute", metadata={"iteration": 2})
    )
    assert not restored.evaluate(
        GuardrailContext("tool.execute", metadata={"iteration": 3})
    )


@pytest.mark.parametrize("step", [True, 0, -1, None, "1"])
def test_bad_step(step):
    assert not IterationGuardrail(max_iterations=1).evaluate(
        GuardrailContext("agent.step", metadata={"iteration": step})
    )
