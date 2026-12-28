from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_domain import DomainGuardrail

policy = DomainGuardrail(allowed_domains=["example.org"])

context = GuardrailContext("tool.execute", input="https://example.org.invalid")
assert not policy.evaluate(context).allowed
