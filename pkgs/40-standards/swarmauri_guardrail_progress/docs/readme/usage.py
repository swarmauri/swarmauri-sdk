from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_progress import ProgressGuardrail

policy = ProgressGuardrail(max_stalled_steps=3)

context = GuardrailContext(
    "agent.step", metadata={"steps_without_progress": 3}
)
assert not policy.evaluate(context).allowed
