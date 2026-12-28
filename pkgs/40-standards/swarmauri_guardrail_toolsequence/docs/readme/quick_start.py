from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolsequence import ToolSequenceGuardrail

policy = ToolSequenceGuardrail(sequence=["read", "submit"])

context = GuardrailContext(
    "tool.execute",
    metadata={"completed_tools": ["read"], "tool_name": "submit"},
)
assert policy.evaluate(context).allowed
