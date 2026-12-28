from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_domain import DomainGuardrail

policy = DomainGuardrail(allowed_domains=["example.org"])

context = GuardrailContext(
    "tool.execute", input={"url": "https://example.org/path"}
)
assert policy.evaluate(context).allowed
