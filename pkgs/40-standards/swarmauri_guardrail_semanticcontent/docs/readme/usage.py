from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_semanticcontent import SemanticContentGuardrail


def score(context):
    return 0.1 if context.input == "ok" else 0.9


policy = SemanticContentGuardrail(threshold=0.7, scorer=score)

context = GuardrailContext("run", input="other")
assert not policy.evaluate(context).allowed
