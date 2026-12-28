import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_dataclassification import DataClassificationGuardrail

policy = DataClassificationGuardrail(allowed_classes=["public"])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "DataClassificationGuardrail"
    assert policy.evaluate(
        GuardrailContext("run", metadata={"classification": "public"})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("run", metadata={"classification": "restricted"})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
