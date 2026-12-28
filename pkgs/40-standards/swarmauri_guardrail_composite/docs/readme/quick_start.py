from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_composite import CompositeGuardrail
from swarmauri_guardrail_default import Guardrail

policy = CompositeGuardrail(
    guardrails=[
        Guardrail(allowed_operations=["read", "write"]),
        Guardrail(allowed_operations=["read"]),
    ]
)
assert policy.evaluate(GuardrailContext("read")).allowed
