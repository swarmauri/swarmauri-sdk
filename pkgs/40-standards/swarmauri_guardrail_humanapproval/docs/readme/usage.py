from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_humanapproval import HumanApprovalGuardrail

policy = HumanApprovalGuardrail()

context = GuardrailContext("submit", input={"human_approved": True})
assert not policy.evaluate(context).allowed
