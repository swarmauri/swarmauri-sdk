import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_delegation import DelegationGuardrail

policy = DelegationGuardrail(allowed_delegates=["reviewer"])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "DelegationGuardrail"
    assert policy.evaluate(
        GuardrailContext("run", metadata={"delegate": "reviewer"})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("run", metadata={"delegate": "admin"})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
