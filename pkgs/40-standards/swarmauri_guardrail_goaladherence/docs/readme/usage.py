from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_goaladherence import GoalAdherenceGuardrail


def score(context):
    return 0.9 if context.input == "ok" else 0.1


policy = GoalAdherenceGuardrail(threshold=0.7, scorer=score)

context = GuardrailContext(
    "run", input="other", metadata={"goal": "summarize"}
)
assert not policy.evaluate(context).allowed
