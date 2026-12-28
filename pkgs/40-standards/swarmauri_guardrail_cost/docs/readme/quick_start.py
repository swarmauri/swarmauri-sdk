from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_cost import CostGuardrail

policy = CostGuardrail(budget="10.00", currency="USD")
context = GuardrailContext(
    "predict", metadata={"currency": "USD", "estimated_cost": "2.50"}
)
assert policy.evaluate(context).allowed
