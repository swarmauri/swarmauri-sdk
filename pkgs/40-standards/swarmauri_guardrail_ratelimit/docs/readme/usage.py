from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_ratelimit import RateLimitGuardrail

policy = RateLimitGuardrail(capacity=1, refill_rate=0.0)
context = GuardrailContext("tool.execute", metadata={"units": 2})
assert not policy.evaluate(context).allowed
