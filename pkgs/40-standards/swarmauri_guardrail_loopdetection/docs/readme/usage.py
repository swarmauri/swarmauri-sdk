from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_loopdetection import LoopDetectionGuardrail

policy = LoopDetectionGuardrail(max_repetitions=2)

context = GuardrailContext("agent.step", input=["a", "b", "a", "b"])
assert not policy.evaluate(context).allowed
