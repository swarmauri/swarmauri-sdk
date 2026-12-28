from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_progress import ProgressGuardrail

policy = ProgressGuardrail(max_stalled_steps=3)

context = GuardrailContext(
    "agent.step", metadata={"steps_without_progress": 2}
)
assert policy.evaluate(context).allowed
