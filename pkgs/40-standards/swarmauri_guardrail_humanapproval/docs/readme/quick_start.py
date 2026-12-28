from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_humanapproval import HumanApprovalGuardrail

policy = HumanApprovalGuardrail()

context = GuardrailContext("submit", metadata={"human_approved": True})
assert policy.evaluate(context).allowed
