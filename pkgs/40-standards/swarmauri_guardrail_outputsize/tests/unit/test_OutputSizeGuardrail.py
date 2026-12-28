import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_outputsize import OutputSizeGuardrail

policy = OutputSizeGuardrail(max_bytes=4)


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "OutputSizeGuardrail"
    assert policy.evaluate(GuardrailContext("predict", output="data")).allowed
    assert not policy.evaluate(
        GuardrailContext("predict", output="large")
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_utf8_bytes():
    assert not policy.evaluate(GuardrailContext("test", output="\u20ac\u20ac"))
