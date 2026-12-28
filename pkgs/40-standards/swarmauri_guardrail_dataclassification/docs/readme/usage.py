from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_dataclassification import DataClassificationGuardrail

policy = DataClassificationGuardrail(allowed_classes=["public"])

context = GuardrailContext("run", metadata={"classification": "restricted"})
assert not policy.evaluate(context).allowed
