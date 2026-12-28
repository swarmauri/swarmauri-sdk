from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_default import Guardrail

policy = Guardrail(allowed_operations=["read"])
decision = policy.evaluate(GuardrailContext("write"))
assert not decision.allowed
assert decision.reason == "Operation not allowed"
