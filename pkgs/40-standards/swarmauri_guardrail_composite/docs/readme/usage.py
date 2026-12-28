from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_composite import CompositeGuardrail
from swarmauri_guardrail_default import Guardrail

policy = CompositeGuardrail(
    guardrails=[
        Guardrail(allowed_operations=["read", "write"]),
        Guardrail(allowed_operations=["read"]),
    ]
)
decision = policy.evaluate(GuardrailContext("write"))
assert not decision.allowed
assert decision.metadata["index"] == 1
