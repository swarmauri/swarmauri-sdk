from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_humanapproval import HumanApprovalGuardrail

policy = HumanApprovalGuardrail()

context = GuardrailContext("submit", input={"human_approved": True})
assert not policy.evaluate(context).allowed
