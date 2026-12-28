from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_token import TokenGuardrail

policy = TokenGuardrail(max_tokens=10)
context = GuardrailContext(
    "tool.execute", metadata={"input_tokens": 6, "output_tokens": 5}
)
assert not policy.evaluate(context).allowed
