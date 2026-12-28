from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_dataclassification import DataClassificationGuardrail

policy = DataClassificationGuardrail(allowed_classes=["public"])

context = GuardrailContext("run", metadata={"classification": "restricted"})
assert not policy.evaluate(context).allowed
