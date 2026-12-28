import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_semanticcontent import SemanticContentGuardrail


def score(context):
    return 0.1 if context.input == "ok" else 0.9


policy = SemanticContentGuardrail(threshold=0.7, scorer=score)


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "SemanticContentGuardrail"
    assert policy.evaluate(GuardrailContext("run", input="ok")).allowed
    assert not policy.evaluate(GuardrailContext("run", input="other")).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_nonfinite_score():
    invalid = SemanticContentGuardrail(
        threshold=0.7, scorer=lambda ctx: float("nan")
    )
    assert not invalid.evaluate(
        GuardrailContext("run", input="ok", metadata={"goal": "x"})
    )
