from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_delegation import DelegationGuardrail

policy = DelegationGuardrail(allowed_delegates=["reviewer"])

context = GuardrailContext("run", metadata={"delegate": "admin"})
assert not policy.evaluate(context).allowed
