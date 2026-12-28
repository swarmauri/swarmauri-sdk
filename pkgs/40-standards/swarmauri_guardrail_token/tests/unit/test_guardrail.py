import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_token import TokenGuardrail

pytestmark = pytest.mark.unit


def test_round_trip_and_boundary():
    policy = TokenGuardrail(max_tokens=10)
    restored = TokenGuardrail.model_validate_json(policy.model_dump_json())
    assert restored.resource == "Guardrail"
    assert restored.evaluate(
        GuardrailContext(
            "tool.execute", metadata={"input_tokens": 6, "output_tokens": 4}
        )
    )
    assert not restored.evaluate(
        GuardrailContext(
            "tool.execute", metadata={"input_tokens": 6, "output_tokens": 5}
        )
    )


@pytest.mark.parametrize(
    "data",
    [
        {},
        {"input_tokens": -1, "output_tokens": 1},
        {"input_tokens": True, "output_tokens": 1},
        {"input_tokens": 4, "output_tokens": 3, "previous_tokens": 4},
        {"input_tokens": 6, "output_tokens": 0},
        {"input_tokens": 1, "output_tokens": 5},
    ],
)
def test_reject_bad_counts(data):
    policy = TokenGuardrail(
        max_tokens=10, max_input_tokens=5, max_output_tokens=4
    )
    assert not policy.evaluate(GuardrailContext("predict", metadata=data))
