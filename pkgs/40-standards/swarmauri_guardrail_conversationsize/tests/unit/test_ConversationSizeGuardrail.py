import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_conversationsize import ConversationSizeGuardrail

policy = ConversationSizeGuardrail(max_messages=1)


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "ConversationSizeGuardrail"
    assert policy.evaluate(
        GuardrailContext("agent.step", input=["hello"])
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("agent.step", input=["hello", "reply"])
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
