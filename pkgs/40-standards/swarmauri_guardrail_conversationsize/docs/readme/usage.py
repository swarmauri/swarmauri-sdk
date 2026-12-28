from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_conversationsize import ConversationSizeGuardrail

policy = ConversationSizeGuardrail(max_messages=1)

context = GuardrailContext("agent.step", input=["hello", "reply"])
assert not policy.evaluate(context).allowed
