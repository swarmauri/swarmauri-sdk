from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_toolsequence import ToolSequenceGuardrail

policy = ToolSequenceGuardrail(sequence=["read", "submit"])

context = GuardrailContext(
    "tool.execute", metadata={"completed_tools": [], "tool_name": "submit"}
)
assert not policy.evaluate(context).allowed
