from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_sideeffect import SideEffectGuardrail

policy = SideEffectGuardrail(allowed_effects=["read"])

context = GuardrailContext("run", metadata={"side_effect": "write"})
assert not policy.evaluate(context).allowed
