import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_domain import DomainGuardrail

policy = DomainGuardrail(allowed_domains=["example.org"])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "DomainGuardrail"
    assert policy.evaluate(
        GuardrailContext(
            "tool.execute", input={"url": "https://example.org/path"}
        )
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("tool.execute", input="https://example.org.invalid")
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_exact_and_subdomain():
    ctx = GuardrailContext("tool.execute", input="https://sub.example.org")
    assert not policy.evaluate(ctx).allowed
    children = DomainGuardrail(
        allowed_domains=["example.org"], include_subdomains=True
    )
    assert children.evaluate(ctx)
    assert not children.evaluate(
        GuardrailContext("read", input="https://notexample.org")
    )
